# Name of the package
NAME = rust-litrs-1

# Version
VERSION = 1.0.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/LukasKalbertodt/litrs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/litrs/litrs-1.0.1.crate

# short summary of what the package provides
SUMMARY = Parse and inspect Rust literals (i.e. tokens in the Rust programming language representing fixed values). Particularly useful for proc macros, but can also be used outside of a proc-macro context.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "litrs"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-litrs-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

