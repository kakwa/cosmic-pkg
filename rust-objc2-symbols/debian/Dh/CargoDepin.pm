package Dh::CargoDepin;

=head1 NAME

Dh::CargoDepin - strip version pinning from Rust Cargo manifests

=head1 SYNOPSIS

  use Dh::CargoDepin;

  # Transform manifest text
  my $new_text = depin_toml($cargo_toml_text);

  # Expand a workspace root manifest into its member manifests
  my @manifests = workspace_manifests('Cargo.toml');

=head1 DESCRIPTION

This library rewrites a Rust C<Cargo.toml> manifest so that dependency
version pinning is removed, allowing a Debian build to resolve crates
against whatever versions are available in the build environment.

All TOML parsing and serialisation is done with L<TOML::Parser> (the
C<libtoml-perl> / C<libtoml-parser-perl> Debian packages); there is no
hand-rolled TOML parsing in this module.

Because the manifest is re-serialised from a data structure, the
output is normalised: comments are dropped, keys are sorted, and
inline tables are expanded into their own tables.  The result is
semantically equivalent TOML that cargo accepts.

=head1 DEPINNING RULES

Only the dependency sections are rewritten: C<[dependencies]>,
C<[dev-dependencies]>, C<[build-dependencies]>, their C<[target.*]>
variants, C<[workspace.dependencies]>, and C<[dependencies.name]>-style
subtables.  C<[patch.*]> and C<[replace]> are left alone, and the
package's own C<[package] version> is never touched.

Within a dependency section:

=over 4

=item *

A dependency given as a bare string (C<name = "1.2.3">) is rewritten
as C<name = "*">.

=item *

A dependency table (C<name = { version = "1.2", ... }> or
C<[dependencies.name] version = "1.2">) has its C<version> key
removed.  Because cargo requires every dependency to name a source,
C<version = "*"> is added back when no other source key (C<path>,
C<git>, C<workspace>) is present.

=back

=head1 FUNCTIONS

=over 4

=item depin_toml($text)

Return a new manifest with version pinning removed.  Dies with a
parse error if the input is not valid TOML.

=item depin_data($data)

Apply the de-pinning rules in place to a parsed TOML data structure.

=item from_toml_str($text)

Parse TOML text, returning C<($data, $err)>; C<$err> is undef on
success.  Booleans are returned as scalar references (C<\1>/C<\0>).

=item to_toml_str($data)

Serialise a parsed TOML data structure back to text.  Keys are sorted
and quoted where needed so the output is always valid TOML.

=item workspace_manifests($manifest)

Return the given manifest plus any workspace member manifests listed
in its C<[workspace] members> (with C<exclude> honoured, globs ok).

=back

=head1 SEE ALSO

L<TOML>, L<TOML::Parser>, L<dh_cargo_depin(1)>

=head1 AUTHOR

Kakwa

=head1 LICENSE

This is free software.  You may redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free
Software Foundation; either version 2, or (at your option) any later
version.

=cut

use v5.10;
use strict;
use warnings;

use B ();
use Carp qw(croak);
use File::Basename ();
use File::Spec ();
use TOML::Parser ();

our $VERSION = '1.1';

# Booleans are inflated to scalar refs (\1 / \0) so they can be told
# apart from the strings "1" / "0" on the way out.
my $PARSER = TOML::Parser->new(
    inflate_boolean => sub { $_[0] eq 'true' ? \1 : \0 },
);

# Section names (last dotted element) that introduce a list of
# dependencies.
my %DEP_LIST = (
    'dependencies'       => 1,
    'dev-dependencies'   => 1,
    'build-dependencies' => 1,
);

# Source keys that let a dependency omit an explicit version
# requirement.
my %SOURCE_KEYS = (
    'path'      => 1,   # local path source
    'git'       => 1,   # git source
    'workspace' => 1,   # inherit from [workspace.dependencies]
);

sub from_toml_str {
    my ($text) = @_;
    my $data = eval { $PARSER->parse($text) };
    my $err  = $@;
    return (undef, $err) if $err;
    return (undef, "not a hash reference") unless ref $data eq 'HASH';
    _unescape_keys($data);
    return ($data, undef);
}

sub to_toml_str {
    my ($data) = @_;
    croak "to_toml_str: not a hash reference" unless ref $data eq 'HASH';
    my $out = '';
    _emit_table($data, [], \$out);
    return $out;
}

# ---------------------------------------------------------------------------
# Key un-escaping
#
# TOML::Parser (libtoml-parser-perl) unescapes basic-string *values* but
# returns basic-string *keys* verbatim: the outer quotes are stripped and
# the escape sequences are left intact.  A header such as
#
#     [target."cfg(target_os = \"macos\")".dependencies]
#
# therefore yields the key  cfg(target_os = \"macos\")  (backslashes and
# all) rather than the true key  cfg(target_os = "macos").  We decode the
# escape sequences in every key to recover the real key, so that the
# re-serialised manifest is valid TOML.  Keys that contain no backslash
# are left untouched, which keeps literal-string keys (whose content is
# already verbatim) and bare keys intact.
# ---------------------------------------------------------------------------

sub _unescape_key {
    my ($k) = @_;
    return $k unless defined $k && index($k, "\\") >= 0;
    $k =~ s{\\(\\|"|b|f|n|r|t|u([0-9a-fA-F]{4})|U([0-9a-fA-F]{8}))}{
        my $seq = $1;
        if    ($seq eq '\\')                  { "\\" }
        elsif ($seq eq '"')                   { '"' }
        elsif ($seq eq 'b')                   { "\x08" }
        elsif ($seq eq 'f')                   { "\x0c" }
        elsif ($seq eq 'n')                   { "\n" }
        elsif ($seq eq 'r')                   { "\r" }
        elsif ($seq eq 't')                   { "\t" }
        elsif (defined $2)                    { chr(hex $2) }
        elsif (defined $3)                    { chr(hex $3) }
        else                                  { $seq }
    }ge;
    return $k;
}

sub _unescape_keys {
    my ($data) = @_;
    return unless ref $data eq 'HASH';
    for my $k (@{ [ keys %$data ] }) {
        my $nk = _unescape_key($k);
        $data->{$nk} = delete $data->{$k} if $nk ne $k;
        _unescape_keys($data->{$nk});
    }
    return;
}

# ---------------------------------------------------------------------------
# Depinning
# ---------------------------------------------------------------------------

sub depin_toml {
    my ($text) = @_;
    my ($data, $err) = from_toml_str($text);
    croak "invalid TOML: $err" if $err;
    depin_data($data);
    return to_toml_str($data);
}

sub depin_data {
    my ($data) = @_;
    return $data unless ref $data eq 'HASH';

    for my $key (keys %$data) {
        my $val = $data->{$key};
        next unless ref $val eq 'HASH';

        if ($DEP_LIST{$key}) {
            _depin_dep_table($val);
        }
        elsif ($key eq 'workspace') {
            _depin_dep_table($val->{dependencies})
                if ref $val->{dependencies} eq 'HASH';
        }
        elsif ($key eq 'target') {
            for my $cfg (values %$val) {
                next unless ref $cfg eq 'HASH';
                for my $dk (keys %$cfg) {
                    _depin_dep_table($cfg->{$dk})
                        if $DEP_LIST{$dk} && ref $cfg->{$dk} eq 'HASH';
                }
            }
        }
    }

    return $data;
}

sub _depin_dep_table {
    my ($table) = @_;
    return unless ref $table eq 'HASH';

    for my $dep (keys %$table) {
        my $val = $table->{$dep};
        if (!ref $val && defined $val) {
            # name = "1.2.3"  ->  name = "*"
            $table->{$dep} = '*';
        }
        elsif (ref $val eq 'HASH' && exists $val->{version}) {
            my $has_source = grep { exists $val->{$_} } keys %SOURCE_KEYS;
            delete $val->{version};
            # cargo needs a source; "*" matches any version
            $val->{version} = '*' unless $has_source;
        }
    }

    return $table;
}

# ---------------------------------------------------------------------------
# Serialisation
# ---------------------------------------------------------------------------

sub _emit_table {
    my ($hash, $path, $out) = @_;

    # Plain keys and arrays of scalars first, so that all keys of this
    # table are written before any sub-table header opens a new scope.
    for my $k (sort grep { _is_scalar_value($hash->{$_}) } keys %$hash) {
        $$out .= join('.', map { _key($_) } split(/\./, $k))
            . ' = ' . _serialize($hash->{$k}) . "\n";
    }
    # Table names are emitted as single segments: a key that contains a dot
    # (for example the quoted table name of a [patch."git-url"] entry) must
    # be re-quoted whole, not split into a dotted path.  Keys here only ever
    # come from table headers, which TOML::Parser returns one level deep, so
    # no splitting is ever needed.
    for my $k (sort grep { ref $hash->{$_} eq 'HASH' } keys %$hash) {
        my @full = (@{ $path }, $k);
        $$out .= '[' . join('.', map { _key($_) } @full) . "]\n"
            if @full;
        _emit_table($hash->{$k}, \@full, $out);
    }
    for my $k (sort grep { _is_aot($hash->{$_}) } keys %$hash) {
        my @full = (@{ $path }, $k);
        for my $elem (@{ $hash->{$k} }) {
            next unless ref $elem eq 'HASH';
            $$out .= '[[' . join('.', map { _key($_) } @full) . "]]\n";
            _emit_table($elem, \@full, $out);
        }
    }
}

sub _is_scalar_value {
    my ($v) = @_;
    return 1 if !ref $v || ref $v eq 'SCALAR';
    return 1 if ref $v eq 'ARRAY' && (!@$v || !ref $v->[0]);
    return 0;
}

sub _is_aot {
    my ($v) = @_;
    return 1 if ref $v eq 'ARRAY' && @$v && ref $v->[0] eq 'HASH';
    return 0;
}

sub _key {
    my ($k) = @_;
    return $k if $k =~ /\A[A-Za-z0-9_-]+\z/;
    # TOML::Parser returns keys with a quoted segment (for example the
    # "match all packages" profile key  package."*".opt-level, which it
    # flattens to a single flat key string) *verbatim*, quotes preserved.
    # Such a key is already a valid TOML key expression, so emit it as-is.
    # Splitting it on '.' and re-quoting each piece would double-escape the
    # quoted segment (e.g.  "*".opt-level ->  "\"*\"").
    return $k if $k =~ /["']/;
    return '"' . _escape($k) . '"';
}

sub _serialize {
    my ($v) = @_;
    if (ref $v eq 'SCALAR') {
        return $$v ? 'true' : 'false';
    }
    if (ref $v eq 'ARRAY') {
        return '[' . join(', ', map { _serialize($_) } @$v) . ']';
    }
    croak "_serialize: unsupported type" if ref $v;
    return _serialize_scalar($v);
}

sub _serialize_scalar {
    my ($v) = @_;
    return "$v" if _is_number($v);
    return '"' . _escape($v) . '"';
}

# A value is a number if the parser left it as a plain IV/NV (no POK).
sub _is_number {
    my ($v) = @_;
    return 0 if ref $v || !defined $v;
    my $flags = B::svref_2object(\$v)->FLAGS;
    return ($flags & (B::SVp_IOK | B::SVp_NOK)) && !($flags & B::SVp_POK)
        ? 1
        : 0;
}

# Escape a string for use inside a TOML basic string.
sub _escape {
    my ($s) = @_;
    $s //= '';
    $s =~ s/\\/\\\\/g;    # backslash (first, so we do not double-escape)
    $s =~ s/"/\\"/g;      # double quote
    $s =~ s/\x08/\\b/g;   # backspace
    $s =~ s/\x0c/\\f/g;   # form feed
    $s =~ s/\n/\\n/g;     # line feed
    $s =~ s/\r/\\r/g;     # carriage return
    $s =~ s/\t/\\t/g;     # tab
    $s =~ s/([\x00-\x1f\x7f])/sprintf('\\u%04x', ord $1)/ge;
    return $s;
}

# ---------------------------------------------------------------------------
# Cargo workspace discovery
# ---------------------------------------------------------------------------

sub workspace_manifests {
    my ($manifest) = @_;
    my @result = ($manifest);
    return @result unless defined $manifest && -e $manifest;

    my $txt = _slurp($manifest) // '';
    my ($data, $err) = from_toml_str($txt);
    return @result if $err;

    my $ws = $data->{workspace};
    return @result unless ref $ws eq 'HASH';

    my @members = ref $ws->{members} eq 'ARRAY' ? @{ $ws->{members} } : ();
    my @exclude = ref $ws->{exclude} eq 'ARRAY' ? @{ $ws->{exclude} } : ();
    return @result unless @members;

    my $ws_root = File::Basename::dirname($manifest);
    my %excluded;
    for my $e (@exclude) {
        $excluded{File::Spec->canonpath(File::Spec->catdir($ws_root, $e))} = 1;
    }

    for my $m (@members) {
        my $pattern = File::Spec->catfile($ws_root, $m, 'Cargo.toml');
        for my $globbed (glob($pattern)) {
            my $key  = File::Spec->canonpath($globbed);
            my $dir  = File::Basename::dirname($key);
            next if $excluded{$dir};
            next if $excluded{File::Spec->canonpath(File::Spec->catdir($ws_root, $m))};
            push @result, $key;
        }
    }

    return @result;
}

sub _slurp {
    my ($path) = @_;
    open(my $fh, '<', $path) or croak "cannot open $path: $!";
    my $txt = do { local $/; <$fh> };
    close $fh;
    return $txt;
}

1;
