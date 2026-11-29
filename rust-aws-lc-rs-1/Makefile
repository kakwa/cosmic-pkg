# Name of the package
NAME = rust-aws-lc-rs-1

# Version
VERSION = 1.18.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/aws/aws-lc-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/aws-lc-rs/aws-lc-rs-1.18.2.crate

# short summary of what the package provides
SUMMARY = aws-lc-rs is a cryptographic library using AWS-LC for its cryptographic operations. This library strives to be API-compatible with the popular Rust library named ring.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "aws-lc-rs"

# License of the upstream project
LICENSE = ISC AND (Apache-2.0 OR ISC)

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-aws-lc-rs-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

