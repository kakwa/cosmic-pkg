# Name of the package
NAME = appstream-data-pop

# Version
VERSION = 0.0.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/appstream-data

# URL of the upstream source archive
URL_SRC = $(URL)/archive/23d51d32ecf7c83fe5b304fcebf8643c2bb2effc.tar.gz

# short summary of what the package provides
SUMMARY = AppStream data for Pop!_OS

# Long version of the summary
DESCRIPTION = AppStream data for Pop!_OS.

# License of the upstream project
LICENSE = mixed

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
