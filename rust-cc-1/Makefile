# Name of the package
NAME = rust-cc-1

# Version
VERSION = 1.9.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-lang/cc-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/cc/cc-1.9.0.crate

# short summary of what the package provides
SUMMARY = A build-time dependency for Cargo build scripts to assist in invoking the native C compiler to compile native C code into a static archive to be linked into Rust code.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "cc"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-cc-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

