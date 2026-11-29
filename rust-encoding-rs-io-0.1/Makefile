# Name of the package
NAME = rust-encoding-rs-io-0.1

# Version
VERSION = 0.1.8

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/BurntSushi/encoding_rs_io

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/encoding_rs_io/encoding_rs_io-0.1.8.crate

# short summary of what the package provides
SUMMARY = Streaming transcoding for encoding_rs

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "encoding_rs_io"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-encoding-rs-io-0.1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

