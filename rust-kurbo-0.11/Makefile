# Name of the package
NAME = rust-kurbo-0.11

# Version
VERSION = 0.11.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/linebender/kurbo

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/kurbo/kurbo-0.11.3.crate

# short summary of what the package provides
SUMMARY = A 2D curves library

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "kurbo"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-kurbo-0.11:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

