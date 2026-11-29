# Name of the package
NAME = rust-webpki-roots

# Version
VERSION = 1.0.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rustls/webpki-roots

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/webpki-roots/webpki-roots-1.0.2.crate

# short summary of what the package provides
SUMMARY = Mozilla's CA root certificates for use with webpki

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "webpki-roots"

# License of the upstream project
LICENSE = CDLA-Permissive-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-webpki-roots:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

