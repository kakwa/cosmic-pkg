# Name of the package
NAME = rust-pop-launcher-service

# Version
VERSION = 1.2.7

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/cosmic-launcher

# URL of the upstream source archive
URL_SRC = https://github.com/pop-os/launcher/archive/3f35b7f02f93d262be51da62fee7a0f71c1fd54b.tar.gz

# short summary of what the package provides
SUMMARY = COSMIC launcher service - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "pop-launcher-service"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-pop-launcher-service:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# This crate is not published on crates.io; its source is a tarball
# built from the upstream git tree at the revision pinned by the cosmic
# apps' Cargo.lock files.
# {'mkey': 'launcher-3f35b7f02f93d262be51da62fee7a0f71c1fd54b.tar.gz', 'prim': 'service', 'extra': ''}
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O launcher-3f35b7f02f93d262be51da62fee7a0f71c1fd54b.tar.gz
	@rm -rf $(SOURCE_DIR)/.crate_extract && mkdir -p $(SOURCE_DIR)/.crate_extract
	@tar -xzf $(CACHE_DIR)/launcher-3f35b7f02f93d262be51da62fee7a0f71c1fd54b.tar.gz -C $(SOURCE_DIR)/.crate_extract
	@cp -a $(SOURCE_DIR)/.crate_extract/*/service/. $(SOURCE_DIR)/
	@rm -rf $(SOURCE_DIR)/.crate_extract
	@$(SOURCE_TAR_CMD)

