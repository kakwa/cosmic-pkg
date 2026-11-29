# Name of the package
NAME = rust-xdg-mime

# Version
VERSION = 0.4.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/ebassi/xdg-mime-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/xdg-mime/xdg-mime-0.4.0.crate

# short summary of what the package provides
SUMMARY = XDG MIME database access - Rust source code

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "xdg-mime"

# License of the upstream project
LICENSE = Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-xdg-mime:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

