# Name of the package
NAME = rust-uds-windows

# Version
VERSION = 1.2.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/haraldh/rust_uds_windows

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/uds_windows/uds_windows-1.2.1.crate

# short summary of what the package provides
SUMMARY = Unix Domain Sockets for Windows!

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "uds_windows"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-uds-windows:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

