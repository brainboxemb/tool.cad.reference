{
  "referenceKind": "overview",
  "title": "Mitcad",
  "type": "reference",
  "url": "/mitcad/"
}

| Version | Commands / schemas | Queries | Features | MCP tools | Native changes |
| --- | --- | --- | --- | --- | --- |
| [0.86.0](0.86.0/_index.md) | 436 / 434 | 252 | 152 | 11 | [0.83.0: +42 / −0 / 203 changed](0.86.0/_index.md) |
| [0.83.0](0.83.0/_index.md) | 412 / 410 | 239 | 147 | 11 | [0.82.0: +2 / −0 / 224 changed](0.83.0/_index.md) |
| [0.82.0](0.82.0/_index.md) | 412 / 410 | 237 | 147 | 11 | [0.79.0: +61 / −0 / 230 changed](0.82.0/_index.md) |
| [0.79.0](0.79.0/_index.md) | 389 / 387 | 214 | 132 | 11 | [0.77.0: +25 / −0 / 161 changed](0.79.0/_index.md) |
| [0.77.0](0.77.0/_index.md) | 378 / 376 | 201 | 132 | 10 | [0.70.0: +71 / −0 / 387 changed](0.77.0/_index.md) |
| [0.70.0](0.70.0/_index.md) | 345 / 343 | 177 | 118 | 10 | Baseline |

Native headless MCP coverage; changes count commands, queries, features and MCP tools together, including documentation changes. Baseline means no earlier captured release.

## Engineering reference

Version-scoped research notes. Read each note's scope and limitations; native API declarations are not runtime verification.

- [Box placement and length expressions — Mitcad 0.70.0](research/0.70.0-box-dimensions.md)
- [Sketch-to-solid profile selection — Mitcad 0.77.0](research/0.77.0-sketch-to-solid.md)

## Where does this information come from?

The reference comes from the released Mitcad headless MCP server, not from scraping the website. We read the native command reference resource, enumerate tools and vocabulary, and request each command, query and feature via `model_reference`, following pagination. Two independent read-only sessions must return equal data.

**Find the information in Mitcad itself:**

- [Official website](https://mitcad.org/) — product and project entrypoint.
- [Official MCP documentation](https://github.com/mitcad/Mitcad/blob/main/docs/mcp.md) — reference lookup and server usage.
- [Official source repository](https://github.com/mitcad/Mitcad) — native model API documentation and releases.

**Read-only lookup example** (start the matching CLI and connect an MCP client):

```sh
mitcad-cli --version
mitcad-cli mcp --workspace /tmp
```

Use the native resource `mitcad://reference/commands`, or call the MCP tool `model_reference` with these arguments:

```json
{
  "command": "add_feature",
  "extended": true
}
```

For a feature definition, query the feature separately:

```json
{
  "extended": true,
  "feature": "box"
}
```

Model commands, queries, feature definitions and MCP transport tools are distinct. Native lookup errors are retained as gaps; a feature may have reference text and examples without a standalone schema. The scope is the headless server, not the GUI, and examples are not replay-verified.

CAD Reference is an independent, versioned view of native metadata. It keeps captured JSON and source provenance, generates readable Markdown, and compares captured releases. The original backend is the source of the API, not Forge or an AI-generated specification.

The upstream online documentation may describe a newer release than this reference. Use the selected version's capture provenance and recorded upstream commit for reproducible work. Metadata and documentation do not establish that a geometry operation works.
