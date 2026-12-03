# Name of the package
NAME = xdg-desktop-portal-cosmic

# Version
VERSION = 1.12.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/xdg-desktop-portal-cosmic

# URL of the upstream source archive
URL_SRC = $(URL)/archive/refs/tags/epoch-$(VERSION).tar.gz

# short summary of what the package provides
SUMMARY = COSMIC backend for xdg-desktop-portal

# Long version of the summary
DESCRIPTION = XDG desktop portal backend for the COSMIC desktop environment.

# License of the upstream project
LICENSE = GPL-3.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:xdg-desktop-portal-cosmic:*:*:*:*:*

# Distribution versions to skip
#SKIP=<=:deb:8 <=:el:6 <=:fc:29 <=:ubu:18.4

###############################################################################
# Rule #
########

# Including common rules and targets
COWBUILD_BUILD_ADDITIONAL_ARGS=--use-network yes

include buildenv/Makefile.common

# Recover the upstream sources, keeping the upstream Debian packaging.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(NAME)-$(VERSION).tar.gz
	@tar -xf $(CACHE_DIR)/$(NAME)-$(VERSION).tar.gz -C $(SOURCE_DIR) --strip-components=1
	@if [ "$(DIST_TAG)" -le 13 ];then rm -f $(SOURCE_DIR)/debian/source/format;fi
	@$(SOURCE_TAR_CMD)
