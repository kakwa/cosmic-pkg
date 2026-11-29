# Name of the package
NAME = rust-glutin-wgl-sys

# Version
VERSION = 0.6.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-windowing/glutin

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/glutin_wgl_sys/glutin_wgl_sys-0.6.1.crate

# short summary of what the package provides
SUMMARY = The wgl bindings for glutin

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "glutin_wgl_sys"

# License of the upstream project
LICENSE = Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-glutin-wgl-sys:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

