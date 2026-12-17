# Upgrade an existing Kingpin Tasks R6 RC1 deployment

Use this procedure for the signed R6 release and its original version 7 enrollment on the [qualified Mac and software configuration](README.md#system-requirements). New users should follow [fresh setup](INSTALL.md). Keep R5 state with its original install until an assisted R5 migration is available.

1. Quit the Kingpin MCP server and confirm that its process has exited. During the upgrade, keep Copilot, Terminal commands, scripts and database viewers away from the deployment. Retain the original request keys and inspect any previously uncertain operation before resuming work.
2. Record the current canonical application and private state paths from the owner’s installation record. Preserve a private, quiesced backup of the complete state folder, including databases, journals, operation records, configuration, and credentials. Keep the original database files in place. A copied database has a different file identity and cannot serve as a drop-in replacement for the live R6 database.
3. Use the published Python 3.14.11 prerequisite. Authenticate the exact R7 download with the [published verifier and checksum command](README.md#verify-and-install). In that command, append the following flags to the `verify-install.sh setup` invocation, after the fingerprint. Choose two unused staging paths on the same Mac and confirm the staged installation and manifest before proceeding. Keep setup away from the existing R6 application and state paths.

   ```sh
   --install-dir "$HOME/Library/KingpinTasks-R7-Staging" \
     --state-dir "$HOME/Library/Application Support/Kingpin Tasks R7 Staging"
   ```
4. With all hosts stopped, an owner or qualified operator should swap the verified R7 application into the original application path. Keep the original application directory and original `deployment.json` in private backup. Carry forward the original `app/evidence/evaluator-lock.json` at that path only after comparing the release evaluator templates to confirm they are identical. Verify installed bytes against the accepted R7 manifest. In the existing private `deployment.json`, verify the original paths and approved R6 manifest digest, then atomically replace only `manifest_sha256` with the approved R7 manifest digest. Preserve the receipt’s private permissions. Leave both databases, both credentials, and the private configuration at their original paths.
5. Before restarting Copilot, run `install verify --state-dir` with the original private path and original grant IDs if custom. Confirm four tools, original tasks, grants and operation history. If the intended grants have expired or were revoked, retain that disposition and have the owner verify the deployment and decide separately whether to grant new access. Split-out R7 staging credentials are unrelated to the existing installation and should stay private.
6. Resume the existing client configuration after verification. If verification fails before new writes, keep the service stopped, retain the candidate and diagnostics, and restore the original app and matching original receipt at the same paths. Continue to observe the temporary SQLite restrictions for R6 if you return to it. Preserve the live state and its file identities when investigating uncertain post-upgrade activity.

| Application `manifest.json` | SHA-256 |
| --- | --- |
| R6 RC1 | `ec494d3fea2d8e4814ec5032b30b2978993536bf6ad0d9db53f4b29253860d1b` |
| R7 RC1 | `db453eee348689d909157fcd105c27b75e0d5a4b7a299abf76644b76ba88a057` |
