# Name of the package
NAME = rust-libheif-rs

# Version
VERSION = 2.7.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/Cykooz/libheif-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/libheif-rs/libheif-rs-2.7.0.crate

# short summary of what the package provides
SUMMARY = Safe wrapper around the libheif-sys crate for parsing heif/heic files

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "libheif-rs"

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
