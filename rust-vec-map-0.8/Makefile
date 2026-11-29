# Name of the package
NAME = rust-vec-map-0.8

# Version
VERSION = 0.8.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/contain-rs/vec-map

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/vec_map/vec_map-0.8.2.crate

# short summary of what the package provides
SUMMARY = A simple map based on a vector for small integer keys

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "vec_map"

# License of the upstream project
LICENSE = MIT/Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-vec-map-0.8:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

