# Name of the package
NAME = rust-clipboard-win

# Version
VERSION = 5.4.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/DoumanAsh/clipboard-win

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/clipboard-win/clipboard-win-5.4.1.crate

# short summary of what the package provides
SUMMARY = Provides simple way to interact with Windows clipboard.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "clipboard-win"

# License of the upstream project
LICENSE = BSL-1.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-clipboard-win:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

