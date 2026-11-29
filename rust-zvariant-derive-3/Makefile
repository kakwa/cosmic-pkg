# Name of the package
NAME = rust-zvariant-derive-3

# Version
VERSION = 3.15.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/dbus2/zbus/

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/zvariant_derive/zvariant_derive-3.15.2.crate

# short summary of what the package provides
SUMMARY = D-Bus & GVariant encoding & decoding

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "zvariant_derive"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-zvariant-derive-3:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

