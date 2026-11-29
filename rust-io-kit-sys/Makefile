# Name of the package
NAME = rust-io-kit-sys

# Version
VERSION = 0.4.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/jtakakura/io-kit-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/io-kit-sys/io-kit-sys-0.4.1.crate

# short summary of what the package provides
SUMMARY = Bindings to IOKit for macOS

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "io-kit-sys"

# License of the upstream project
LICENSE = MIT / Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-io-kit-sys:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

