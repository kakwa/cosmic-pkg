# Name of the package
NAME = rust-calloop-wayland-source-0.3

# Version
VERSION = 0.3.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/smithay/calloop-wayland-source

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/calloop-wayland-source/calloop-wayland-source-0.3.0.crate

# short summary of what the package provides
SUMMARY = A wayland-rs client event source for callloop

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "calloop-wayland-source"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-calloop-wayland-source-0.3:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

