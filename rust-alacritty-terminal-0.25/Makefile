# Name of the package
NAME = rust-alacritty-terminal-0.25

# Version
VERSION = 0.25.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/alacritty/alacritty

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/alacritty_terminal/alacritty_terminal-0.25.1.crate

# short summary of what the package provides
SUMMARY = Library for writing terminal emulators

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "alacritty_terminal"

# License of the upstream project
LICENSE = Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-alacritty-terminal-0.25:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

