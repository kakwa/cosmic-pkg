# Name of the package
NAME = rust-libfuzzer-sys

# Version
VERSION = 0.4.13

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-fuzz/libfuzzer

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/libfuzzer-sys/libfuzzer-sys-0.4.13.crate

# short summary of what the package provides
SUMMARY = A wrapper around LLVM's libFuzzer runtime.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "libfuzzer-sys"

# License of the upstream project
LICENSE = (MIT OR Apache-2.0) AND NCSA

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-libfuzzer-sys:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

