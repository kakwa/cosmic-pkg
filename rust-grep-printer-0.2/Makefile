# Name of the package
NAME = rust-grep-printer-0.2

# Version
VERSION = 0.2.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/BurntSushi/ripgrep/tree/master/crates/printer

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/grep-printer/grep-printer-0.2.2.crate

# short summary of what the package provides
SUMMARY = An implementation of the grep crate's Sink trait that provides standard printing of search results, similar to grep itself.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "grep-printer"

# License of the upstream project
LICENSE = Unlicense OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-grep-printer-0.2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

