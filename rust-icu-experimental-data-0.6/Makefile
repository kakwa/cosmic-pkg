# Name of the package
NAME = rust-icu-experimental-data-0.6

# Version
VERSION = 0.6.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/unicode-org/icu4x

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/icu_experimental_data/icu_experimental_data-0.6.0.crate

# short summary of what the package provides
SUMMARY = Data for the icu_experimental crate

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "icu_experimental_data"

# License of the upstream project
LICENSE = Unicode-3.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-icu-experimental-data-0.6:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

