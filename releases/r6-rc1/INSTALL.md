# Install Kingpin Tasks — Initial Public Release

> **SQLite maintenance.** New installations of the affected releases are paused. Existing users should follow the [temporary SQLite guidance](../../SQLITE-ADVISORY.md).

**Apple Silicon macOS · VS Code Copilot** · Download version `R6 RC1`

The R6 setup instructions below are retained for reference. Wait for R7 before installing.

## Before you install

- Check the [system requirements](README.md#system-requirements) for the
  supported Mac and versions of macOS, Safari, VS Code and Copilot.
  Use a standard macOS account. Sign in to GitHub Copilot in a local VS Code
  window and choose an on-device **Copilot** session.
- [Verify the exact python.org Python 3.14.11 prerequisite](docs/owner.md#verify-python-before-setup).
  The macOS Python installer may require administrator approval. Kingpin
  setup runs from your regular account and fetches five hash-pinned wheels
  over HTTPS. It includes Node 24.14.1.
- Keep `NODE_USE_ENV_PROXY` unset in the environments launching Kingpin from
  Terminal and VS Code. Use the supplied launcher for setup and the generated
  Copilot entry for MCP. The launcher clears this variable and `NODE_OPTIONS`
  before starting bundled Node. [Node security advisory](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases)

## Authenticate the download and install

1. From the [PUTMAN Logic publisher profile](https://github.com/putmanmodel),
   open the publisher repository and follow its live release index to the
   R6 RC1 record. Read `verify-install.sh` there as text. Save the raw
   verifier and `kingpin-publisher.pub` into a fresh folder, such as
   `~/Downloads/Kingpin Tasks`.
2. Follow the Proton Drive link in the release record. In Safari, turn off
   **Open “safe” files after downloading** under **Safari → Settings → General**.
   Save the original `.tar.gz`, `.sha256` and `.sha256.sig` individually in
   the same folder. Keep the archive compressed and leave Gatekeeper and
   browser quarantine enabled.
3. Run the [Verify and install command](README.md#verify-and-install).
   It checks the release-specific hashes and the publisher fingerprint before
   running setup. Stop on a verification error or macOS security refusal.

Successful setup reports `readiness: "verified_on_this_machine"` and prints
the generated `vscode_config` path. The default paths are
`~/Library/KingpinTasks` and `~/Library/Application Support/Kingpin Tasks Private`.
For an account with an earlier Kingpin installation, use
[fresh app and state paths](docs/owner.md#setup-and-verification).

## Connect and use Copilot

1. In the local VS Code window, open the generated `vscode-mcp.json` and your
   **Copilot Global** MCP configuration in a text editor. The configuration
   is `~/.copilot/mcp-config.json` or `$COPILOT_HOME/mcp-config.json` if set.
   If the file is absent, start with `{"mcpServers": {}}`.
2. Copy `servers.kingpin` into the `mcpServers` object as `kingpin` and keep
   its exact `type`, `command`, `args` and `env`. Add
   `"tools": ["task_create", "task_get", "task_update", "task_list"]` inside
   that entry and preserve other server entries. If `kingpin` already points
   to R5, keep a copy of that entry before replacing it with the R6 entry.
   Keep private state outside workspaces, file sync and agent filesystem access.
3. Open **Chat: Open Customizations → MCP Servers** in Copilot, review the
   command and approve its normal startup and intended calls. Confirm the four
   Kingpin tools in the chat tool picker. Ask Copilot to call `task_list` with
   `limit` set to 20. A new installation returns `read_outcome: "ok"` and
   an empty task list. [VS Code MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

In Copilot Chat, ask Copilot to call `task_create` with a fresh
`idempotency_key` and `mutation.title` set to `Record the meeting notes.`
A successful write returns an ID and revision. Ask Copilot to read the task
with `task_get`. For a separate update, ask it to call `task_update` with
that ID, the current `expected_revision`, a fresh key and a supported change
such as setting `mutation.description` to `Add a summary of the discussion.`
If a reply is missing or an outcome is pending or unknown, keep the original
request and key and [check what happened before retrying](docs/owner.md#inspect-and-recover).

Setup grants read and write permissions for 30 days by default. You can
[restrict, revoke or replace grants](docs/owner.md#owner-grants-and-leases).
Programs running under your macOS login share your account's access. Kingpin
stores tasks and operation history on your Mac. Copilot can send your prompts
and Kingpin results to its selected model provider.
[VS Code data handling](https://code.visualstudio.com/docs/agents/concepts/trust-and-safety#_where-information-goes)

See the [wording rules for task owners](docs/owner.md#for-task-owners),
[AI assistant integration guidance](docs/owner.md#for-ai-assistant-integrations),
[tool schemas](../../docs/mcp-tools.json), [recovery and inspection](docs/owner.md#inspect-and-recover),
and [uninstall steps](docs/owner.md#uninstall). [Public-use terms](../../PUBLIC-USE-TERMS.md)
· [Third-party notices](../../THIRD-PARTY-NOTICES.md)
