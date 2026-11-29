# Name of the package
NAME = rust-gpu-allocator

# Version
VERSION = 0.27.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/Traverse-Research/gpu-allocator

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/gpu-allocator/gpu-allocator-0.27.0.crate

# short summary of what the package provides
SUMMARY = Memory allocator for GPU memory in Vulkan and DirectX 12

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "gpu-allocator"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-gpu-allocator:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

