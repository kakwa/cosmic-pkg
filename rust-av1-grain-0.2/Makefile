# Name of the package
NAME = rust-av1-grain-0.2

# Version
VERSION = 0.2.5

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-av/av1-grain

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/av1-grain/av1-grain-0.2.5.crate

# short summary of what the package provides
SUMMARY = Helpers for generating and parsing AV1 film grain data

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "av1-grain"

# License of the upstream project
LICENSE = BSD-2-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-av1-grain-0.2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

