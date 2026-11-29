# Name of the package
NAME = rust-locales-rs

# Version
VERSION = 0.1.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/locales-rs

# URL of the upstream source archive
URL_SRC = https://github.com/AerynOS/locales-rs/archive/c53fb77280fea544752373ab0e99209b4e90b8ff.tar.gz

# short summary of what the package provides
SUMMARY = Locale data access - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "locales-rs"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-locales-rs:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# This crate is not published on crates.io; its source is a tarball
# built from the upstream git tree at the tag matching the cosmic apps.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O locales-rs-c53fb77280fea544752373ab0e99209b4e90b8ff.tar.gz
	@rm -rf $(SOURCE_DIR)/.crate_extract && mkdir -p $(SOURCE_DIR)/.crate_extract
	@tar -xzf $(CACHE_DIR)/locales-rs-c53fb77280fea544752373ab0e99209b4e90b8ff.tar.gz -C $(SOURCE_DIR)/.crate_extract
	@cp -a $(SOURCE_DIR)/.crate_extract/*/. $(SOURCE_DIR)/
	@rm -rf $(SOURCE_DIR)/debian
	@rm -rf $(SOURCE_DIR)/.crate_extract
	@$(SOURCE_TAR_CMD)

