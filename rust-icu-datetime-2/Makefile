# Name of the package
NAME = rust-icu-datetime-2

# Version
VERSION = 2.3.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/unicode-org/icu4x

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/icu_datetime/icu_datetime-2.3.0.crate

# short summary of what the package provides
SUMMARY = Human-readable formatting of dates, times, and time zones in hundreds of locales

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "icu_datetime"

# License of the upstream project
LICENSE = Unicode-3.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-icu-datetime-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

