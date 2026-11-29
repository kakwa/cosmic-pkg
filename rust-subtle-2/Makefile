# Name of the package
NAME = rust-subtle-2

# Version
VERSION = 2.4.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/dalek-cryptography/subtle

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/subtle/subtle-2.4.1.crate

# short summary of what the package provides
SUMMARY = Pure-Rust traits and utilities for constant-time cryptographic implementations.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "subtle"

# License of the upstream project
LICENSE = BSD-3-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-subtle-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

