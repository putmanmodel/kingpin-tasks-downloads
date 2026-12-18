# Kingpin Tasks R7 RC1

**SQLite maintenance release for Apple Silicon macOS and VS Code Copilot**

Stephen A Putman Jr publishes Kingpin Tasks as PUTMAN Logic. R7 RC1 corrects the early SQLite write-lock release described in the [SQLite advisory](../../SQLITE-ADVISORY.md). Use the [installation guide](INSTALL.md) for a fresh installation or the [R6-to-R7 upgrade procedure](UPGRADE-R6-TO-R7.md) to carry forward R6 state. [Release notes](RELEASE-NOTES.md)

## System requirements

The qualified setup uses an Apple M1 Mac mini (`Macmini9,1`), macOS 26.6.2 (`25G83`), Gatekeeper, Safari 26.6.2 (`21624.5.1.11.3`), VS Code 1.148.0, and the existing local GitHub Copilot profile. The reference Copilot Chat version is 0.76.0. Setup uses signed [python.org Python 3.14.11](docs/owner.md#verify-python-before-setup), fetches five hash-pinned wheels over HTTPS, and includes Node 24.14.1. Use an on-device Copilot session and Copilot Global.

For Ubuntu 24.04 LTS, see the separate [LNX-05b Linux release](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/d519c271cb8012a6aa2cc099e9187bc71dafa6d5/releases/lnx-05b/README.md). Windows is deferred, and BoxLite Cloud remains gated. Keep R5 state with its original installation and seek an assisted migration.

## Download

Open the [public R7 RC1 download folder](https://drive.proton.me/urls/YC3H2CW66C#fblKOKf4gVF5) and save the three files individually in Safari. Turn off **Open “safe” files after downloading** so the archive stays compressed. Leave Gatekeeper and browser quarantine enabled. Obtain the [verifier](verify-install.sh) and [publisher public key](kingpin-publisher.pub) separately from this release record as raw files.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `kingpin-tasks-r7-rc1-darwin-arm64.tar.gz` | 39,718,518 | `a4177ee5c3f35c91b7e9605b1acd8650b60fdadf566d44e8c9d78635b918bdbf` |
| `kingpin-tasks-r7-rc1-darwin-arm64.tar.gz.sha256` | 107 | `430e215a1bced7fe39346071811e3a5fa6444c6c7e483d9b501c3c1d540a7073` |
| `kingpin-tasks-r7-rc1-darwin-arm64.tar.gz.sha256.sig` | 318 | `3e3719fd1a0b05d43d1789482c049c40adb890a5c7e2f29353d4752c542a405d` |
| `verify-install.sh` | 3,491 | `d6cafa44a7e36ed1228533d5e2a78b4c27d2799ceb820e8a8e9834b4b1b16329` |

## Verify and install

Start from the [PUTMAN Logic publisher profile](https://github.com/putmanmodel) and check the [live release index](../README.md) for revocation notices. The detached OpenSSH Ed25519 signature authenticates the checksum statement for `kingpin-tasks-publisher` in namespace `kingpin-tasks-release`.

Verify the [Python prerequisite](docs/owner.md#verify-python-before-setup) before setup. Save the three release files, verifier, and key into a fresh folder, such as `~/Downloads/Kingpin Tasks R7`. Adjust the directory in this command if needed. The command uses the default installation paths. For R6 upgrades, follow the [staging instructions](UPGRADE-R6-TO-R7.md) before running setup.

```sh
(
  set -eu
  cd "$HOME/Downloads/Kingpin Tasks R7"
  archive=kingpin-tasks-r7-rc1-darwin-arm64.tar.gz
  printf '%s\n' \
    'd6cafa44a7e36ed1228533d5e2a78b4c27d2799ceb820e8a8e9834b4b1b16329  verify-install.sh' \
    "a4177ee5c3f35c91b7e9605b1acd8650b60fdadf566d44e8c9d78635b918bdbf  $archive" \
    "430e215a1bced7fe39346071811e3a5fa6444c6c7e483d9b501c3c1d540a7073  $archive.sha256" \
    "3e3719fd1a0b05d43d1789482c049c40adb890a5c7e2f29353d4752c542a405d  $archive.sha256.sig" |
    /usr/bin/shasum -a 256 -c -
  /bin/sh ./verify-install.sh setup "$PWD" "$PWD/kingpin-publisher.pub" \
    'SHA256:y0g5UkHB7g+HXBDz/3ZfsGJ+aebhg7xoJUAVkQUsEs4'
)
```

Setup reports `readiness: "verified_on_this_machine"` and prints the generated Copilot configuration path. For an existing R6 installation, use separate staging paths as described in the [upgrade procedure](UPGRADE-R6-TO-R7.md). [Connect Copilot](INSTALL.md#connect-and-use-copilot) · [Public-use terms](../../PUBLIC-USE-TERMS.md) · [Third-party notices](../../THIRD-PARTY-NOTICES.md)
