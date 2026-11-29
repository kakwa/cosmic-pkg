# Name of the package
NAME = rust-i18n-embed-fl-0.9

# Version
VERSION = 0.9.4

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/kellpossible/cargo-i18n/tree/master/i18n-embed-fl

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/i18n-embed-fl/i18n-embed-fl-0.9.4.crate

# short summary of what the package provides
SUMMARY = Macro to perform compile time checks when using the i18n-embed crate and the fluent localization system

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "i18n-embed-fl"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-i18n-embed-fl-0.9:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

