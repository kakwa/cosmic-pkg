# Name of the package
NAME = rust-freedesktop-desktop-entry-0.7

# Version
VERSION = 0.7.19

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/freedesktop-desktop-entry

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/freedesktop-desktop-entry/freedesktop-desktop-entry-0.7.19.crate

# short summary of what the package provides
SUMMARY = Freedesktop Desktop Entry Specification

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "freedesktop-desktop-entry"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-freedesktop-desktop-entry-0.7:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

