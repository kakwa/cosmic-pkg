[![Build Packages Repositories](https://github.com/kakwa/cosmic-pkg/actions/workflows/repos.yml/badge.svg)](https://github.com/kakwa/cosmic-pkg/actions/workflows/repos.yml)
[![CVEs/NVD Check](https://github.com/kakwa/cosmic-pkg/actions/workflows/vulncheck.yml/badge.svg)](https://github.com/kakwa/cosmic-pkg/actions/workflows/vulncheck.yml)

# cosmic-pkg

<p align="center">
  <a href="https://www.debian.org/">
    <img src="https://upload.wikimedia.org/wikipedia/commons/d/d3/Debian-OpenLogo-Horizontal.svg" height="64" alt="Debian" />
  </a>
  <img src="https://raw.githubusercontent.com/kakwa/cosmic-pkg/main/assets/plus.svg" height="64" alt="+" />
  <a href="https://system76.com/cosmic">
    <img src="https://upload.wikimedia.org/wikipedia/commons/b/b7/Cosmic_logo_neutral_%2B_gradient_full.svg" height="64" alt="COSMIC Desktop" />
  </a>
</p>

This repository contains the packaging of [POP! OS](https://pop.system76.com/) [COSMIC Desktop](https://github.com/pop-os/cosmic-epoch) for Debian (`trixie`, `forky` and `sid`).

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
