# Name of the package
NAME = rust-objc-foundation

# Version
VERSION = 0.1.1

# Revision number
RELEASE = 1

# URL of the project
URL = http://github.com/SSheldon/rust-objc-foundation

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/objc-foundation/objc-foundation-0.1.1.crate

# short summary of what the package provides
SUMMARY = Rust wrapper for Objective-C's Foundation framework.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "objc-foundation"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-objc-foundation:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

