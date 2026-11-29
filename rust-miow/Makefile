# Name of the package
NAME = rust-miow

# Version
VERSION = 0.6.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/yoshuawuyts/miow

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/miow/miow-0.6.1.crate

# short summary of what the package provides
SUMMARY = A zero overhead I/O library for Windows, focusing on IOCP and async I/O abstractions.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "miow"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-miow:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

