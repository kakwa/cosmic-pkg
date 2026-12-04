[![Build Packages Repositories](https://github.com/kakwa/cosmic-pkg/actions/workflows/repos.yml/badge.svg)](https://github.com/kakwa/cosmic-pkg/actions/workflows/repos.yml)
[![CVEs/NVD Check](https://github.com/kakwa/cosmic-pkg/actions/workflows/vulncheck.yml/badge.svg)](https://github.com/kakwa/cosmic-pkg/actions/workflows/vulncheck.yml)

# cosmic-pkg

The `.deb` repositories are available at the following url: https://kakwa.github.io/cosmic-pkg/

## Ubuntu/Debian

If you are using `Ubuntu`/`Debian`, here how to install the repository:

```shell
# If you are not root
export SUDO=sudo

# Get your OS version
. /etc/os-release
# Get the architecture
ARCH=$(dpkg --print-architecture)

# Add the GPG key
${SUDO} install -dm755 /etc/apt/keyrings
wget -qO - https://kakwa.github.io/cosmic-pkg/GPG-KEY.pub | \
    ${SUDO} tee /etc/apt/keyrings/cosmic-pkg.asc >/dev/null

# Add the repository
cat << EOF | ${SUDO} tee /etc/apt/sources.list.d/cosmic-pkg.sources
Types: deb
URIs: https://kakwa.github.io/cosmic-pkg/deb.${VERSION_CODENAME}.${ARCH}/
Suites: ${VERSION_CODENAME}
Components: main
Architectures: ${ARCH}
Signed-By: /etc/apt/keyrings/cosmic-pkg.asc
EOF

# update
${SUDO} apt update
```

# Build The `.deb` Repositories

This project uses [Pakste](https://github.com/kakwa/pakste).

Check the [Pakste Documention](https://kakwa.github.io/pakste/) for more details.
