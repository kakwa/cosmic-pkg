# Name of the package
NAME = rust-aws-lc-sys-0.46

# Version
VERSION = 0.46.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/aws/aws-lc-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/aws-lc-sys/aws-lc-sys-0.46.0.crate

# short summary of what the package provides
SUMMARY = AWS-LC is a general-purpose cryptographic library maintained by the AWS Cryptography team for AWS and their customers. It іs based on code from the Google BoringSSL project and the OpenSSL project.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "aws-lc-sys"

# License of the upstream project
LICENSE = ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-aws-lc-sys-0.46:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

