# Kingpin Tasks

> **SQLite maintenance.** [R7 RC1](releases/r7-rc1/README.md) is the corrected Apple Silicon macOS release. R5 and R6 users should follow the [SQLite advisory](SQLITE-ADVISORY.md).

Kingpin Tasks lets a local MCP client create, read, update and list tasks
stored on your computer. You control which operations the client can perform
and when its permissions expire. Tasks and operation history persist between
sessions.

## Supported platforms

| Platform | Qualified configuration | Client compatibility |
| --- | --- | --- |
| **macOS · R7 RC1** | Apple M1 Mac mini, macOS 26.6.2, Safari 26.6.2, and signed Python 3.14.11. See the [full Mac requirements](releases/r7-rc1/README.md#system-requirements). | Local GitHub Copilot in VS Code 1.148.0, with Copilot Chat 0.76.0 and Copilot Global configuration. |
| **Linux · LNX-05b** | Security-maintained Ubuntu 24.04 LTS on ARM64 (`aarch64`) or AMD64 (`x86_64`), with executable local ext4, an ordinary deployment account, and fresh state. | Local MCP stdio under the deployment account. Use the generated `servers.kingpin` entry with a client that supports local stdio. The installer exports a VS Code format example. Linux qualification covers the stdio interface. |

## Downloads and setup

- **macOS:** [Download and authenticate R7 RC1](releases/r7-rc1/README.md#download) · [Install](INSTALL.md) · [Connect and use Copilot](releases/r7-rc1/INSTALL.md#connect-and-use-copilot) · [Upgrade from R6](releases/r7-rc1/UPGRADE-R6-TO-R7.md).
- **Linux:** [Download and authenticate LNX-05b](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/d519c271cb8012a6aa2cc099e9187bc71dafa6d5/releases/lnx-05b/README.md) · [Install](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/d519c271cb8012a6aa2cc099e9187bc71dafa6d5/releases/lnx-05b/INSTALL.md) · [AI-assisted setup](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/d519c271cb8012a6aa2cc099e9187bc71dafa6d5/releases/lnx-05b/AI-SETUP.md).
- The [release index](releases/README.md) lists both current platforms and retains the historical records.

The [public-use terms](PUBLIC-USE-TERMS.md) permit noncommercial use of the
first-party release without individual authorization.

Stephen A Putman Jr publishes Kingpin Tasks as PUTMAN Logic. Verify the
publisher through the [PUTMAN Logic GitHub profile](https://github.com/putmanmodel).

## Publisher key

The publisher key is Ed25519. Its OpenSSH fingerprint is
`SHA256:y0g5UkHB7g+HXBDz/3ZfsGJ+aebhg7xoJUAVkQUsEs4`. Retrieve the key and
verifier through the release record on GitHub. Proton Drive carries the signed
download files.

## Support Development

Kingpin Tasks is independently developed and available free for noncommercial use.

If you find Kingpin useful or would like to support its continued development, voluntary contributions are welcome through [Ko-fi](https://ko-fi.com/putmanlogic).

Contributions are entirely optional and are not required to download or use Kingpin Tasks.
