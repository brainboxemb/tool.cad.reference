# Agent reference access

Use the captured reference as evidence for an exact backend version, not as a substitute for testing geometry. No local installation or MCP service is needed to read the published contracts.

## Select the reference

- Stable: [version index](https://raw.githubusercontent.com/brainboxemb/tool.cad.reference/build/main/index.json).
- Development: [version index](https://raw.githubusercontent.com/brainboxemb/tool.cad.reference/build/dev/index.json).
- Human-readable [reference website](https://brainboxemb.github.io/tool.cad.reference/).

Choose the version matching the intended runtime. The raw URL base is `https://raw.githubusercontent.com/brainboxemb/tool.cad.reference/<build-ref>/<scope>/`, where the build ref is `build` or its exact commit SHA, and scope is `main` or `dev`. For reproducible research resolve the build branch once and use that commit SHA for all reads. `SOURCE_COMMIT.txt` identifies the source checkout that produced the scope; it is not the build branch commit.

## Targeted lookup

Relative to the chosen scope:

| Need | Path |
| --- | --- |
| Available backend versions | `index.json` |
| SolidCraft command IDs | `solidcraft/<version>/index.json` |
| SolidCraft registry entry | `solidcraft/<version>/commands/<id>.json` |
| SolidCraft input/output contracts | `solidcraft/<version>/describe/<id>.json` |
| SolidCraft capture provenance | `solidcraft/<version>/SOURCE.md`, `DESCRIBE_SOURCE.json` in the same version directory |
| Mitcad native vocabulary | `mitcad/<version>/index.json` |
| Mitcad model command | `mitcad/<version>/commands/<name>.json` |
| Mitcad schema-only command | `mitcad/<version>/schemas/<name>.json` |
| Mitcad feature type | `mitcad/<version>/features/<name>.json` |
| Mitcad query | `mitcad/<version>/queries/<name>.json` |
| Mitcad MCP transport tool | `mitcad/<version>/tools/<name>.json` |
| Mitcad provenance | `mitcad/<version>/SOURCE.json` |

Read the small version index to discover a name if unknown; fetch only the relevant records. For human-readable explanation the corresponding Markdown is under `content/<backend>/<version>/` (same command/category and name). Do not assume a command name is shared between engines.

SolidCraft describe files are arrays containing the native record with input and output schemas. Follow local schema references within that record. For Mitcad, distinguish the transport tool from the command it executes, and inspect feature-specific documentation when constructing the definition. Native reference records are arrays of pages; read every page. A feature reference may have native text and examples without a standalone JSON Schema.

If a schema is null, it is not a typed contract. A missing file is not proof of an unsupported operation. Check the version index and provenance. Mitcad native lookup errors are evidence of a lookup gap, not invented schemas or proof of geometry behavior. Examples are not replay-verified.

## Verified examples

The following links use one fixed published build revision, `8e5417d8042061c9e0cfc0677523c6651265eef1`:

- [SolidCraft 0.50.0 solid.box describe](https://raw.githubusercontent.com/brainboxemb/tool.cad.reference/8e5417d8042061c9e0cfc0677523c6651265eef1/main/solidcraft/0.50.0/describe/solid.box.json): input requires length, width and height; output is an object. Read the actual schema before generating a command.
- [Mitcad 0.70.0 add_feature schema](https://raw.githubusercontent.com/brainboxemb/tool.cad.reference/8e5417d8042061c9e0cfc0677523c6651265eef1/main/mitcad/0.70.0/schemas/add_feature.json): requires cmd and def. For a box read the [box feature reference](https://raw.githubusercontent.com/brainboxemb/tool.cad.reference/8e5417d8042061c9e0cfc0677523c6651265eef1/main/mitcad/0.70.0/features/box.json); it supplies native text and example, not a feature schema.
- [Mitcad autoselect_profiles query](https://raw.githubusercontent.com/brainboxemb/tool.cad.reference/8e5417d8042061c9e0cfc0677523c6651265eef1/main/mitcad/0.70.0/queries/autoselect_profiles.json): a documented native lookup gap.

These are metadata lookups, not runtime operation tests. Record backend, version, build revision and evidence paths in research output. If access to raw files is unavailable, state that limitation rather than guessing an API.
