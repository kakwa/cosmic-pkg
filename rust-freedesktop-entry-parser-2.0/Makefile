# Name of the package
NAME = rust-freedesktop-entry-parser-2.0

# Version
VERSION = 2.0.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://git.sr.ht/~zethra/freedesktop_entry_parser

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/freedesktop_entry_parser/freedesktop_entry_parser-2.0.0.crate

# short summary of what the package provides
SUMMARY = A library for parsing FreeDesktop entry files and Systemd unit files - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "freedesktop_entry_parser"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-freedesktop-entry-parser-2.0:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

