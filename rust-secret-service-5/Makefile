# Name of the package
NAME = rust-secret-service-5

# Version
VERSION = 5.2.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/hwchen/secret-service-rs.git

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/secret-service/secret-service-5.2.0.crate

# short summary of what the package provides
SUMMARY = Library to interface with Secret Service API

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "secret-service"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-secret-service-5:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

