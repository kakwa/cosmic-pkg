# Name of the package
NAME = rust-glam-0.33

# Version
VERSION = 0.33.12

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/bitshifter/glam-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/glam/glam-0.33.12.crate

# short summary of what the package provides
SUMMARY = A simple and fast 3D math library for games and graphics

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "glam"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-glam-0.33:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

