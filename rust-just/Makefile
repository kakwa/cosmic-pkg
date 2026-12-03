# Name of the package
NAME = rust-just

# Version
VERSION = 1.59.0

# Revision number 
RELEASE = 1

# URL of the project 
URL = https://github.com/casey/just

# URL of the upstream source archive
URL_SRC = $(URL)/archive/refs/tags/$(VERSION).tar.gz

# short summary of what the package provides
SUMMARY = Save and run project-specific commands

# Long version of the summary, but I'm lazy
DESCRIPTION = Just is a command runner with a configuration file similar to Makefile but can be written in arbitrary languages.

# License of the upstream project
LICENSE = CC0-1.0

# NIST Vulnerability Database CPE pattern (default: cpe:2.3:*:*:$(NAME):*)
NVD_CPE_PATTERN=cpe:2.3:*:*:just:*:*:*:*:*

# Comma separated list of CVEs to ignore
#NVD_IGNORE_CVES=CVE-2023-1234,CVE-2023-5678

# Minimum Version for CVEs (default: $(VERSION))
# Set to 0 for all CVEs
NVD_MIN_VERSION=1.59.0

# Distribution versions to skip
#
# format: space separated list of rules.
# each rule have the format "<op>:<dist>:<version>", with:
#   <op>:      the operation (must be  '>', '>=', '<', '<=' or '=')
#   <dist>:    the distribution code name (examples: 'deb', 'el', 'fc')
#   <version>: the version number to ignore
#
SKIP=>=:deb:14 >=:el:0 >=:fc:0 >=:ubu:24.4

###############################################################################
# Rule #
########

# Including common rules and targets 
COWBUILD_BUILD_ADDITIONAL_ARGS=--use-network yes

include buildenv/Makefile.common

# preparation hook for sources
# source archive must be recovered here, optionaly reworked, and
# moved to $(SOURCE_ARCHIVE) (the expected path of the source archive for the
# rest of the build)
#
# $(WGS) should be the prefered way to recover archives
# (add checksum against a manifest file).
# use 'make manifest' to generate/update this manifest file.

$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(NAME)-$(VERSION).tar.gz
	@tar -xf $(CACHE_DIR)/$(NAME)-$(VERSION).tar.gz -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)
