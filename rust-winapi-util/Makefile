# Name of the package
NAME = rust-winapi-util

# Version
VERSION = 0.1.11

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/BurntSushi/winapi-util

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/winapi-util/winapi-util-0.1.11.crate

# short summary of what the package provides
SUMMARY = A dumping ground for high level safe wrappers over windows-sys.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "winapi-util"

# License of the upstream project
LICENSE = Unlicense OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-winapi-util:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

