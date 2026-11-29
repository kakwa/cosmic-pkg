# Name of the package
NAME = rust-plist-1

# Version
VERSION = 1.10.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/ebarnard/rust-plist/

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/plist/plist-1.10.2.crate

# short summary of what the package provides
SUMMARY = A rusty plist parser. Supports Serde serialization.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "plist"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-plist-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

