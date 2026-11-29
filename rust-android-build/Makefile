# Name of the package
NAME = rust-android-build

# Version
VERSION = 0.1.4

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/project-robius/android-build

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/android-build/android-build-0.1.4.crate

# short summary of what the package provides
SUMMARY = A build-time dependency to compile Java source files for Android as part of a Rust build. Use this from your `build.rs` Cargo build script.


# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "android-build"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-android-build:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

