# Name of the package
NAME = rust-downcast-rs-2

# Version
VERSION = 2.0.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/marcianx/downcast-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/downcast-rs/downcast-rs-2.0.2.crate

# short summary of what the package provides
SUMMARY = Trait object downcasting support using only safe Rust. It supports type parameters, associated types, and type constraints.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "downcast-rs"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-downcast-rs-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

