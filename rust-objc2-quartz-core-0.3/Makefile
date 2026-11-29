# Name of the package
NAME = rust-objc2-quartz-core-0.3

# Version
VERSION = 0.3.2

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/madsmtm/objc2

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/objc2-quartz-core/objc2-quartz-core-0.3.2.crate

# short summary of what the package provides
SUMMARY = Bindings to the QuartzCore/CoreAnimation framework

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "objc2-quartz-core"

# License of the upstream project
LICENSE = Zlib OR Apache-2.0 OR MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-objc2-quartz-core-0.3:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

