# Install Kingpin Tasks — Initial Public Release

**Apple Silicon macOS · VS Code Copilot** · Artifact `R5 RC1`

Use this publisher guide for the exact R5 RC1 download and verification values.

## Before you install

- Check the [independently qualified configuration](releases/r5-rc1/README.md#qualified-configuration)
  and match the Mac, macOS, Safari, VS Code and GitHub Copilot
  configuration. Install from a standard macOS user account. You need access
  to GitHub Copilot and must sign in to it in a local VS Code window. Choose
  the on-device **Copilot** session.
- [Verify the exact python.org Python 3.14.6 prerequisite](docs/owner.md#verify-python-before-setup).
  If the required Python is already installed and passes the interpreter
  checks, continue with it. Its normal macOS Installer may require an
  administrator. Install Kingpin from your regular user account. Setup needs
  internet access to fetch five hash-pinned wheels. Node is bundled.

## Verify and install

1. Confirm the [PUTMAN Logic GitHub profile](https://github.com/putmanmodel)
   linked you to this publisher repository. Follow its
   [live release index](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/releases/README.md)
   to the current release record. Read `verify-install.sh` there as text.
   Use **Download raw file** to save `verify-install.sh` and
   `kingpin-publisher.pub` to a fresh folder, such as `~/Downloads/Kingpin Tasks`.
2. Open the official Proton Drive link in that record. In Safari, turn off
   **Open “safe” files after downloading** under **Safari → Settings → General**
   so the archive stays compressed. Use **Download** on each file and save the
   original `.tar.gz`, `.sha256` and `.sha256.sig` files in the same folder. Keep
   the archive compressed and leave Gatekeeper and browser quarantine enabled.
   Downloading requires only the release link.
3. Run the block below in Terminal. Adjust the folder path if you chose a
   different one. It checks the exact files and then runs the pinned verifier.

   ```sh
   (
     set -eu
     cd "$HOME/Downloads/Kingpin Tasks"
     archive=kingpin-tasks-r5-rc1-darwin-arm64.tar.gz
     printf '%s\n' \
       "66f05f8ed7a488f8319bfcf7a483b33a890fc1182374028a16c60c32bb4976c3  verify-install.sh" \
       "b77c392a8f557e44f6d6ba2e8c54559cfefa93eb1740ddd5ea3c47ecf9e2ce31  $archive" \
       "68fd366537078066a006a6be0625dc9c9ac917e757122db3489de127c4d30ae2  $archive.sha256" \
       "5e907d530b49924d967f1f39b83b2317d5c7f65309548bc7a18adc0c1540ec94  $archive.sha256.sig" |
       /usr/bin/shasum -a 256 -c -
     /bin/sh ./verify-install.sh setup "$PWD" "$PWD/kingpin-publisher.pub" \
       'SHA256:y0g5UkHB7g+HXBDz/3ZfsGJ+aebhg7xoJUAVkQUsEs4'
   )
   ```

Stop on a verification error or macOS security refusal. Successful setup
reports `readiness: "verified_on_this_machine"` and prints the path to the
generated `vscode_config` file. The default app and private-state destinations
are `~/Library/KingpinTasks` and `~/Library/Application Support/Kingpin Tasks Private`.
If either is in use, see [fresh paths and recovery](docs/owner.md#setup-and-verification).

## Connect and use Copilot

1. In a local VS Code window, choose the on-device **Copilot** harness. Open
   the generated `vscode-mcp.json` from the path printed by setup. Open the
   **Copilot Global** configuration in a text editor (`~/.copilot/mcp-config.json`,
   or `$COPILOT_HOME/mcp-config.json` if set). Create the file with
   `{"mcpServers": {}}` if it is absent.
2. Copy the generated `servers.kingpin` entry into `mcpServers` as `kingpin`,
   keeping its exact `type`, `command`, `args` and `env`. Preserve existing
   entries. Add `"tools": ["task_create", "task_get", "task_update", "task_list"]`
   inside the `kingpin` object and save the file. Keep the private state
   directory outside your workspace, file sync and agent access.
3. Open **Chat: Open Customizations**, review the Kingpin command under
   **MCP Servers**, and approve its normal startup and intended calls. In the
   chat tool picker, find **Tools → User → Kingpin** and confirm the four tools.
   Ask Copilot to use Kingpin’s `task_list` tool with `limit` set to 20. A fresh
   installation returns `read_outcome: "ok"` and an empty list.
   [VS Code MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

Try `task_create` with a fresh `idempotency_key` and `mutation.title` set to
`Record the meeting notes.` A committed write returns an ID and revision.
Use that ID with `task_get`. For `task_update`, supply that ID, the current
`expected_revision`, a fresh key and a supported change such as
`mutation.description` set to `Add a summary of the discussion.` Check the
returned revision. For an uncertain write outcome, keep the original request
and key and use [owner inspection and reconciliation](docs/owner.md#inspect-and-recover).

Setup grants read and write permissions for 30 days by default. You can
[restrict, revoke or replace grants](docs/owner.md#owner-grants-and-leases).
Programs running under your macOS login share your account's access. Kingpin
stores tasks and operation history on your Mac. Copilot can send your prompts
and Kingpin tool results to the selected AI model provider.
[VS Code data handling](https://code.visualstudio.com/docs/agents/concepts/trust-and-safety#_where-information-goes)

See the [input guide](docs/owner.md#controlled-task-english), [tool schemas](docs/mcp-tools.json)
and [uninstall steps](docs/owner.md#uninstall).
The [public-use terms](PUBLIC-USE-TERMS.md) cover first-party noncommercial use.
