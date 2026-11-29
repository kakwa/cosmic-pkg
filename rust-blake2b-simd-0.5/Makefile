# Name of the package
NAME = rust-blake2b-simd-0.5

# Version
VERSION = 0.5.11

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/oconnor663/blake2_simd

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/blake2b_simd/blake2b_simd-0.5.11.crate

# short summary of what the package provides
SUMMARY = a pure Rust BLAKE2b implementation with dynamic SIMD

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "blake2b_simd"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-blake2b-simd-0.5:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

