# Name of the package
NAME = rust-fluent-0.16

# Version
VERSION = 0.16.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/projectfluent/fluent-rs

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/fluent/fluent-0.16.1.crate

# short summary of what the package provides
SUMMARY = A localization system designed to unleash the entire expressive power of natural language translations.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "fluent"

# License of the upstream project
LICENSE = Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-fluent-0.16:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

