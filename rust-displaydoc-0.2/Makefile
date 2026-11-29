# Name of the package
NAME = rust-displaydoc-0.2

# Version
VERSION = 0.2.7

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/yaahc/displaydoc

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/displaydoc/displaydoc-0.2.7.crate

# short summary of what the package provides
SUMMARY = A derive macro for implementing the display Trait via a doc comment and string interpolation


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "displaydoc"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-displaydoc-0.2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

