# Name of the package
NAME = rust-once-cell-polyfill

# Version
VERSION = 1.70.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/polyfill-rs/once_cell_polyfill

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/once_cell_polyfill/once_cell_polyfill-1.70.2.crate

# short summary of what the package provides
SUMMARY = Polyfill for `OnceCell` stdlib feature for use with older MSRVs

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "once_cell_polyfill"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-once-cell-polyfill:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

