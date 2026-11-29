# Name of the package
NAME = rust-kdl-6

# Version
VERSION = 6.5.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/kdl-org/kdl-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/kdl/kdl-6.5.0.crate

# short summary of what the package provides
SUMMARY = Document-oriented KDL parser and API. Allows formatting/whitespace/comment-preserving parsing and modification of KDL text.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "kdl"

# License of the upstream project
LICENSE = Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-kdl-6:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

