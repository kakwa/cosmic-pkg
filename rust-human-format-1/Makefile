# Name of the package
NAME = rust-human-format-1

# Version
VERSION = 1.1.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/BobGneu/human-format-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/human_format/human_format-1.1.0.crate

# short summary of what the package provides
SUMMARY = Rust Port of human-format from node, formatting numbers for us, while the machines are still at bay.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "human_format"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-human-format-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

