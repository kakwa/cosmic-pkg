# Name of the package
NAME = rust-brotli-decompressor-5

# Version
VERSION = 5.0.3

# Revision number
RELEASE = 1

# URL of the project
URL = https://github.com/dropbox/rust-brotli-decompressor

# URL of the upstream source archive
URL_SRC = https://static.crates.io/crates/brotli-decompressor/brotli-decompressor-5.0.3.crate

# short summary of what the package provides
SUMMARY = A brotli decompressor that with an interface avoiding the rust stdlib. This makes it suitable for embedded devices and kernels. It is designed with a pluggable allocator so that the standard lib's allocator may be employed. The default build also includes a stdlib allocator and stream interface. Disable this with --features=no-stdlib. Alternatively, --features=unsafe turns off array bounds checks and memory initialization but provides a safe interface for the caller.  Without adding the --features=unsafe argument, all included code is safe. For compression in addition to this library, download https://github.com/dropbox/rust-brotli 

# Long version of the summary
DESCRIPTION = Source code for Debianized Rust crate "brotli-decompressor"

# License of the upstream project
LICENSE = BSD-3-Clause/MIT

# NIST Vulnerability Database CPE pattern
#NVD_CPE_PATTERN=cpe:2.3:*:*:rust-brotli-decompressor-5:*:*:*:*:*

###############################################################################
# Rule #
###############################################################################

include buildenv/Makefile.common

# Recover the upstream sources from crates.io.
$(SOURCE_ARCHIVE): $(SOURCE_DIR) $(CACHE) Makefile MANIFEST
	@$(WGS) -u $(URL_SRC) -O $(notdir $(URL_SRC))
	@tar -xf $(CACHE_DIR)/$(notdir $(URL_SRC)) -C $(SOURCE_DIR) --strip-components=1
	@$(SOURCE_TAR_CMD)

