# Name of the package
NAME = rust-glib-macros-0.20

# Version
VERSION = 0.20.12

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/gtk-rs/gtk-rs-core

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/glib-macros/glib-macros-0.20.12.crate

# short summary of what the package provides
SUMMARY = Rust bindings for the GLib library, proc macros crate

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "glib-macros"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-glib-macros-0.20:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

