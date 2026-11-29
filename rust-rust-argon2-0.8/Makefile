# Name of the package
NAME = rust-rust-argon2-0.8

# Version
VERSION = 0.8.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/sru-systems/rust-argon2

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/rust-argon2/rust-argon2-0.8.3.crate

# short summary of what the package provides
SUMMARY = Rust implementation of the Argon2 password hashing function.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "rust-argon2"

# License of the upstream project
LICENSE = MIT/Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-rust-argon2-0.8:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

