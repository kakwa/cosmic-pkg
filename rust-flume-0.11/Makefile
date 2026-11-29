# Name of the package
NAME = rust-flume-0.11

# Version
VERSION = 0.11.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/zesterer/flume

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/flume/flume-0.11.1.crate

# short summary of what the package provides
SUMMARY = A blazingly fast multi-producer channel

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "flume"

# License of the upstream project
LICENSE = Apache-2.0/MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-flume-0.11:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

