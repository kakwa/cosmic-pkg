# Name of the package
NAME = rust-zbus

# Version.  This is a Debian LABEL chosen so that this package sorts above
# Debian sid's librust-zbus-dev 6.3.0-2 (release 99 > 2) and is therefore
# installed instead of it.  The crate inside is the REAL zbus 5.19.0 from
# crates.io (see URL_SRC), which is what the cosmic stack's zbus-5-era
# dependencies (logind-zbus, timedate-zbus, upower-dbus, zbus-systemd,
# libcosmic single-instance) actually require: zbus ^5.x with the genuine
# `async-io` and `blocking-api` features.
VERSION = 6.3.0

# Revision number
RELEASE = 99

# URL of the project
URL = https://crates.io/crates/zbus

# URL of the upstream source archive (the real zbus 5.19.0 crate)
URL_SRC = https://static.crates.io/crates/zbus/zbus-5.19.0.crate

# short summary of what the package provides
SUMMARY = API for D-Bus communication and its wire format - Rust source code

# Long version of the summary, but I'm lazy
DESCRIPTION = Source code for Debianized Rust crate "zbus"

# License of the upstream project
LICENSE = MIT OR Apache-2.0

# NIST Vulnerability Database CPE pattern (default: cpe:2.3:*:*:$(NAME):*)
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-zbus:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

# Including common rules and targets
include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)
