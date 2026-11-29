# Name of the package
NAME = rust-find-crate-0.6

# Version
VERSION = 0.6.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/taiki-e/find-crate

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/find-crate/find-crate-0.6.3.crate

# short summary of what the package provides
SUMMARY = Find the crate name from the current Cargo.toml.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "find-crate"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-find-crate-0.6:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

