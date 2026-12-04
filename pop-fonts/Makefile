# Name of the package
NAME = pop-fonts

# Version
VERSION = 1.0.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/fonts

# URL of the upstream source archive
URL_SRC = $(URL)/archive/2da23d5e76bf724c49875e8fd328e1fd5a6de80e.tar.gz

# short summary of what the package provides
SUMMARY = Fonts for the COSMIC desktop

# Long version of the summary
DESCRIPTION = Fonts for the COSMIC desktop environment.

# License of the upstream project
LICENSE = SIL-OFL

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
