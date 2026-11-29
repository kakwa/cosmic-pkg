# Name of the package
NAME = rust-notify-rust-4

# Version
VERSION = 4.18.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/hoodie/notify-rust

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/notify-rust/notify-rust-4.18.2.crate

# short summary of what the package provides
SUMMARY = Show desktop notifications (linux, bsd, mac). Pure Rust dbus client and server.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "notify-rust"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-notify-rust-4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

