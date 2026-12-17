# Install Kingpin Tasks — SQLite Maintenance Release

**Apple Silicon macOS · VS Code Copilot** · Artifact `R7 RC1`

If you already run R6 RC1, follow the [R6-to-R7 upgrade procedure](UPGRADE-R6-TO-R7.md).

## Before you install

- Match the independently qualified Mac, macOS, Safari, VS Code and Copilot
  configuration in the [publisher release record](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/releases/r7-rc1/README.md).
  Use a standard macOS account and an on-device **Copilot** session in a
  local VS Code window.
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
   R7 RC1 record. Read `verify-install.sh` there as text. Save the raw
   verifier and `kingpin-publisher.pub` into a fresh downloads folder.
2. Follow the Proton Drive link in the release record. In Safari, turn off
   **Open “safe” files after downloading** under **Safari → Settings → General**.
   Save the original `.tar.gz`, `.sha256` and `.sha256.sig` individually in
   the same folder. Keep the archive compressed and leave Gatekeeper and
   browser quarantine enabled.
3. Run the exact **Verify and install** command linked from the R7 RC1 record.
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
   that entry and preserve other server entries. Keep private state outside
   workspaces, file sync and agent filesystem access.
3. Open **Chat: Open Customizations → MCP Servers** in Copilot, review the
   command and approve its normal startup and intended calls. Confirm the four
   Kingpin tools in the chat tool picker. Ask Copilot to call `task_list` with
   `limit` set to 20. A fresh deployment returns `read_outcome: "ok"` and
   an empty task list. [VS Code MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

Try `task_create` with a fresh `idempotency_key` and `mutation.title` set to
`Record the meeting notes.` A committed write returns an ID and revision.
Use `task_get` to read it, or `task_update` with that ID, the current
`expected_revision`, a fresh key and a supported change such as setting
`mutation.description` to `Add a summary of the discussion.`

Setup grants read and write permissions for 30 days by default. You can
[restrict, revoke or replace grants](docs/owner.md#owner-grants-and-leases).
Programs running under your macOS login share your account's access. Copilot
can send your prompts and Kingpin results to its selected model provider.

See the [controlled task English reference](docs/owner.md#controlled-task-english),
[tool schemas](docs/mcp-tools.json), [recovery and inspection](docs/owner.md#inspect-and-recover),
and [uninstall steps](docs/owner.md#uninstall). [Public-use terms](../../PUBLIC-USE-TERMS.md)
· [Third-party notices](../../THIRD-PARTY-NOTICES.md)
