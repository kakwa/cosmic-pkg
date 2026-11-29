# Name of the package
NAME = rust-float-cmp-0.10

# Version
VERSION = 0.10.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/mikedilger/float-cmp

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/float-cmp/float-cmp-0.10.0.crate

# short summary of what the package provides
SUMMARY = Floating point approximate comparison traits

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "float-cmp"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-float-cmp-0.10:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

