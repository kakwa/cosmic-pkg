# Name of the package
NAME = rust-sha1-smol-1

# Version
VERSION = 1.0.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/mitsuhiko/sha1-smol

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/sha1_smol/sha1_smol-1.0.1.crate

# short summary of what the package provides
SUMMARY = Minimal dependency-free implementation of SHA1 for Rust.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "sha1_smol"

# License of the upstream project
LICENSE = BSD-3-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-sha1-smol-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

