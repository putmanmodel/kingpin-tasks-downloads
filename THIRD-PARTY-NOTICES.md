# Kingpin Tasks third-party notices

Each separately licensed component retains its own terms. The
[first-party terms](PUBLIC-USE-TERMS.md) govern Kingpin Tasks first-party
material. Component paths below are relative to the distribution root.

| Component | Identity and notices |
| --- | --- |
| Kingpin runtime | `kingpin-runtime@0.1.0-rc.5`, CC BY-NC 4.0. See `app/node_modules/kingpin-runtime/LICENSE` and `app/node_modules/kingpin-runtime/NOTICE.md`. |
| Python CDE evaluator | CC BY-NC 4.0. See `evaluator/LICENSE` and [evaluator attribution](evaluator/ATTRIBUTION.md) for the creator, upstream and exact revision. |
| Node.js | Node 24.14.1 for Apple Silicon. See `node/LICENSE` for Node and its bundled component notices. |
| MCP SDK and other npm packages | See `app/package-lock.json` for package versions, license IDs and integrity pins and each package directory under `app/node_modules/` for its license file. |
| Pydantic 2.13.5 | `site-packages/pydantic-2.13.5.dist-info/licenses/LICENSE` |
| Pydantic Core 2.46.5 | `site-packages/pydantic_core-2.46.5.dist-info/licenses/LICENSE` |
| Annotated Types 0.8.0 | `site-packages/annotated_types-0.8.0.dist-info/licenses/LICENSE` |
| Typing Extensions 4.16.0 | `site-packages/typing_extensions-4.16.0.dist-info/licenses/LICENSE` |
| Typing Inspection 0.4.4 | `site-packages/typing_inspection-0.4.4.dist-info/licenses/LICENSE` |

The runtime comes from [putmanmodel's agent-tool-governance-gateway](https://github.com/putmanmodel/agent-tool-governance-gateway).
The runtime and evaluator terms govern their independent use and redistribution.
See the [CC BY-NC 4.0 legal code](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en).
The five wheel binaries are retrieved and verified during setup. Their original
RECORD, WHEEL and license files ship with Kingpin. The Python framework is a
separate prerequisite obtained from python.org under its own terms.
