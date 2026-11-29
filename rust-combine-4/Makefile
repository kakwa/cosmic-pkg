# Name of the package
NAME = rust-combine-4

# Version
VERSION = 4.6.9

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/Marwes/combine

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/combine/combine-4.6.9.crate

# short summary of what the package provides
SUMMARY = Fast parser combinators on arbitrary streams with zero-copy support.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "combine"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-combine-4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

