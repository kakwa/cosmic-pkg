# Name of the package
NAME = rust-xdg-3

# Version
VERSION = 3.0.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/whitequark/rust-xdg

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/xdg/xdg-3.0.0.crate

# short summary of what the package provides
SUMMARY = A library for storing and retrieving files according to XDG Base Directory specification

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "xdg"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-xdg-3:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

