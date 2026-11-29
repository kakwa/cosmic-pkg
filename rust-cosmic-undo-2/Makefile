# Name of the package
NAME = rust-cosmic-undo-2

# Version
VERSION = 0.2.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://gitlab.com/okannen/undo_2

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/cosmic_undo_2/cosmic_undo_2-0.2.0.crate

# short summary of what the package provides
SUMMARY = Undo and redo done the right-way.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "cosmic_undo_2"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-cosmic-undo-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

