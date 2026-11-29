# Name of the package
NAME = rust-crypto-mac-0.10

# Version
VERSION = 0.10.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/RustCrypto/traits

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/crypto-mac/crypto-mac-0.10.1.crate

# short summary of what the package provides
SUMMARY = Trait for Message Authentication Code (MAC) algorithms

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "crypto-mac"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-crypto-mac-0.10:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

