# Name of the package
NAME = rust-futures-lite-1

# Version
VERSION = 1.13.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/smol-rs/futures-lite

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/futures-lite/futures-lite-1.13.0.crate

# short summary of what the package provides
SUMMARY = Futures, streams, and async I/O combinators

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "futures-lite"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-futures-lite-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

