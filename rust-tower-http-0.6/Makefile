# Name of the package
NAME = rust-tower-http-0.6

# Version
VERSION = 0.6.11

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/tower-rs/tower-http

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/tower-http/tower-http-0.6.11.crate

# short summary of what the package provides
SUMMARY = Tower middleware and utilities for HTTP clients and servers

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "tower-http"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-tower-http-0.6:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

