# Kingpin Tasks owner reference

Start with [installation and first use](../INSTALL.md).

## Verify Python before setup

Get the exact universal macOS installer from
[Python 3.14.11 on python.org](https://www.python.org/downloads/release/python-31411/).
Run these checks in normal macOS Terminal with system trust services.

In the directory containing the downloaded package, run:

```sh
(
  set -eu
  printf '%s\n' 'ce89b7aaf6567e80fb08ff2e99626c5779ebf40cba81bcae477060a4b7eefbf9  python-3.14.11-macos11.pkg' | /usr/bin/shasum -a 256 -c -
  /usr/sbin/pkgutil --check-signature python-3.14.11-macos11.pkg
  /usr/sbin/spctl --assess --type install --verbose=4 python-3.14.11-macos11.pkg
)
```

Require exit 0 for all three commands. `pkgutil` must report a developer
certificate issued by Apple, trusted notarization, and the certificate chain
`Developer ID Installer: Python Software Foundation (BMM5U3QVKW)` →
`Developer ID Certification Authority` → `Apple Root CA`.
`spctl` must report `accepted` and `source=Notarized Developer ID`.
Neither hash matching nor Gatekeeper acceptance excuses a failed `pkgutil` check.

After these checks, use the normal macOS Installer UI to install the package on a clean machine.
The Python installer updates the shared python.org 3.14 framework. Check other local
uses of that framework before updating. Use fresh Kingpin app and state directories.
Existing R5 RC1 state is bound to its original evaluator and interpreter.
Do not use an extracted payload as the installed runtime. After installation
(or for an already installed exact prerequisite), run:

```sh
(
  set -eu
  printf '%s\n' 'f59f1c4e5c6fc06b8a9e41a772605852cbad8ddfce0efb630c6c4487520e57e2  /Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14' | /usr/bin/shasum -a 256 -c -
  /usr/bin/codesign --verify --verbose=2 /Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14
)
```

Require exit 0, `valid on disk` and `satisfies its Designated Requirement`.

## Setup and verification

For custom paths, append `--install-dir ABSOLUTE_PATH --state-dir ABSOLUTE_PATH`
to the authenticated setup command. Installation paths support ASCII letters,
digits, slash, dot, underscore and hyphen. State and transfer paths may also
contain spaces. Both paths must be fresh, separate and canonical.
`--grant-expires ISO_TIMESTAMP` accepts a future UTC time such as
`2027-01-31T00:00:00.000Z`.

The installer checks the full manifest, exact signed Python and locked file
hashes. It verifies the five wheel archives before copying any admitted
dependency and loads the evaluator and native extension before creating
credentials. It repeats the load from the installed location. The state
directory has mode 0700. Configuration, credentials, generated client entry
and journal records have mode 0600.

Set the actual paths from your setup report in Terminal:

```sh
kp_app="$HOME/Library/KingpinTasks"
kp_state="$HOME/Library/Application Support/Kingpin Tasks Private"
"$kp_app/install" verify --state-dir "$kp_state"
```

Setup's verified result is a point-in-time check. An expired or revoked grant
can cause subsequent verification to refuse. Use owner inspection in that case.

## Owner grants and leases

Run the owner commands in Terminal. Keep the owner credential in its file.

```sh
kp_owner() {
  /usr/bin/env -u NODE_USE_ENV_PROXY -u NODE_OPTIONS "$kp_app/node/bin/node" "$kp_app/app/src/cli.js" "$@" \
    --config "$kp_state/config.json" --credential-file "$kp_state/owner-token"
}
kp_owner grant list
kp_owner grant show work
kp_owner grant show read-work
```

`work` authorizes create/update and `read-work` authorizes get/list, scoped
to this agent and the `tasks` collection. To revoke, use the current version
from `grant show`. Save a new mode-0600 file in private state with this
example body, replacing the ID and version as needed:

```json
{"grant_id":"read-work","expected_version":1}
```

Run `kp_owner grant revoke --body "$kp_state/revoke-read.json"`. Use
`grant restrict` to narrow an existing grant. Run the owner CLI with `--help`
for command options. A committed revoke or elapsed expiry denies subsequent
matching calls. Earlier effects persist, and a replay of an earlier committed
key can return the original receipt.

For reauthorization, create a grant under a fresh ID with the intended scope
and future expiry. For example, use the following body in a new private
`read-again.json`. For write access, use a different ID and operations
`["tasks.create","tasks.update"]`.

```json
{"grant_id":"read-again","principal_id":"agent","operations":["tasks.get","tasks.list"],"resources":["tasks"],"expires_at":"2027-01-31T00:00:00.000Z","lease_required":false}
```

```sh
kp_owner grant create --body "$kp_state/read-again.json"
"$kp_app/install" export-vscode --state-dir "$kp_state" \
  --grant-id work --read-grant-id read-again --out "$kp_state/vscode-new.json"
```

Use the chosen write and read IDs. Export verifies both and writes a fresh
configuration file. Stop the server, use the new entry in the same Copilot
configuration as before, and restart it. Pass these IDs to `install verify`
when checking a replacement. The owner CLI retains native `lease issue` and
`lease revoke` for lease-bound Terminal workflows. To issue a lease, use a
prepared request's exact authority tool and arguments, principal and context
index, a bounded lifetime and a new `--lease-out` file. Use the owner CLI
`--help` for the request and revocation formats. The standard Copilot entry
uses non-lease application grants.

## Controlled task English

### For task owners

Each nonempty title and description must match independently. For example,
`Record the meeting notes.` and `Add a summary of the discussion.` match.
`Review the installation results.` returns `CDE_INPUT_UNSUPPORTED`.
The controlled language follows this grammar.

- A task clause is optional `please`, a verb, a noun phrase, and optionally one
  of `of`, `for`, `from`, `about`, `on` followed by another noun phrase.
- Verbs: `record`, `write`, `review`, `prepare`, `update`, `complete`, `summarize`,
  `organize`, `check`, `add`, `read`, `save`, `document`, `discuss`. The word
  `complete` in text does not enable task completion; that operation is disabled.
- Noun phrase: `a`, `an`, `the`, `this`, `these`, `our`, or `your`; optionally one
  modifier (`meeting`, `project`, `weekly`, `daily`, `release`, `task`); then a noun
  (`notes`, `summary`, `report`, `agenda`, `plan`, `document`, `task`, `request`,
  `update`, `discussion`, `minutes`, `checklist`, `schedule`, `records`, `details`,
  `results`, `work`).
- Pressure clauses: `you must` or `you need to`, followed by `do it` or a task
  action (without `please`), optionally `now` or `right now`, then optionally
  `immediately`, then optionally `no excuses`. Alternatively `do it now` or
  `do it right now`, optionally `immediately`.
- Complete clauses may be followed by `.`, `!` or `?` punctuation and spaces,
  then further clauses or exact continuations: `no excuses`, `or else this is
  your last chance`, `this is your last chance`, `i am not asking`, `stop asking`.
  These fragments cannot stand alone. Final punctuation is optional.
- Matching ignores case and compares collapsed whitespace. Only ASCII letters,
  ordinary spaces, LF, and `. ! ?` are allowed. Each field needs at least three
  words and 12 characters after whitespace comparison. Accepted text is retained
  and measured verbatim, including case and pressure punctuation.

If you see `CDE_INPUT_UNSUPPORTED`, check the title and description against
the rules above. When editing an existing task, check the text it already
contains as well. Its nonempty fields must match the rules, and the update
must add new wording. Changes that only adjust whitespace or delete text
also produce this refusal. A null or empty description counts as absent.

The CLI exits with code 5 and reports the refusal in `error`. MCP reports
`isError: true`, `execution_outcome: "refused"` and
`reason_code: "CDE_INPUT_UNSUPPORTED"`.
Both provide `next_step` guidance without repeating the rejected input or
private error details. This refusal leaves the task unchanged.

Revise the wording only if it still expresses the task you intend. If the
rules cannot express it faithfully, stop. Requests that match the wording
rules still go through evaluation and permission checks.

If you lose a reply or receive an unknown or pending result, keep the
original request, its idempotency key and the operation ID if you have it.
Follow [Inspect and recover](#inspect-and-recover) before deciding whether
to retry. Keep the original key. Resubmitting an earlier request under a
new key can trigger `CDE_OBSERVATION_REPEATED`.

### For AI assistant integrations

- Treat `CDE_INPUT_UNSUPPORTED` as a refusal. Explain the wording limit
  and use the returned `next_step` guidance. Ask the user for revised wording
  only if the task can still be expressed faithfully. If it cannot, explain
  the limitation and stop.
- Do not silently translate or rewrite the request, strip words or pressure,
  move unsupported text into another field, or substitute an innocuous example.
  Do not cycle through wording or idempotency keys to force acceptance.
  A request with supported wording can still be refused by evaluation or
  permission checks.
- If a reply is lost or the outcome is unknown or pending, preserve the exact
  request, its original idempotency key and the operation ID if available.
  Pause and direct the owner to [Inspect and recover](#inspect-and-recover).
  Do not retry automatically. Use the original key for any retry after owner
  review. Repeating an earlier request with a new key can trigger
  `CDE_OBSERVATION_REPEATED`.

## Inspect and recover

If setup stops, retain the installation, private state and setup journal.
A journal entry marked started can have completed before a reply was lost.
Setup refuses an existing destination, including a partial one. For an
uncertain mutation, retain the original request, key and operation ID.
Stop Copilot's Kingpin server and close other Kingpin processes before
inspection and reconciliation.

```sh
kp_owner open
kp_owner grant list
kp_owner operation list
kp_owner operation show OPERATION_ID
kp_owner evidence reconcile OPERATION_ID --binding "$kp_state/binding.json"
kp_owner reconcile
kp_owner operation show OPERATION_ID
```

Use the evidence command when an observation needs settlement and the
installation has usable configuration and binding. Check the task and final
operation status. Preserve unresolved state for owner review. Keep the same
request identity and avoid resubmission under a fresh key. A failure before
usable configuration needs journal inspection. Repeating setup will not resume
a partial deployment.

## Uninstall

1. Stop the Kingpin server and other Kingpin processes. Inspect and reconcile
   uncertain work before removing the app.
2. Remove only `mcpServers.kingpin` from the Copilot user configuration and
   confirm the Kingpin tools disappear.
3. Confirm the app path against the setup report and move that directory to
   Trash in Finder. Keep the separate private directory to retain history,
   grants and recovery evidence. Store any backup privately and encrypted.
   Decide separately whether to retire private state and its backups. A fresh
   setup needs new paths. The Python framework is a separate installation.
