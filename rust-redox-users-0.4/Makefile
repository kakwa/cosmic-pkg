# Name of the package
NAME = rust-redox-users-0.4

# Version
VERSION = 0.4.6

# Revision number
RELEASE = 1

# URL of the project
URL = https://gitlab.redox-os.org/redox-os/users

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/redox_users/redox_users-0.4.6.crate

# short summary of what the package provides
SUMMARY = A Rust library to access Redox users and groups functionality

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "redox_users"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-redox-users-0.4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

