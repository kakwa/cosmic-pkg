# Name of the package
NAME = rust-libredox

# Version
VERSION = 0.1.25

# Revision number
RELEASE = 1

# URL of the project
URL = https://gitlab.redox-os.org/redox-os/libredox.git

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/libredox/libredox-0.1.25.crate

# short summary of what the package provides
SUMMARY = Redox stable ABI

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "libredox"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-libredox:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

