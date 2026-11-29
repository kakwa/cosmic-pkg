# Name of the package
NAME = rust-polling-2

# Version
VERSION = 2.8.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/smol-rs/polling

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/polling/polling-2.8.0.crate

# short summary of what the package provides
SUMMARY = Portable interface to epoll, kqueue, event ports, and IOCP

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "polling"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-polling-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

