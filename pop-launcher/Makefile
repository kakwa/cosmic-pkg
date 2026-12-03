# Name of the package
NAME = pop-launcher

# Version
VERSION = 1.12.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/launcher

# URL of the upstream source archive
URL_SRC = $(URL)/archive/refs/tags/epoch-$(VERSION).tar.gz

# short summary of what the package provides
SUMMARY = Modular IPC-based desktop launcher service

# Long version of the summary
DESCRIPTION = Modular IPC-based desktop launcher service for the COSMIC desktop environment.

# License of the upstream project
LICENSE = MPL-2.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:pop-launcher:*:*:*:*:*

# Distribution versions to skip
#SKIP=<=:deb:8 <=:el:6 <=:fc:29 <=:ubu:18.4

COWBUILD_BUILD_ADDITIONAL_ARGS=--use-network yes

###############################################################################
# Rule #
########

# Including common rules and targets
include buildenv/Makefile.common

# Recover the upstream sources and remove the upstream Debian packaging.
# Recreate the Debian source configuration needed for the source package build.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(NAME)-$(VERSION).tar.gz
	@tar -xf $(CACHE_DIR)/$(NAME)-$(VERSION).tar.gz -C $(SOURCE_DIR) --strip-components=1
	@rm -rf $(SOURCE_DIR)/debian
	@mkdir -p $(SOURCE_DIR)/debian/source
	@printf '3.0 (quilt)\n' > $(SOURCE_DIR)/debian/source/format
	@printf 'tar-ignore=.cargo\ntar-ignore=target\ntar-ignore=vendor\ntar-ignore=vendor.tar\nextend-diff-ignore=^\.cargo/\nextend-diff-ignore=^target/\nextend-diff-ignore=^vendor/\nextend-diff-ignore=^vendor\.tar$$\n' > $(SOURCE_DIR)/debian/source/options
	@$(SOURCE_TAR_CMD)
