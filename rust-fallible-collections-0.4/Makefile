# Name of the package
NAME = rust-fallible-collections-0.4

# Version
VERSION = 0.4.9

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/vcombey/fallible_collections.git

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/fallible_collections/fallible_collections-0.4.9.crate

# short summary of what the package provides
SUMMARY = a crate which adds fallible allocation api to std collections

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "fallible_collections"

# License of the upstream project
LICENSE = MIT/Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-fallible-collections-0.4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

