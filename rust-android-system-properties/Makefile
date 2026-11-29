# Name of the package
NAME = rust-android-system-properties

# Version
VERSION = 0.1.6

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/nical/android_system_properties

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/android_system_properties/android_system_properties-0.1.6.crate

# short summary of what the package provides
SUMMARY = Minimal Android system properties wrapper

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "android_system_properties"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-android-system-properties:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

