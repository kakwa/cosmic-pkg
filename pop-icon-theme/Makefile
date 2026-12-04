# Name of the package
NAME = pop-icon-theme

# Version
VERSION = 3.5.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/icon-theme

# URL of the upstream source archive
URL_SRC = $(URL)/archive/refs/tags/v$(VERSION).tar.gz

# short summary of what the package provides
SUMMARY = Icon theme for the COSMIC desktop

# Long version of the summary
DESCRIPTION = Icon theme for the COSMIC desktop environment.

# License of the upstream project
LICENSE = LGPL-3+ or CC-BY-SA-4.0+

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
