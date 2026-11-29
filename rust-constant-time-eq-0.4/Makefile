# Name of the package
NAME = rust-constant-time-eq-0.4

# Version
VERSION = 0.4.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/cesarb/constant_time_eq

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/constant_time_eq/constant_time_eq-0.4.2.crate

# short summary of what the package provides
SUMMARY = Compares two equal-sized byte strings in constant time.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "constant_time_eq"

# License of the upstream project
LICENSE = CC0-1.0 OR MIT-0 OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-constant-time-eq-0.4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

