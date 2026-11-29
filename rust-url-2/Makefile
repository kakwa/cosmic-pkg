# Name of the package
NAME = rust-url-2

# Version
VERSION = 2.5.8

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/servo/rust-url

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/url/url-2.5.8.crate

# short summary of what the package provides
SUMMARY = URL library for Rust, based on the WHATWG URL Standard

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "url"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-url-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

