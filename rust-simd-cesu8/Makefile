# Name of the package
NAME = rust-simd-cesu8

# Version
VERSION = 1.2.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/seancroach/simd_cesu8

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/simd_cesu8/simd_cesu8-1.2.0.crate

# short summary of what the package provides
SUMMARY = An extremely fast, SIMD accelerated, encoding and decoding library for CESU-8 and Modified UTF-8.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "simd_cesu8"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-simd-cesu8:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

