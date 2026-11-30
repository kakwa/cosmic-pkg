# Name of the package
NAME = rust-softbuffer

# Version
VERSION = 0.4.8

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-windowing/softbuffer

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/softbuffer/softbuffer-0.4.8.crate

# short summary of what the package provides
SUMMARY = Cross-platform software buffer

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "softbuffer"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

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
