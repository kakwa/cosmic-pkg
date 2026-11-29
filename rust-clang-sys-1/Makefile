# Name of the package
NAME = rust-clang-sys-1

# Version
VERSION = 1.9.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/KyleMayes/clang-sys

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/clang-sys/clang-sys-1.9.1.crate

# short summary of what the package provides
SUMMARY = Rust bindings for libclang.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "clang-sys"

# License of the upstream project
LICENSE = Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-clang-sys-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

