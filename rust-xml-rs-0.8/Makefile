# Name of the package
NAME = rust-xml-rs-0.8

# Version
VERSION = 0.8.29

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/kornelski/xml-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/xml-rs/xml-rs-0.8.29.crate

# short summary of what the package provides
SUMMARY = An XML library in pure Rust

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "xml-rs"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-xml-rs-0.8:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

