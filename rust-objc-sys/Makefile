# Name of the package
NAME = rust-objc-sys

# Version
VERSION = 0.3.5

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/madsmtm/objc2

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/objc-sys/objc-sys-0.3.5.crate

# short summary of what the package provides
SUMMARY = Raw bindings to the Objective-C runtime and ABI

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "objc-sys"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-objc-sys:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

