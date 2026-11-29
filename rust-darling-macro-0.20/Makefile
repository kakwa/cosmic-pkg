# Name of the package
NAME = rust-darling-macro-0.20

# Version
VERSION = 0.20.11

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/TedDriggs/darling

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/darling_macro/darling_macro-0.20.11.crate

# short summary of what the package provides
SUMMARY = Internal support for a proc-macro library for reading attributes into structs when implementing custom derives. Use https://crates.io/crates/darling in your code.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "darling_macro"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-darling-macro-0.20:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

