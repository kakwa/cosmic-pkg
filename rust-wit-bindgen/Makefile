# Name of the package
NAME = rust-wit-bindgen

# Version
VERSION = 0.57.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/bytecodealliance/wit-bindgen

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/wit-bindgen/wit-bindgen-0.57.1.crate

# short summary of what the package provides
SUMMARY = Rust bindings generator and runtime support for WIT and the component model. Used when compiling Rust programs to the component model.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "wit-bindgen"

# License of the upstream project
LICENSE = Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-wit-bindgen:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

