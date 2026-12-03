# Name of the package
NAME = cosmic-osd

# Version
VERSION = 1.12.0

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/pop-os/cosmic-osd

# URL of the upstream source archive
URL_SRC = $(URL)/archive/refs/tags/epoch-$(VERSION).tar.gz

# short summary of what the package provides
SUMMARY = COSMIC on-screen display service

# Long version of the summary
DESCRIPTION = On-screen display service for the COSMIC desktop environment.

# License of the upstream project
LICENSE = GPL-3.0

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:cosmic-osd:*:*:*:*:*

# Distribution versions to skip
#SKIP=<=:deb:8 <=:el:6 <=:fc:29 <=:ubu:18.4

###############################################################################
# Rule #
########

# Including common rules and targets
COWBUILD_BUILD_ADDITIONAL_ARGS=--use-network yes

include buildenv/Makefile.common

# Recover the upstream sources, keeping the upstream Debian packaging and
# vendor the Rust dependencies so the build itself can run offline.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(NAME)-$(VERSION).tar.gz
	@tar -xf $(CACHE_DIR)/$(NAME)-$(VERSION).tar.gz -C $(SOURCE_DIR) --strip-components=1
	@if [ "$(DIST_TAG)" -le 13 ];then rm -f $(SOURCE_DIR)/debian/source/format;fi
	@cd $(SOURCE_DIR) && mkdir -p .cargo && \
	  cargo vendor --locked | head -n -1 > .cargo/config.toml && \
	  echo 'directory = "vendor"' >> .cargo/config.toml && \
	  tar pcf vendor.tar vendor && rm -rf vendor
	@$(SOURCE_TAR_CMD)
