# Name of the package
NAME = rust-handlebars-4

# Version
VERSION = 4.5.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/sunng87/handlebars-rust

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/handlebars/handlebars-4.5.0.crate

# short summary of what the package provides
SUMMARY = Handlebars templating implemented in Rust.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "handlebars"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-handlebars-4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

