# SQLite advisory for Kingpin users

The corrected releases are [Kingpin Tasks R7 RC1](releases/r7-rc1/README.md) and [`kingpin-runtime` 0.1.0-rc.6](https://www.npmjs.com/package/kingpin-runtime/v/0.1.0-rc.6). Use the [R6-to-R7 upgrade procedure](releases/r7-rc1/UPGRADE-R6-TO-R7.md) for existing R6 state. Runtime consumers should review and update their pinned package. The BoxLite integration still requires a separate repin. Linux is paused, Windows is deferred, and BoxLite Cloud remains gated.

The warnings below still apply to **Kingpin Tasks R6 RC1 and the superseded R5 RC1**, and to **`kingpin-runtime` 0.1.0-rc.1 through 0.1.0-rc.5**, including rc.4 used by the BoxLite integration. New installations from those affected releases remain paused.

Local qualification confirmed that reopening the same database inside a process could release an active SQLite write lock early. This can leave concurrent writes without their intended coordination. The testing did not observe database corruption, data loss, or unauthorized changes, and we have not established whether any installations experienced those consequences.

- **Kingpin Tasks on Apple Silicon.** Use one local MCP server for each deployment. Stop that server and wait for it to exit before running an owner command, another Tasks process, verification, migration, or backup. Close database viewers and pause scripts that open the same files. Restart MCP after the other work finishes.
- **Runtime and BoxLite integrations.** Keep one live SQLite store per database per process, including worker threads and libraries. Close it before reopening. Keep direct file reads, copies, and other database tools out of the running workflow. Pause the affected workflow if you cannot verify these conditions, including when a library reconnects in the background.
- **If an outcome is unclear or integrity checks fail.** Stop all access to the deployment. Preserve the databases, any journal or WAL files, and existing logs together. Keep credentials private. Avoid repair, reinitialization, or retrying an uncertain operation under a new key until you have reviewed the durable state.

Check the [Kingpin Tasks release index](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/releases/README.md) for publication and upgrade instructions.
