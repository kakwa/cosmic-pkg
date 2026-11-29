# Name of the package
NAME = rust-ddc-winapi

# Version
VERSION = 0.2.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/arcnmx/ddc-winapi-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/ddc-winapi/ddc-winapi-0.2.2.crate

# short summary of what the package provides
SUMMARY = DDC/CI monitor control on Windows

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "ddc-winapi"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-ddc-winapi:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

