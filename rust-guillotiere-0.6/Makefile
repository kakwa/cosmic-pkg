# Name of the package
NAME = rust-guillotiere-0.6

# Version
VERSION = 0.6.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/nical/guillotiere

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/guillotiere/guillotiere-0.6.2.crate

# short summary of what the package provides
SUMMARY = A dynamic 2D texture atlas allocator with fast deallocation.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "guillotiere"

# License of the upstream project
LICENSE = MIT/Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-guillotiere-0.6:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

