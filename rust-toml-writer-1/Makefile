# Name of the package
NAME = rust-toml-writer-1

# Version
VERSION = 1.1.3+spec-1.1.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/toml-rs/toml

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/toml_writer/toml_writer-1.1.3+spec-1.1.0.crate

# short summary of what the package provides
SUMMARY = A low-level interface for writing out TOML


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "toml_writer"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-toml-writer-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

