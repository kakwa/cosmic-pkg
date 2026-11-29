# Name of the package
NAME = rust-smallvec-1

# Version
VERSION = 1.16.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/servo/rust-smallvec

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/smallvec/smallvec-1.16.3.crate

# short summary of what the package provides
SUMMARY = 'Small vector' optimization: store up to a small number of items on the stack

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "smallvec"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-smallvec-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

