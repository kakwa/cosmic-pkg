# Name of the package
NAME = rust-zbus

# Version.  We repackage upstream zbus 6.3.0 (from Debian sid) as crate
# version 6.4.0 so that the depin "highest-wins" resolver picks this package
# over librust-zbus-dev 6.3.0 from Debian sid.  The crate version is bumped
# by debian/patches/0001 and the Debian package version follows it so the
# .deb (6.4.0-1~amk+deb15) sorts above sid's 6.3.0-2 and apt prefers it.
# This is a PROBE package: a no-op `async-io`/`blocking-api` feature is added
# (debian/patches/0002) so cargo RESOLUTION of the cosmic stack's zbus-5-era
# deps succeeds against zbus 6, letting us quantify the real zbus-5 to zbus-6
# compile breakage. It intentionally does NOT restore the zbus-5 API.
VERSION = 6.4.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://crates.io/crates/zbus

# URL of the upstream source archive (the 6.3.0 crate; repackaged above)
URL_SRC = https://static.crates.io/crates/zbus/zbus-6.3.0.crate

# short summary of what the package provides
SUMMARY = API for D-Bus communication and its wire format - Rust source code

# Long version of the summary, but I'm lazy
DESCRIPTION = Source code for Debianized Rust crate "zbus"

# License of the upstream project
LICENSE = MIT

# NIST Vulnerability Database CPE pattern (default: cpe:2.3:*:*:$(NAME):*)
# CPE values can be discovered at: https://kakwa.github.io/cpe-search/
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-rfd:*:*:*:*:*

# Comma separated list of CVEs to ignore
#NVD_IGNORE_CVES=CVE-2023-1234,CVE-2023-5678

# Minimum Version for CVEs (default: $(VERSION))
# Set to 0 for all CVEs
#NVD_MIN_VERSION=0.0.1

# Distribution versions to skip
#
# format: space separated list of rules.
# each rule have the format "<op>:<dist>:<version>", with:
#   <op>:      the operation (must be  '>', '>=', '<', '<=' or '=')
#   <dist>:    the distribution code name (examples: 'deb', 'el', 'fc')
#   <version>: the version number to ignore
#
#SKIP=<=:deb:8 <=:el:6 <=:fc:29 <=:ubu:18.4

###############################################################################
# Rule #
########

# example of source recovery url
#URL_SRC=$(URL)/archive/$(VERSION).tar.gz

# Including common rules and targets 
include buildenv/Makefile.common

# preparation hook for sources
# source archive must be recovered here, optionaly reworked, and
# moved to $(SOURCE_ARCHIVE) (the expected path of the source archive for the
# rest of the build)
#
# $(WGS) should be the prefered way to recover archives
# (add checksum against a manifest file).
# use 'make manifest' to generate/update this manifest file.

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

# Example of simple recovery, with good upstream
#$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
#	$(WGS) -u $(URL_SRC) -o $(SOURCE_ARCHIVE)

# more complex case with upstream source rework and rebuilding of the tar
#$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
#	$(WGS) -u $(URL_SRC) -o $(BUILD_DIR)/$(NAME)-$(VERSION).tar.gz
#	mkdir -p $(BUILD_DIR)/tmp
#	tar -vxf $(BUILD_DIR)/$(NAME)-$(VERSION).tar.gz -C $(BUILD_DIR)/tmp
#	rm -rf $(BUILD_DIR)/tmp/$(NAME)-$(VERSION)/debian
#	mv $(BUILD_DIR)/tmp/$(NAME)-$(VERSION)/* $(SOURCE_DIR)
#	rm -rf $(BUILD_DIR)/tmp
#	rm -f $(BUILD_DIR)/$(NAME)-$(VERSION).tar.gz
#	$(SOURCE_TAR_CMD)
