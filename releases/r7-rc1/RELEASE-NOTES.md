# Kingpin Tasks R7 RC1 and kingpin-runtime 0.1.0-rc.6

This maintenance release corrects a SQLite connection lifecycle defect affecting Kingpin Tasks R5 RC1 and R6 RC1 and `kingpin-runtime` 0.1.0-rc.1 through 0.1.0-rc.5. Local replay confirmed early write-lock release in the affected versions. The replay observed no corruption, data loss, or unauthorized changes.

The corrected Tasks application and SDK leave existing-file access to SQLite, which keeps the original lock until the owning transaction finishes. The release preserves exclusive private creation, database schema and history, role boundaries, and credential separation. The runtime has the same SDK exports and store lifecycle contract. BoxLite integrations using rc.4 should repin separately.

Kingpin Tasks remains qualified for the published Apple Silicon macOS, Node 24.14.1, Python 3.14.11, and on-device VS Code Copilot configuration. Before installing, verify the new signed archive and its publisher identity through the release index. Existing R6 users should use the release’s approved upgrade procedure to carry forward state. R5 users should keep the original data and seek an assisted migration because the R5 enrollment is bound to a different evaluator interpreter.

Keep the [temporary SQLite guidance](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/SQLITE-ADVISORY.md) for any affected copies still in use. The [release index](https://github.com/putmanmodel/kingpin-tasks-downloads/blob/main/releases/README.md) identifies the current supported download.
