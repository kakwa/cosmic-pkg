# Name of the package
NAME = rust-test-log-0.2

# Version
VERSION = 0.2.21

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/d-e-s-o/test-log.git

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/test-log/test-log-0.2.21.crate

# short summary of what the package provides
SUMMARY = A replacement of the #[test] attribute that initializes logging and/or tracing infrastructure before running tests.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "test-log"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-test-log-0.2:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

