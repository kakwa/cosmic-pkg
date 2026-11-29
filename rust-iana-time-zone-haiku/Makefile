# Name of the package
NAME = rust-iana-time-zone-haiku

# Version
VERSION = 0.1.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/strawlab/iana-time-zone

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/iana-time-zone-haiku/iana-time-zone-haiku-0.1.2.crate

# short summary of what the package provides
SUMMARY = iana-time-zone support crate for Haiku OS

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "iana-time-zone-haiku"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-iana-time-zone-haiku:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

