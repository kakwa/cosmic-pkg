# Name of the package
NAME = rust-object-0.37

# Version
VERSION = 0.37.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/gimli-rs/object

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/object/object-0.37.3.crate

# short summary of what the package provides
SUMMARY = A unified interface for reading and writing object file formats.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "object"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-object-0.37:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

