# Name of the package
NAME = rust-notify

# Version
VERSION = 8.2.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/notify-rs/notify

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/notify/notify-8.2.2.crate

# short summary of what the package provides
SUMMARY = Cross-platform filesystem notification library

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "notify"

# License of the upstream project
LICENSE = CC0-1.0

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
