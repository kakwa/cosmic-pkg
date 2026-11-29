# Name of the package
NAME = rust-spin-0.9

# Version
VERSION = 0.9.9

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/mvdnes/spin-rs.git

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/spin/spin-0.9.9.crate

# short summary of what the package provides
SUMMARY = Spin-based synchronization primitives

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "spin"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-spin-0.9:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

