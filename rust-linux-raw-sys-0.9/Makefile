# Name of the package
NAME = rust-linux-raw-sys-0.9

# Version
VERSION = 0.9.4

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/sunfishcode/linux-raw-sys

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/linux-raw-sys/linux-raw-sys-0.9.4.crate

# short summary of what the package provides
SUMMARY = Generated bindings for Linux's userspace API

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "linux-raw-sys"

# License of the upstream project
LICENSE = Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-linux-raw-sys-0.9:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

