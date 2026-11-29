# Name of the package
NAME = rust-webpki-root-certs

# Version
VERSION = 1.0.9

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rustls/webpki-roots

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/webpki-root-certs/webpki-root-certs-1.0.9.crate

# short summary of what the package provides
SUMMARY = Mozilla trusted certificate authorities in self-signed X.509 format for use with crates other than webpki

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "webpki-root-certs"

# License of the upstream project
LICENSE = CDLA-Permissive-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-webpki-root-certs:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

