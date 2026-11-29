# Name of the package
NAME = rust-tiny-skia-path-0.11

# Version
VERSION = 0.11.4

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/RazrFalcon/tiny-skia/tree/master/path

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/tiny-skia-path/tiny-skia-path-0.11.4.crate

# short summary of what the package provides
SUMMARY = A tiny-skia Bezier path implementation

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "tiny-skia-path"

# License of the upstream project
LICENSE = BSD-3-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-tiny-skia-path-0.11:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

