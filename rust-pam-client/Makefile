# Name of the package
NAME = rust-pam-client

# Version
VERSION = 0.5.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://gitlab.com/cg909/rust-pam-client/

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/pam-client/pam-client-0.5.0.crate

# short summary of what the package provides
SUMMARY = Application API wrapper to Pluggable Authentication Modules - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "pam-client"

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-pam-client:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

