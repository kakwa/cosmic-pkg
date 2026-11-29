# Name of the package
NAME = rust-nom-locate-4

# Version
VERSION = 4.2.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/fflorent/nom_locate

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/nom_locate/nom_locate-4.2.0.crate

# short summary of what the package provides
SUMMARY = A special input type for nom to locate tokens

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "nom_locate"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-nom-locate-4:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

