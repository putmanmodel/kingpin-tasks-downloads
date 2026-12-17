# Kingpin Tasks — Initial Public Release

> **SQLite maintenance.** New installations of the affected releases are paused. Existing users should follow the [temporary SQLite guidance](../../SQLITE-ADVISORY.md).

**Apple Silicon macOS · VS Code Copilot** · Download version `R6 RC1`

Stephen A Putman Jr publishes Kingpin Tasks as PUTMAN Logic. Kingpin works
with GitHub Copilot in a local VS Code session. You control whether Copilot
can create, read, update and list tasks stored on your Mac.

## System requirements

This release supports the Apple M1 Mac mini (`Macmini9,1`) running
macOS 26.6.2 (`25G83`) with Gatekeeper enabled. Use Safari 26.6.2
(`21624.5.1.11.3`) for the download and VS Code 1.148.0 (Universal) with
GitHub Copilot Chat 0.76.0. Sign in to GitHub Copilot and use a local
**Copilot** session with **Copilot Global**.
The release requires [Python 3.14.11 from python.org](docs/owner.md#verify-python-before-setup)
and includes Node 24.14.1. Setup fetches five hash-pinned wheels over HTTPS.
When upgrading from R5 RC1, use fresh app and state directories for R6.

Support is limited to the Mac and software versions listed above. Kingpin
Tasks is unavailable on Windows, Intel Macs and Linux, and requires a local
Copilot session. You can create, read, update and list tasks. Task completion
and deletion are unavailable. Task titles and descriptions follow the
[supported wording examples and rules](docs/owner.md#controlled-task-english).

Keep `NODE_USE_ENV_PROXY` unset in Terminal and VS Code environments that
launch Kingpin. Use the supplied Terminal launcher and the generated Copilot
entry. The launcher clears this variable and `NODE_OPTIONS` before starting
bundled Node. [Node security advisory](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases)

## Authenticate saved copies

Follow the [PUTMAN Logic publisher profile](https://github.com/putmanmodel)
to the [live release index](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/releases/README.md).
Read the [verifier](verify-install.sh) and save it and the
[publisher public key](kingpin-publisher.pub) as raw files in your download
folder. The detached OpenSSH Ed25519 signature authenticates the original
checksum statement under principal `kingpin-tasks-publisher` and namespace
`kingpin-tasks-release`.

The release record below authenticates previously downloaded files.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `kingpin-tasks-r6-rc1-darwin-arm64.tar.gz` | 39,716,583 | `dddbdb293c835ae183e2b7a0fd17b6e28c12433f423876d121455466e60e4b79` |
| `kingpin-tasks-r6-rc1-darwin-arm64.tar.gz.sha256` | 107 | `94980299d6c0effab4a16583b6cbb96b7015747b8387273d8456e2fdd451d512` |
| `kingpin-tasks-r6-rc1-darwin-arm64.tar.gz.sha256.sig` | 318 | `7702e0a48b9c56c1002fa116329ce0a04321c7ec83828630dfe089103bef6ada` |
| `verify-install.sh` | 3,491 | `a01ae6f2417d79f722ca8a343f40894381af58196b143a314151a7ee2425e1c3` |

## Verify and install

The commands below are retained for reference. Wait for R7 before installing.

Verify the [Python prerequisite](docs/owner.md#verify-python-before-setup)
before setup. Save the three original release files individually in Safari.
Turn off **Open “safe” files after downloading** so that the archive remains
compressed. Leave Gatekeeper and browser quarantine enabled. Adjust the
folder path below if you chose a different one.

```sh
(
  set -eu
  cd "$HOME/Downloads/Kingpin Tasks"
  archive=kingpin-tasks-r6-rc1-darwin-arm64.tar.gz
  printf '%s\n' \
    'a01ae6f2417d79f722ca8a343f40894381af58196b143a314151a7ee2425e1c3  verify-install.sh' \
    "dddbdb293c835ae183e2b7a0fd17b6e28c12433f423876d121455466e60e4b79  $archive" \
    "94980299d6c0effab4a16583b6cbb96b7015747b8387273d8456e2fdd451d512  $archive.sha256" \
    "7702e0a48b9c56c1002fa116329ce0a04321c7ec83828630dfe089103bef6ada  $archive.sha256.sig" |
    /usr/bin/shasum -a 256 -c -
  /bin/sh ./verify-install.sh setup "$PWD" "$PWD/kingpin-publisher.pub" \
    'SHA256:y0g5UkHB7g+HXBDz/3ZfsGJ+aebhg7xoJUAVkQUsEs4'
)
```

Successful setup prints `readiness: "verified_on_this_machine"` and the path
to the generated Copilot entry. [Install and connect Copilot](INSTALL.md) ·
[Public-use terms](../../PUBLIC-USE-TERMS.md) ·
[Third-party notices](../../THIRD-PARTY-NOTICES.md)
