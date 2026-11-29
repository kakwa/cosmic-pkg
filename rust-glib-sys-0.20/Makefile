# Name of the package
NAME = rust-glib-sys-0.20

# Version
VERSION = 0.20.10

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/gtk-rs/gtk-rs-core

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/glib-sys/glib-sys-0.20.10.crate

# short summary of what the package provides
SUMMARY = FFI bindings to libglib-2.0

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "glib-sys"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-glib-sys-0.20:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

