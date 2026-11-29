# Name of the package
NAME = rust-infer-0.19

# Version
VERSION = 0.19.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/bojand/infer

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/infer/infer-0.19.0.crate

# short summary of what the package provides
SUMMARY = Small crate to infer file type based on magic number signatures

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "infer"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-infer-0.19:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

