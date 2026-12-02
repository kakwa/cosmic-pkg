# Name of the package
NAME = rust-wayland-client

# Version
VERSION = 0.31.15

# Revision number
RELEASE = 2

# URL of the project
URL = https://github.com/smithay/wayland-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/wayland-client/wayland-client-0.31.15.crate

# short summary of what the package provides
SUMMARY = Bindings to the standard C implementation of the wayland protocol, client side

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "wayland-client"

# License of the upstream project
LICENSE = MIT

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)
