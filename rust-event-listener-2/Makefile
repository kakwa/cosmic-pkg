# Name of the package
NAME = rust-event-listener-2

# Version
VERSION = 2.5.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/smol-rs/event-listener

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/event-listener/event-listener-2.5.3.crate

# short summary of what the package provides
SUMMARY = Notify async tasks or threads

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "event-listener"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-event-listener-2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

