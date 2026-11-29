# Name of the package
NAME = rust-pest-generator-2

# Version
VERSION = 2.9.4

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pest-parser/pest

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/pest_generator/pest_generator-2.9.4.crate

# short summary of what the package provides
SUMMARY = pest code generator

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "pest_generator"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-pest-generator-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

