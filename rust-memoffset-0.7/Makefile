# Name of the package
NAME = rust-memoffset-0.7

# Version
VERSION = 0.7.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/Gilnaa/memoffset

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/memoffset/memoffset-0.7.1.crate

# short summary of what the package provides
SUMMARY = offset_of functionality for Rust structs.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "memoffset"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-memoffset-0.7:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

