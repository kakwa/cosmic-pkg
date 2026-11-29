# Name of the package
NAME = rust-windows-version

# Version
VERSION = 0.1.7

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/microsoft/windows-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/windows-version/windows-version-0.1.7.crate

# short summary of what the package provides
SUMMARY = Windows version information

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "windows-version"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-windows-version:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

