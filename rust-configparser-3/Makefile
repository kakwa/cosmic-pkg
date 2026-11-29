# Name of the package
NAME = rust-configparser-3

# Version
VERSION = 3.3.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/QEDK/configparser-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/configparser/configparser-3.3.0.crate

# short summary of what the package provides
SUMMARY = A simple configuration parsing utility with no dependencies that allows you to parse INI and ini-style syntax. You can use this to write Rust programs which can be customized by end users easily.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "configparser"

# License of the upstream project
LICENSE = MIT OR LGPL-3.0-or-later

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-configparser-3:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

