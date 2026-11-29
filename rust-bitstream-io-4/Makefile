# Name of the package
NAME = rust-bitstream-io-4

# Version
VERSION = 4.10.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/tuffy/bitstream-io

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/bitstream-io/bitstream-io-4.10.0.crate

# short summary of what the package provides
SUMMARY = Library for reading/writing un-aligned values from/to streams in big-endian and little-endian formats.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "bitstream-io"

# License of the upstream project
LICENSE = MIT/Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-bitstream-io-4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

