# Kingpin Tasks third-party notices for Linux

This Linux supplement corrects platform and delivery details in the notices inside the qualified archives. Paths below refer to the verified Linux payload. The first-party terms in `PUBLIC-USE-TERMS.md` apply to the designated Kingpin Tasks release. Each separately licensed component retains its own terms.

| Component | Identity and included license location |
| --- | --- |
| Kingpin runtime | `kingpin-runtime@0.1.0-rc.6`, CC BY-NC 4.0. See `app/node_modules/kingpin-runtime/LICENSE` and `app/node_modules/kingpin-runtime/NOTICE.md`. |
| Python CDE evaluator | CC BY-NC 4.0. Stephen A. Putman (putmanmodel), revision `c3095154c757b8fd699448b691a9b3341acd3412` of [agent-tool-governance-gateway](https://github.com/putmanmodel/agent-tool-governance-gateway). See `evaluator/LICENSE` and `evaluator/ATTRIBUTION.md`. |
| Node.js | Node.js 24.24.0 for Linux glibc, bundled for ARM64 or x86-64. See `node/LICENSE` for Node and its bundled component licenses and notices, including SQLite. |
| GNU C Library and GCC runtime | Both static launchers use Ubuntu glibc `2.39-0ubuntu8.13`. The separate `kingpin-tasks-linux-launcher-source.tar.gz` includes the LGPL terms, exact corresponding source, launcher source, linkable objects for both targets, GCC runtime exception and relinking instructions. |
| CPython | CPython 3.14.11 built natively for Ubuntu 24.04. See `python/LICENSE` and `python/lib/python3.14/LICENSE.txt`. The bundled CPython is separate from the Ubuntu-provided `/usr/bin/python3` used by the transfer verifier and launcher guard. |
| MCP SDK and other npm packages | Package identity, integrity pins and license identifiers are in `app/package-lock.json`. License files ship in the corresponding directories under `app/node_modules`. Read the MCP SDK's license file for its MIT to Apache-2.0 transition terms. |
| Pydantic 2.13.5 | MIT. `site-packages/pydantic-2.13.5.dist-info/licenses/LICENSE` |
| Pydantic Core 2.46.5 | MIT. `site-packages/pydantic_core-2.46.5.dist-info/licenses/LICENSE` |
| Annotated Types 0.8.0 | MIT. `site-packages/annotated_types-0.8.0.dist-info/licenses/LICENSE` |
| Typing Extensions 4.16.0 | PSF-2.0. `site-packages/typing_extensions-4.16.0.dist-info/licenses/LICENSE` |
| Typing Inspection 0.4.4 | MIT. `site-packages/typing_inspection-0.4.4.dist-info/licenses/LICENSE` |

All five installed wheel trees are bundled for offline setup, including their `RECORD`, `WHEEL` and licenses. The selected Pydantic Core wheel uses the matching native CPython 3.14 ABI. Node and CPython use Ubuntu system libraries through dynamic linking. Maintain them through Ubuntu's supported updates.

The publisher provides the following files at the same location as the application archives. Verify their hashes using the signed release statement.

- `kingpin-tasks-linux-launcher-source.tar.gz` accompanies the Linux launcher. You may modify the linked launcher for your own use, relink it with your modified GNU C Library, and reverse engineer it to debug those modifications. These permissions apply independently of the first-party public-use terms.
- `kingpin-tasks-linux-third-party-materials.tar.gz` includes the SDK's inlined JavaScript notices, declared Rust crate notices and license inventory, and source and license materials for the bundled CPython interpreter and its Readline extension. The optional interpreter extension resolves GNU Readline from Ubuntu at runtime. GNU Readline and the covered combination retain their applicable GNU GPL terms. The Kingpin evaluator runs as a separate process and communicates with Tasks over pipes.

Use these Linux notices for the Linux pair. The first-party terms apply to the designated Kingpin Tasks materials. Separately licensed components retain the permissions and obligations of their own terms.
