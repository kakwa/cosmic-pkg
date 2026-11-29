# Name of the package
NAME = rust-avif-serialize-0.8

# Version
VERSION = 0.8.9

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/kornelski/avif-serialize

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/avif-serialize/avif-serialize-0.8.9.crate

# short summary of what the package provides
SUMMARY = Minimal writer for AVIF header structure (MPEG/HEIF/MIAF/ISO-BMFF)

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "avif-serialize"

# License of the upstream project
LICENSE = BSD-3-Clause

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-avif-serialize-0.8:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

