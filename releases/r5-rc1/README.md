# Kingpin Tasks — Initial Public Release

**Apple Silicon macOS · VS Code Copilot**

Published by Stephen A Putman Jr / PUTMAN Logic. Technical artifact identifier
`R5 RC1`.

Kingpin Tasks installs per user from Terminal. It connects to an on-device
Copilot session over local stdio and exposes `task_create`, `task_get`,
`task_update` and `task_list`. Tasks and audit history are stored on the Mac.
Writes use [controlled task English](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/2c7c41fdec314fbe9d64a33c76b09a323d80f9ea/docs/owner.md#controlled-task-english).

## Qualified configuration

Independent acceptance passed on December 13, 2026.

| Component | Exact qualified configuration |
| --- | --- |
| Mac | Apple Silicon Mac mini `Macmini9,1`, Apple M1, arm64 |
| macOS | 26.6.2, build `25G83`, with Gatekeeper enabled |
| Browser | Safari 26.6.2 (`21624.5.1.11.3`) |
| Client | Visual Studio Code 1.148.0 (Universal), fresh local profile, built-in GitHub Copilot Chat 0.76.0, signed-in on-device Copilot harness with **Copilot Global** |
| Runtime | Bundled Node 24.14.1 and exact [python.org Python 3.14.6](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/2c7c41fdec314fbe9d64a33c76b09a323d80f9ea/docs/owner.md#verify-python-before-setup). Setup fetches five hash-pinned wheels over HTTPS. |

Release qualification covers this configuration. Other Apple Silicon
models, macOS versions, browsers, editor or extension versions, and MCP
clients are unqualified. Intel Macs, Windows, Linux, remote and cloud MCP
sessions, task completion, deletion and arbitrary English input are outside
the supported scope.

## Historical release verification

Start from the recognized [PUTMAN Logic GitHub profile](https://github.com/putmanmodel)
and check the [live release index](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/releases/README.md).
Use the [publisher public key](kingpin-publisher.pub) and
[verifier](verify-install.sh) from this record. Read the verifier as text and
save both files by choosing **Download raw file** in GitHub.

R5 RC1 is superseded. The shared download folder serves the current release.
Use the [live release index](../README.md) for current downloads and use
the hashes below to authenticate a saved R5 RC1 copy.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `kingpin-tasks-r5-rc1-darwin-arm64.tar.gz` | 39,716,462 | `b77c392a8f557e44f6d6ba2e8c54559cfefa93eb1740ddd5ea3c47ecf9e2ce31` |
| `kingpin-tasks-r5-rc1-darwin-arm64.tar.gz.sha256` | 107 | `68fd366537078066a006a6be0625dc9c9ac917e757122db3489de127c4d30ae2` |
| `kingpin-tasks-r5-rc1-darwin-arm64.tar.gz.sha256.sig` | 318 | `5e907d530b49924d967f1f39b83b2317d5c7f65309548bc7a18adc0c1540ec94` |
| `verify-install.sh` | 3,491 | `66f05f8ed7a488f8319bfcf7a483b33a890fc1182374028a16c60c32bb4976c3` |

The Ed25519 fingerprint is `SHA256:y0g5UkHB7g+HXBDz/3ZfsGJ+aebhg7xoJUAVkQUsEs4`.
The detached OpenSSH signature authenticates the original checksum statement
under principal `kingpin-tasks-publisher` and namespace `kingpin-tasks-release`.
The verifier checks that signature and the expected archive SHA-256 before
extraction. It also checks Gatekeeper status, quarantine and the upstream Node
Developer ID signature. Kingpin’s release authentication uses the publisher’s
Ed25519 signature. The installation procedure verifies Apple notarization on
the separate upstream Python installer.

[Install and connect Copilot](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/2c7c41fdec314fbe9d64a33c76b09a323d80f9ea/INSTALL.md) ·
[Public-use terms](../../PUBLIC-USE-TERMS.md) ·
[Third-party notices](../../THIRD-PARTY-NOTICES.md)
