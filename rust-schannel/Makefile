# Name of the package
NAME = rust-schannel

# Version
VERSION = 0.1.30

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/steffengy/schannel-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/schannel/schannel-0.1.30.crate

# short summary of what the package provides
SUMMARY = Schannel bindings for rust, allowing SSL/TLS (e.g. https) without openssl

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "schannel"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-schannel:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

