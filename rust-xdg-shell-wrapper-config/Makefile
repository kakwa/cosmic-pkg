# Name of the package
NAME = rust-xdg-shell-wrapper-config

# Version
VERSION = 1.11.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/cosmic-randr

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/xdg-shell-wrapper-config/xdg-shell-wrapper-config-1.11.0.crate

# short summary of what the package provides
SUMMARY = Configuration crate for the xdg-shell layer-shell wrapper used by Cosmic panel and other apps

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "xdg-shell-wrapper-config"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-xdg-shell-wrapper-config:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

