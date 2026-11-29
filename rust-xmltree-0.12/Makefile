# Name of the package
NAME = rust-xmltree-0.12

# Version
VERSION = 0.12.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/eminence/xmltree-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/xmltree/xmltree-0.12.0.crate

# short summary of what the package provides
SUMMARY = Parse an XML file into a simple tree-like structure

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "xmltree"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-xmltree-0.12:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

