# Name of the package
NAME = rust-mach2

# Version
VERSION = 0.4.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/JohnTitor/mach2

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/mach2/mach2-0.4.3.crate

# short summary of what the package provides
SUMMARY = A Rust interface to the user-space API of the Mach 3.0 kernel that underlies OSX.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "mach2"

# License of the upstream project
LICENSE = BSD-2-Clause OR MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-mach2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

