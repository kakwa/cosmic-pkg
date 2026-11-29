# Name of the package
NAME = rust-kqueue

# Version
VERSION = 1.2.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://gitlab.com/rust-kqueue/rust-kqueue

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/kqueue/kqueue-1.2.1.crate

# short summary of what the package provides
SUMMARY = kqueue interface for BSDs

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "kqueue"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-kqueue:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

