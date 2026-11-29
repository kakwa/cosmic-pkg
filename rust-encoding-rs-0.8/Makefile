# Name of the package
NAME = rust-encoding-rs-0.8

# Version
VERSION = 0.8.42

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/hsivonen/encoding_rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/encoding_rs/encoding_rs-0.8.42.crate

# short summary of what the package provides
SUMMARY = A Gecko-oriented implementation of the Encoding Standard

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "encoding_rs"

# License of the upstream project
LICENSE = (Apache-2.0 OR MIT) AND BSD-3-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-encoding-rs-0.8:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

