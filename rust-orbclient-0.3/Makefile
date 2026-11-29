# Name of the package
NAME = rust-orbclient-0.3

# Version
VERSION = 0.3.55

# Revision number
RELEASE = 1

# URL of the project
URL = https://gitlab.redox-os.org/redox-os/orbclient

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/orbclient/orbclient-0.3.55.crate

# short summary of what the package provides
SUMMARY = The Orbital Client Library

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "orbclient"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-orbclient-0.3:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

