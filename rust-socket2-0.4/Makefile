# Name of the package
NAME = rust-socket2-0.4

# Version
VERSION = 0.4.10

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rust-lang/socket2

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/socket2/socket2-0.4.10.crate

# short summary of what the package provides
SUMMARY = Utilities for handling networking sockets with a maximal amount of configuration possible intended.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "socket2"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-socket2-0.4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

