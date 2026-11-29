# Name of the package
NAME = rust-core-graphics-types-0.2

# Version
VERSION = 0.2.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/servo/core-foundation-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/core-graphics-types/core-graphics-types-0.2.0.crate

# short summary of what the package provides
SUMMARY = Bindings for some fundamental Core Graphics types

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "core-graphics-types"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-core-graphics-types-0.2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

