# Name of the package
NAME = rust-cosmic-applets-config

# Version
VERSION = 1.11.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/cosmic-applets

# URL of the upstream source archive
URL_SRC = https://github.com/pop-os/cosmic-applets/archive/refs/tags/epoch-1.11.0.tar.gz

# short summary of what the package provides
SUMMARY = COSMIC applets configuration - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "cosmic-applets-config" and "cosmic-app-list-config"

# License of the upstream project
LICENSE = GPL-3.0-only

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-cosmic-applets-config:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# This crate is not published on crates.io; its source is a tarball
# built from the upstream git tree at the revision pinned by the cosmic
# apps' Cargo.lock files.
# {'mkey': 'epoch-1.11.0.tar.gz', 'prim': 'cosmic-applets-config', 'extra': '\t@cp -a $(SOURCE_DIR)/.crate_extract/*/cosmic-app-list/cosmic-app-list-config $(SOURCE_DIR)/\n'}
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O epoch-1.11.0.tar.gz
	@rm -rf $(SOURCE_DIR)/.crate_extract && mkdir -p $(SOURCE_DIR)/.crate_extract
	@tar -xzf $(CACHE_DIR)/epoch-1.11.0.tar.gz -C $(SOURCE_DIR)/.crate_extract
	@cp -a $(SOURCE_DIR)/.crate_extract/*/cosmic-applets-config/. $(SOURCE_DIR)/
	@cp -a $(SOURCE_DIR)/.crate_extract/*/cosmic-app-list/cosmic-app-list-config $(SOURCE_DIR)/
	@rm -rf $(SOURCE_DIR)/.crate_extract
	@$(SOURCE_TAR_CMD)

