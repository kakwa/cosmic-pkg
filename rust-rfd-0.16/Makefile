# Name of the package
NAME = rust-rfd-0.16

# Version
VERSION = 0.16.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/PolyMeilex/rfd

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/rfd/rfd-0.16.0.crate

# short summary of what the package provides
SUMMARY = Rusty File Dialog

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "rfd"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-rfd-0.16:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

