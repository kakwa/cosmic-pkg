# Name of the package
NAME = rust-rustls-platform-verifier-android

# Version
VERSION = 0.2.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/rustls/rustls-platform-verifier

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/rustls-platform-verifier-android/rustls-platform-verifier-android-0.2.0.crate

# short summary of what the package provides
SUMMARY = The internal JVM support component of the rustls-platform-verifier crate. You shouldn't depend on this directly.

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "rustls-platform-verifier-android"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-rustls-platform-verifier-android:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

