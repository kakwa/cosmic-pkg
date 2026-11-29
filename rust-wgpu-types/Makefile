# Name of the package
NAME = rust-wgpu-types

# Version
VERSION = 27.0.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/gfx-rs/wgpu

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/wgpu-types/wgpu-types-27.0.1.crate

# short summary of what the package provides
SUMMARY = Common types and utilities for wgpu, the cross-platform, safe, pure-rust graphics API

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "wgpu-types"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-wgpu-types:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

