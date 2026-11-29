# Name of the package
NAME = rust-system-configuration-sys

# Version
VERSION = 0.6.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/mullvad/system-configuration-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/system-configuration-sys/system-configuration-sys-0.6.0.crate

# short summary of what the package provides
SUMMARY = Low level bindings to SystemConfiguration framework for macOS

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "system-configuration-sys"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-system-configuration-sys:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

