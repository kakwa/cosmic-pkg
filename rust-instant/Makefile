# Name of the package
NAME = rust-instant

# Version
VERSION = 0.1.13

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/sebcrozet/instant

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/instant/instant-0.1.13.crate

# short summary of what the package provides
SUMMARY = Unmaintained, consider using web-time instead - A partial replacement for std::time::Instant that works on WASM to.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "instant"

# License of the upstream project
LICENSE = BSD-3-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-instant:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

