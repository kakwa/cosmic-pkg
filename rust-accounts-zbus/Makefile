# Name of the package
NAME = rust-accounts-zbus

# Version
VERSION = 0.1.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/dbus-settings-bindings

# URL of the upstream source archive
URL_SRC = https://github.com/pop-os/dbus-settings-bindings/archive/eed01dd3609e90e3c8cd043656734c500956c793.tar.gz

# short summary of what the package provides
SUMMARY = AccountsService dbus bindings - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "accounts-zbus"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-accounts-zbus:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# This crate is not published on crates.io; its source is a tarball
# built from the upstream git tree at the revision pinned by the cosmic
# apps' Cargo.lock files.
# {'mkey': 'eed01dd3609e90e3c8cd043656734c500956c793.tar.gz', 'prim': 'accounts-zbus', 'extra': ''}
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O eed01dd3609e90e3c8cd043656734c500956c793.tar.gz
	@rm -rf $(SOURCE_DIR)/.crate_extract && mkdir -p $(SOURCE_DIR)/.crate_extract
	@tar -xzf $(CACHE_DIR)/eed01dd3609e90e3c8cd043656734c500956c793.tar.gz -C $(SOURCE_DIR)/.crate_extract
	@cp -a $(SOURCE_DIR)/.crate_extract/*/accounts-zbus/. $(SOURCE_DIR)/
	@rm -rf $(SOURCE_DIR)/.crate_extract
	@$(SOURCE_TAR_CMD)

