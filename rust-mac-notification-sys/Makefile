# Name of the package
NAME = rust-mac-notification-sys

# Version
VERSION = 0.6.15

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/h4llow3En/mac-notification-sys

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/mac-notification-sys/mac-notification-sys-0.6.15.crate

# short summary of what the package provides
SUMMARY = Thin wrapper around macOS Notifications.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "mac-notification-sys"

# License of the upstream project
LICENSE = MIT/Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-mac-notification-sys:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

