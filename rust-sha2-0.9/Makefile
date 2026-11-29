# Name of the package
NAME = rust-sha2-0.9

# Version
VERSION = 0.9.9

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/RustCrypto/hashes

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/sha2/sha2-0.9.9.crate

# short summary of what the package provides
SUMMARY = Pure Rust implementation of the SHA-2 hash function family including SHA-224, SHA-256, SHA-384, and SHA-512.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "sha2"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-sha2-0.9:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

