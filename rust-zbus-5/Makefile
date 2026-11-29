# Name of the package
NAME = rust-zbus-5

# Version
VERSION = 5.19.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/z-galaxy/zbus/

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/zbus/zbus-5.19.0.crate

# short summary of what the package provides
SUMMARY = API for D-Bus communication

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "zbus"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-zbus-5:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

