# Name of the package
NAME = rust-phf-generator-0.13

# Version
VERSION = 0.13.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-phf/rust-phf

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/phf_generator/phf_generator-0.13.1.crate

# short summary of what the package provides
SUMMARY = PHF generation logic

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "phf_generator"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-phf-generator-0.13:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

