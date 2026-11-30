#### DEB Build System
# -----------------

# Find distribution-specific Debian files
DEB_CONTENT_DIST := $(filter-out debian/control.dist.$(DIST) \
  debian/rules.dist.$(DIST) \
  debian/copyright.dist.$(DIST), \
  $(shell find debian -type f -name '*.dist.$(DIST)' -print) \
)

# Find base Debian files (excluding distribution-specific ones)
# Use files, not directories, so edits to files inside e.g. debian/patches/
# are seen by make and copied into the build tree.
DEB_CONTENT_BASE := $(filter-out \
  $(shell find debian -type f -name '*.dist.*' -print) \
  debian/changelog \
  debian/control \
  debian/rules \
  debian/copyright, \
  $(shell find debian -type f -print) \
)

# Select files to include in package
DEB_CONTENT_IN := $(DEB_CONTENT_DIST) \
  $(shell for f in $(DEB_CONTENT_BASE); do \
      if ! [ -e $$f.dist.$(DIST) ]; then echo $$f; fi; \
    done \
  )

# Output paths for processed files
DEB_CONTENT_OUT := $(subst .dist.$(DIST),,\
  $(addprefix $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/, \
    $(DEB_CONTENT_IN) \
  ) \
)

# Select distribution-specific files when available
ifneq ("$(wildcard debian/rules.dist.$(DIST))","")
DEB_RULE_IN := debian/rules.dist.$(DIST)
else
DEB_RULE_IN := debian/rules
endif

ifneq ("$(wildcard debian/control.dist.$(DIST))","")
DEB_CONTROL_IN := debian/control.dist.$(DIST)
else
DEB_CONTROL_IN := debian/control
endif

ifneq ("$(wildcard debian/copyright.dist.$(DIST))","")
DEB_COPYRIGHT_IN := debian/copyright.dist.$(DIST)
else
DEB_COPYRIGHT_IN := debian/copyright
endif

# Package source archive
DEB_ARCHIVE := $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)_$(VERSION).orig.tar.gz

# Full deb version
FULL_VERSION_DEB := $(VERSION)-$(RELEASE)~$(PKG_ORG)+$(DIST_CODE)$(DIST_TAG)

# Source package produced for this build. Build exactly this .dsc so stale
# artifacts from an older source version are never picked up by a wildcard.
DEB_DSC := $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)_$(FULL_VERSION_DEB).dsc

# Preparation dependencies
DEB_PREPARE := $(DEB_ARCHIVE) $(DEB_CONTENT_OUT) \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/changelog \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/control \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/rules \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/copyright

# Core Debian control files
DEB_CONTROL_RULE_COPYRIGHT := \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/control \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/rules \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/copyright

# Debian changelog file
DEB_CHANGELOG := \
  $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian/changelog

# Copy Debian packaging files
$(DEB_CONTENT_OUT): $(DEB_CONTENT_IN)
	@mkdir -p $(dir $@)
	@f=$(subst $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/,,$@); \
	if [ -e $$f.dist.$(DIST) ]; then \
		cp -f $$f.dist.$(DIST) $@; \
	else \
		cp -f $$f $@; \
	fi

# Quote $(1) for safe embedding as the RHS of a sed 's|..|..|' expression
# that the shell sees inside single quotes. Escapes, in order:
#   \  -> \\   (sed backslash, must go first)
#   &  -> \&   (sed RHS literal)
#   |  -> \|   (sed delimiter)
#   '  -> '\'' (shell single-quote escape)
define sedq
$(subst ','\'',$(subst |,\|,$(subst &,\&,$(subst \,\\,$(1)))))
endef

# Process control files with variable substitution
$(DEB_CONTROL_RULE_COPYRIGHT): $(DEB_CONTROL_IN) $(DEB_RULE_IN) $(DEB_COPYRIGHT_IN) Makefile
	@f=$(subst $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/,,$@); \
	if [ -e $$f.dist.$(DIST) ]; then \
		cp -rf $$f.dist.$(DIST) $@; \
	else \
		cp -rf $$f $@; \
	fi
	@sed -i 's|@NAME@|$(call sedq,$(PKGNAME))|'                      $@ || (rm -f $@; exit 1)
	@sed -i 's|@VERSION@|$(call sedq,$(VERSION))|'                   $@ || (rm -f $@; exit 1)
	@sed -i 's|@LICENSE@|$(call sedq,$(LICENSE))|'                   $@ || (rm -f $@; exit 1)
	@sed -i 's|@RELEASE@|$(call sedq,$(RELEASE))|'                   $@ || (rm -f $@; exit 1)
	@sed -i 's|@DESCRIPTION@|$(call sedq,$(DESCRIPTION))|'           $@ || (rm -f $@; exit 1)
	@sed -i 's|@SUMMARY@|$(call sedq,$(SUMMARY))|'                   $@ || (rm -f $@; exit 1)
	@sed -i 's|@URL@|$(call sedq,$(URL))|'                           $@ || (rm -f $@; exit 1)
	@sed -i 's|@MAINTAINER@|$(call sedq,$(MAINTAINER))|'             $@ || (rm -f $@; exit 1)
	@sed -i 's|@MAINTAINER_EMAIL@|$(call sedq,$(MAINTAINER_EMAIL))|' $@ || (rm -f $@; exit 1)
	@sed -i 's|@FULL_VERSION_DEB@|$(call sedq,$(FULL_VERSION_DEB))|' $@ || (rm -f $@; exit 1)

# Generate Debian changelog file
$(DEB_CHANGELOG): ./debian/changelog
	@mkdir -p $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION)/debian
	@printf "$(PKGNAME) ($(FULL_VERSION_DEB)) $(DIST); urgency=low\n" > $@
	@printf "\n  * New version\n\n" >> $@
	@printf " -- $(MAINTAINER) <$(MAINTAINER_EMAIL)>  %s\n" "Thu, 1 Jan 1970 00:00:00 +0000" >> $@

# Copy source archive to Debian build directory
$(DEB_ARCHIVE): $(SOURCE_ARCHIVE) | $(DIRECTORIES)
	@cp -f $(SOURCE_ARCHIVE) $(DEB_ARCHIVE)

# Ensure local repository directory exists
$(INDIVIDUAL_DEB_LOCAL_REPO_PATH)/Packages:
	@mkdir -p $(INDIVIDUAL_DEB_LOCAL_REPO_PATH)
	@touch $(INDIVIDUAL_DEB_LOCAL_REPO_PATH)/Packages

# Build Debian packages (local build)
$(BUILD_DIR)/pkg_built.deb.$(DIST): $(DEB_PREPARE) | $(DIRECTORIES) $(INDIVIDUAL_DEB_LOCAL_REPO_PATH)/Packages
	@tar -xf $(DEB_ARCHIVE) -C $(BUILD_DIR)/deb.$(DIST)
	@cd $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION) && \
	dpkg-buildpackage -us -uc; \
	if [ $$? -ne 0 ]; then \
		touch ../failure.$(DIST); \
		exit 1; \
	else \
		rm -f ../failure.$(DIST); \
	fi
	@find $(BUILD_DIR)/ -type f -name "*.deb" -print0 | xargs -0 -r mv -t $(OUT_DIR)/
	@find $(BUILD_DIR)/ -type f -name "*.orig.tar.gz" -print0 | xargs -0 -r cp -t $(OUT_SRC)/
	@find $(BUILD_DIR)/ -type f -name "*.dsc" -print0 | xargs -0 -r mv -t $(OUT_SRC)/
	@find $(BUILD_DIR)/ -type f -name "*debian.tar.xz" -print0 | xargs -0 -r mv -t $(OUT_SRC)/
	@touch $@

# Build Debian packages in a clean chroot environment (cowbuilder/pbuilder)
$(BUILD_DIR)/pkg_built_chroot.deb.$(DIST): $(DEB_PREPARE) | $(DIRECTORIES) $(INDIVIDUAL_DEB_LOCAL_REPO_PATH)/Packages
	@tar -xf $(DEB_ARCHIVE) -C $(BUILD_DIR)/deb.$(DIST)
	@cd $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION) && \
	if ls debian/patches/*.patch >/dev/null 2>&1; then \
		rm -rf .pc; QUILT_PATCHES=debian/patches quilt push -a; \
	fi
	@cd $(BUILD_DIR)/deb.$(DIST)/$(PKGNAME)-$(VERSION) && dpkg-source -b ./
	@$(SUDO) mkdir -p $(COW_DIR)/aptcache/
	
	# Setup or update cowbuilder environment if needed
	@if ! [ "$(SKIP_COWBUILDER_SETUP)" = "true" ]; then \
		flock -x /tmp/cowbuilder.$(DIST).lock -c ' \
		if [ "$(BUILDER)" = "cowbuilder" ]; then \
			TEST_FILE="$(COW_BASEPATH)/etc/hosts"; \
		else \
			TEST_FILE="$(COW_BASEPATH)"; \
		fi; \
		if ! [ -f $$TEST_FILE ]; then \
			export TMPDIR=/tmp/; \
			$(SUDO) rm -rf -- $(COW_BASEPATH); \
			$(SUDO) $(BUILDER) --create $(COWBUILDER_CREATE_ARGS) ; \
			ret=$$?; \
		else \
			export TMPDIR=/tmp/; \
			$(SUDO) $(BUILDER) --update $(COWBUILDER_UPDATE_ARGS) ; \
			        ret=$$?; \
		fi; exit $$ret;'; \
	fi
	
	# Build package in chroot
	@export TMPDIR=/tmp/; \
	$(SUDO) $(BUILDER) --build \
		--buildresult $(shell pwd)/$(OUT_DIR)/ \
		$(COWBUILDER_BUILD_ARGS) \
		$(DEB_DSC); \
	if [ $$? -ne 0 ]; then \
		touch $(BUILD_DIR)/failure.chroot.$(DIST).$(ARCH); \
		exit 1; \
	else \
		rm -f $(BUILD_DIR)/failure.chroot.$(DIST).$(ARCH); \
	fi
	
	# Move build artifacts to appropriate directories
	@find $(OUT_DIR)/ -type f -name "*.orig.tar.gz" -print0 | xargs -0 -r mv -t $(OUT_SRC)/
	@find $(OUT_DIR)/ -type f -name "*.dsc" -print0 | xargs -0 -r mv -t $(OUT_SRC)/
	@find $(OUT_DIR)/ -type f -name "*.changes" -print0 | xargs -0 -r mv -t $(OUT_SRC)/
	@find $(OUT_DIR)/ -type f -name "*.buildinfo" -print0 | xargs -0 -r mv -t $(OUT_SRC)/
	@find $(OUT_DIR)/ -type f -name "*debian.tar.xz" -print0 | xargs -0 -r mv -t $(OUT_SRC)/
	
	# Link built packages to local repository
	@find $(OUT_DIR) -type f -name "*$(DIST_CODE)$(DIST_TAG)*$(ARCH)*.deb" -print0 | \
		xargs -0 -r ln -f -t $(INDIVIDUAL_DEB_LOCAL_REPO_PATH)/
	@find $(OUT_DIR) -type f -name "*$(DIST_CODE)$(DIST_TAG)*all*.deb" -print0 | \
		xargs -0 -r ln -f -t $(INDIVIDUAL_DEB_LOCAL_REPO_PATH)/
	
	# Update package index if requested
	@if [ "$(UPDATE_REPO)" = "true" ]; then \
		cd $(INDIVIDUAL_DEB_LOCAL_REPO_PATH)/ && \
		dpkg-scanpackages . > Packages && \
		cd -; \
	fi
	
	# Set the build success marker
	@touch $@

# Helper target to get chroot path
deb_get_chroot_path:
	@echo $$(readlink -f $(COW_BASEPATH))


deb_shell_chroot:
	@-$(MAKE) deb_chroot COWBUILD_BUILD_ADDITIONAL_ARGS="$(COWBUILD_BUILD_ADDITIONAL_ARGS) --hookdir=$(shell pwd)/buildenv/pbuilder.hooks/"

# Conditional targets based on the TO_SKIP variable
ifneq ($(TO_SKIP), true)
# Build .deb in chroot (using cowbuilder or pbuilder)
deb_chroot: $(BUILD_DIR)/pkg_built_chroot.deb.$(DIST)

# Build .deb locally
deb: $(BUILD_DIR)/pkg_built.deb.$(DIST)
else
deb_chroot:
deb:
endif
#### END DEB targets
