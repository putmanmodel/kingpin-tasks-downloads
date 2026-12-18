# Install Kingpin Tasks on Ubuntu 24.04 LTS

Use the signed Linux release linked from the publisher's release record. This guide uses an ordinary, dedicated local account and a fresh schema-7 deployment. Installed setup runs offline with bundled Node 24.24.0, CPython 3.14.11 and five pinned evaluator wheels. Ubuntu supplies `/usr/bin/python3` and system shared libraries. Use a patched Ubuntu 24.04 LTS system and an executable local ext4 filesystem. Allow about 600 MiB across the download, transfer and installation directories, plus room for state and backups.

| `uname -m` | Ubuntu architecture | Archive |
| --- | --- | --- |
| `aarch64` | `arm64` | `kingpin-tasks-linux-arm64.tar.gz` |
| `x86_64` | `amd64` | `kingpin-tasks-linux-amd64.tar.gz` |

Keep the authenticated transfer, install and private state in separate directories. Each path requires canonical root- or account-owned ancestry with no symbolic links, POSIX ACLs, or group/other writable directories, and no mount point at or inside the deployment directory. The installation path can use ASCII letters, digits, slashes, dots, underscores and hyphens. Private state paths may include spaces. Use an account-private workspace on ext4 if your home directory's ancestry has ACLs or uses a different filesystem. On a managed system, the administrator can provision a private directory under an approved location such as `/var/lib`. Run setup as the deployment account. Use the signed publisher record and this guide for the Linux verification procedure. The instructions embedded inside the original transfer were written for qualification.

## Authenticate and stage

1. Open the Linux release record through the established [PUTMAN Logic publisher profile](https://github.com/putmanmodel). Check its release and key status and confirm the full fingerprint there. Save `kingpin-publisher.pub` and `authenticate.py` from the pinned publisher record into a trusted folder you control. Read the verifier as text. Save your matching archive, `SHA256SUMS` and `SHA256SUMS.sig` as individual files from the download channel. The release record identifies the matching source and notice downloads at the same location. Keep the original compressed archive.
2. The following uses OpenSSH `ssh-keygen`, Ubuntu's `sha256sum` and `/usr/bin/python3`. Set the three paths to the trusted folder, original downloads folder and a new private transfer directory under your eligible workspace. Run from a trusted terminal as the deployment account. The current publisher fingerprint below must agree with the authenticated release record.

   ```sh
   (
     set -eu
     umask 077
     trusted="$HOME/kingpin-trusted"
     downloads="$HOME/Downloads"
     transfer="$HOME/kingpin-transfer"
     test "$(uname -s)" = Linux
     . /etc/os-release
     test "$ID:$VERSION_ID" = ubuntu:24.04
     case "$(uname -m):$(dpkg --print-architecture)" in
       aarch64:arm64) target=arm64 ;;
       x86_64:amd64) target=amd64 ;;
       *) echo "Use Ubuntu 24.04 on a qualified architecture." >&2; exit 1 ;;
     esac
     archive="kingpin-tasks-linux-$target.tar.gz"
     test "$(ssh-keygen -lf "$trusted/kingpin-publisher.pub" | awk '{print $2}')" = \
       'SHA256:y0g5UkHB7g+HXBDz/3ZfsGJ+aebhg7xoJUAVkQUsEs4'
     printf '%s  %s\n' \
       '1b1777612bdaf7b60d50e3d8d63a7400d7b8567c305cb1092f33564a1f496b2e' \
       "$trusted/authenticate.py" | sha256sum --check --strict
     mkdir -m 700 "$transfer"
     cp "$downloads/SHA256SUMS" "$transfer/SHA256SUMS"
     read -r kind key comment < "$trusted/kingpin-publisher.pub"
     test "$kind" = ssh-ed25519
     printf 'kingpin-tasks-publisher namespaces="kingpin-tasks-linux-release" %s %s\n' "$kind" "$key" \
       > "$transfer/allowed_signers"
     ssh-keygen -Y verify -f "$transfer/allowed_signers" -I kingpin-tasks-publisher \
       -n kingpin-tasks-linux-release -s "$downloads/SHA256SUMS.sig" < "$transfer/SHA256SUMS"
     archive_sha=$(awk -v name="$archive" '
       NF == 2 && $2 == name { digest=$1; matches++ }
       END { if (matches != 1) exit 1; print digest }
     ' "$transfer/SHA256SUMS")
     /usr/bin/python3 -I -S -B "$trusted/authenticate.py" \
       "$downloads/$archive" "$archive_sha" "$transfer/payload" --target "$target"
   )
   ```

   Compare the returned archive and manifest hashes to the two values for your architecture in the release record. On any verification error, stop before running the launcher. The verifier copies and hashes the archive before extracting, then checks every shipped file. Treat the release record and the published Linux third-party notices as the reference for this installation.

## Set up and verify

Choose two unused absolute destinations. Use the manifest hash printed by the authenticated verifier and confirmed in the publisher record.

```sh
(
  set -eu
  transfer="$HOME/kingpin-transfer"
  install_dir="$HOME/kingpin-tasks-linux"
  state="$HOME/kingpin-tasks-private"
  manifest='REPLACE_WITH_VERIFIED_MANIFEST_SHA256'
  "$transfer/payload/install" setup --manifest-sha256 "$manifest" \
    --install-dir "$install_dir" --state-dir "$state"
  "$install_dir/install" verify --state-dir "$state"
)
```

Setup creates separate owner and agent credentials, enrolls the measured evaluator and creates separate read and write grants for the new agent. By default the grants expire in 30 days. Readiness reports `verified_on_this_machine` and the path of the generated `vscode-mcp.json`. Setup reserves fresh destinations. If setup stops, preserve the existing directories and state setup journal for inspection. Before offline owner work, close MCP hosts. If a SQLite sidecar appears, preserve the databases and sidecars together. Install into fresh state and retain any older deployment separately. SQLite 3.54.1 can reject historical schema-v2 rows with a timestamp recorded at hour 24. Preserve such databases for separate review. Setup performs no repair or migration of an existing deployment.

## Connect a local MCP client

Use a local stdio client under the deployment account. Copy the generated `servers.kingpin` entry into the appropriate private user-level configuration for that client. Preserve its exact `command`, `args` and `env`. Its command is the installed launcher and its arguments select `mcp` and the private state path. To make a fresh export, use the installed launcher with `export-vscode --state-dir ABSOLUTE_PATH --out NEW_ABSOLUTE_PATH`. The destination must be absent and under eligible filesystem ancestry. The generated settings contain paths. The launcher reads the agent credential from disk.

Approve the local launch after inspecting it. Confirm `task_create`, `task_get`, `task_update` and `task_list`. A `task_list` with `limit` set to 20 returns `read_outcome: "ok"` and an empty list for fresh state. The Linux qualification covers stdio. Keep config and data out of shared workspaces, source control and sync. Any process running as the deployment UID can access that account's files. [AI-assisted setup](AI-SETUP.md)
