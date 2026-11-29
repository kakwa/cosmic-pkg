# Name of the package
NAME = rust-zerocopy-derive-0.8

# Version
VERSION = 0.8.63

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/google/zerocopy

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/zerocopy-derive/zerocopy-derive-0.8.63.crate

# short summary of what the package provides
SUMMARY = Custom derive for traits from the zerocopy crate

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "zerocopy-derive"

# License of the upstream project
LICENSE = BSD-2-Clause OR Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-zerocopy-derive-0.8:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

