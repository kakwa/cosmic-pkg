# Name of the package
NAME = rust-wasm-bindgen-shared-0.2

# Version
VERSION = 0.2.129

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/wasm-bindgen/wasm-bindgen/tree/master/crates/shared

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/wasm-bindgen-shared/wasm-bindgen-shared-0.2.129.crate

# short summary of what the package provides
SUMMARY = Shared support between wasm-bindgen and wasm-bindgen cli, an internal dependency.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "wasm-bindgen-shared"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-wasm-bindgen-shared-0.2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

