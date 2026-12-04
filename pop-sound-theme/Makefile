# Name of the package
NAME = pop-sound-theme

# Version
VERSION = 5.5.1

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/gtk-theme

# URL of the upstream source archive
URL_SRC = $(URL)/archive/25ea85d97126992024b03bfb4e4c3b0711c749ed.tar.gz

# short summary of what the package provides
SUMMARY = Sound theme for the COSMIC desktop

# Long version of the summary
DESCRIPTION = Sound theme for the COSMIC desktop environment.

# License of the upstream project
LICENSE = GPL-3.0+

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
