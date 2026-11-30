# Name of the package
NAME = rust-wayland-sys

# Version
VERSION = 0.31.11

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/smithay/wayland-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/wayland-sys/wayland-sys-0.31.11.crate

# short summary of what the package provides
SUMMARY = FFI bindings to the various libwayland-*.so libraries

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "wayland-sys"

# License of the upstream project
LICENSE = MIT

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Upstream source is committed under upstream/: the Debian-patched tree with
# the full upstream feature set restored (the sid debs ship feature-stripped
# trees whose Cargo.toml features no longer match what the app graphs
# request). No download happens; copy it into the build source dir.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) Makefile
	rm -rf $(SOURCE_DIR)
	cp -a upstream/. $(SOURCE_DIR)/
	rm -rf -- $(SOURCE_DIR)/debian
	$(SOURCE_TAR_CMD)
