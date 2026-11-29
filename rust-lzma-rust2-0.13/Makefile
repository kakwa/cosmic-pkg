# Name of the package
NAME = rust-lzma-rust2-0.13

# Version
VERSION = 0.13.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/hasenbanck/lzma-rust2/

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/lzma-rust2/lzma-rust2-0.13.0.crate

# short summary of what the package provides
SUMMARY = LZMA / LZMA2 / LZIP / XZ compression ported from 'tukaani xz for java'

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "lzma-rust2"

# License of the upstream project
LICENSE = Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-lzma-rust2-0.13:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

