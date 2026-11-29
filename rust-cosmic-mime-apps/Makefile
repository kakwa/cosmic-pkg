# Name of the package
NAME = rust-cosmic-mime-apps

# Version
VERSION = 0.2.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/cosmic-mime-apps

# URL of the upstream source archive
URL_SRC = https://github.com/pop-os/cosmic-mime-apps/archive/8fc81e8857e46c018ea21ab985aaf30ac853c007.tar.gz

# short summary of what the package provides
SUMMARY = XDG mimeapps.list management for COSMIC - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "cosmic-mime-apps"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-cosmic-mime-apps:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# This crate is not published on crates.io; its source is a tarball
# built from the upstream git tree at the tag matching the cosmic apps.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O cosmic-mime-apps-8fc81e8857e46c018ea21ab985aaf30ac853c007.tar.gz
	@rm -rf $(SOURCE_DIR)/.crate_extract && mkdir -p $(SOURCE_DIR)/.crate_extract
	@tar -xzf $(CACHE_DIR)/cosmic-mime-apps-8fc81e8857e46c018ea21ab985aaf30ac853c007.tar.gz -C $(SOURCE_DIR)/.crate_extract
	@cp -a $(SOURCE_DIR)/.crate_extract/*/. $(SOURCE_DIR)/
	@rm -rf $(SOURCE_DIR)/debian
	@rm -rf $(SOURCE_DIR)/.crate_extract
	@$(SOURCE_TAR_CMD)

