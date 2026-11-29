# Name of the package
NAME = rust-new-mime-guess

# Version
VERSION = 4.0.4

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/Lynnesbian/mime_guess

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/new_mime_guess/new_mime_guess-4.0.4.crate

# short summary of what the package provides
SUMMARY = A simple crate for associating MIME types to file extensions.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "new_mime_guess"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-new-mime-guess:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

