# Name of the package
NAME = cosmic-theme-bundles

# Version
VERSION = 1.0.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/cosmic-theme-bundles

# URL of the upstream source archive
URL_SRC = $(URL)/archive/792870f4adbe13eb5c178f530f7e5b7aedfc6bb6.tar.gz

# short summary of what the package provides
SUMMARY = Built-in theme bundles for the COSMIC desktop

# Long version of the summary
DESCRIPTION = Built-in theme bundles for the COSMIC desktop environment.

# License of the upstream project
LICENSE = CC-BY-SA-4.0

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
