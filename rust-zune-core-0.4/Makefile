# Name of the package
NAME = rust-zune-core-0.4

# Version
VERSION = 0.4.12

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/etemesi254/zune-image/tree/dev/zune-core

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/zune-core/zune-core-0.4.12.crate

# short summary of what the package provides
SUMMARY = Core utilities for image processing in the zune family of crates

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "zune-core"

# License of the upstream project
LICENSE = MIT OR Apache-2.0 OR Zlib

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-zune-core-0.4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

