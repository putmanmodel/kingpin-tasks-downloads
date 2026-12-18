# Kingpin Tasks for Ubuntu 24.04 LTS

Kingpin Tasks for Ubuntu runs locally and installs offline. Choose ARM64 for `aarch64` or AMD64 for `x86_64`. Use a security-maintained Ubuntu 24.04 LTS system and a fresh deployment on executable local ext4, under an ordinary local account. The qualified client interface is local MCP stdio.

Download the matching archive and shared `SHA256SUMS` and `SHA256SUMS.sig` from the [public LNX-05b Proton Drive folder](https://drive.proton.me/urls/Z9NP7DB5DR#kLj00FlWmkQL). Save each file individually and keep the original archive compressed. The matching source and third-party materials are available from that same location. Follow the [Linux installation instructions](INSTALL.md) to verify the publisher key and detached signature before setup. Use the [publisher public key](kingpin-publisher.pub) and [offline transfer verifier](authenticate.py) from the pinned publisher record.

- Check the [live release index](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/releases/README.md) for release and publisher-key status.
- Publisher fingerprint `SHA256:y0g5UkHB7g+HXBDz/3ZfsGJ+aebhg7xoJUAVkQUsEs4`
- OpenSSH signature namespace `kingpin-tasks-linux-release`
- Transfer verifier SHA-256 `1b1777612bdaf7b60d50e3d8d63a7400d7b8567c305cb1092f33564a1f496b2e`

| Download | Bytes | SHA-256 |
| --- | ---: | --- |
| `kingpin-tasks-linux-amd64.tar.gz` | 76,574,082 | `07f237f828d508e695d5e4663a93d66790c06c3aaa04b17447063793367d3b39` |
| `kingpin-tasks-linux-arm64.tar.gz` | 75,264,153 | `153fd81c1dee25de3ac50c327b3ff16620bbab05f79185eb11001b27ad6fc0a5` |
| `kingpin-tasks-linux-launcher-source.tar.gz` | 19,087,998 | `cbfaffef1c77db532b4d76df890375651100b455ed86957682a008e20e29ef65` |
| `kingpin-tasks-linux-third-party-materials.tar.gz` | 27,412,540 | `a48094f619a056db7198321b0c0d430e380f207588305f8fa57852890a25a11f` |
| `SHA256SUMS` | 422 | `43ac0e4494e03bc3b2249f161da8a3bfe75450a31d34ccec51213fde709486d0` |
| `SHA256SUMS.sig` | 326 | `e005852eeb8cf6740efdcbb9a113bede3f1ad31938abf0cf2975c9191c29ad4d` |

| Target | Authenticated transfer manifest SHA-256 |
| --- | --- |
| AMD64 | `58ba700d92875d695f5ff0077afb02c1524db1defff21c3a970211310d8e2140` |
| ARM64 | `cc09f8ed87ba488048ba96601a646263d645870f9c893cf736bbbf06d0694bfe` |

The archives include Node 24.24.0 with SQLite 3.54.1, CPython 3.14.11, five pinned evaluator wheels, and Kingpin runtime 0.1.0-rc.6. Both Linux launchers link Ubuntu glibc 2.39-0ubuntu8.13 statically. App files match the signed R7 RC1 baseline. The archive enrolls the measured evaluator and issues separate read and write grants with a default 30-day expiry.

Use fresh Linux state. Keep any older deployment separate. See the [public-use terms](PUBLIC-USE-TERMS.md), [Linux third-party notices](THIRD-PARTY-NOTICES.md), and [AI-assisted setup instructions](AI-SETUP.md).
