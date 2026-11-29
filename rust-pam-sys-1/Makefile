# Name of the package
NAME = rust-pam-sys-1

# Version
VERSION = 1.0.0~alpha5

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/1wilkens/pam-sys.git

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/pam-sys/pam-sys-1.0.0-alpha5.crate

# short summary of what the package provides
SUMMARY = FFI wrappers for the Linux Pluggable Authentication Modules (PAM)

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "pam-sys"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-pam-sys-1:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

