# Name of the package
NAME = rust-bindgen-0.69

# Version
VERSION = 0.69.5

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-lang/rust-bindgen

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/bindgen/bindgen-0.69.5.crate

# short summary of what the package provides
SUMMARY = Automatically generates Rust FFI bindings to C and C++ libraries.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "bindgen"

# License of the upstream project
LICENSE = BSD-3-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-bindgen-0.69:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

