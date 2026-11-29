# Name of the package
NAME = rust-zvariant-utils-2

# Version
VERSION = 2.1.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/dbus2/zbus/

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/zvariant_utils/zvariant_utils-2.1.0.crate

# short summary of what the package provides
SUMMARY = Various utilities used internally by the zvariant crate.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "zvariant_utils"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-zvariant-utils-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

