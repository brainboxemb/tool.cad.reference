{
  "referenceKind": "overview",
  "title": "SolidCraft",
  "type": "reference",
  "url": "/solidcraft/"
}

| Version | Commands | Schemas (in / out) | Registry changes from | Typed changes from |
| --- | --- | --- | --- | --- |
| [0.73.0](0.73.0/_index.md) | 1247 | 1189 / 1186 | [0.61.0: +103 / −0 / 1144 changed](0.73.0/changes.md) | [0.61.0: +103 / −0 / 463 changed](0.73.0/changes.md) |

Changes compare captured native metadata, not verified compatibility. Baseline means no earlier captured release.

## Where does this information come from?

The command list and parameter summaries come directly from the released SolidCraft CLI. We run `solidcraft-cli commands` and capture the input/output JSON Schemas with `engine.describe` for each command. The native registry and typed contracts are independently re-read and compared for equality.

**Find the information in SolidCraft itself:**

- [Official command reference](https://docs.solidcraft.io/reference/commands.html) — generated command catalog and practical guides.
- [Command engine documentation](https://docs.solidcraft.io/dev/commands.html) — registry and typed contracts.
- [Official source repository](https://github.com/tangency-labs/solidcraft) — source and release history.

**Read-only lookup example** (with the matching CLI installed):

```sh
solidcraft-cli --version
solidcraft-cli commands
```

Save the following as `describe.json`:

```json
{
  "commands": [
    {
      "command": "engine.describe",
      "params": {
        "command": "solid.box"
      }
    }
  ]
}
```

```sh
solidcraft-cli run describe.json --param-check strict --results
```

A native null input/output schema means that no typed schema is exposed for that field. It is not a fabricated schema or a claim that the command is unsupported.

CAD Reference is an independent, versioned view of native metadata. It keeps captured JSON and source provenance, generates readable Markdown, and compares captured releases. The original backend is the source of the API, not Forge or an AI-generated specification.

The upstream online documentation may describe a newer release than this reference. Use the selected version's capture provenance and recorded upstream commit for reproducible work. Metadata and documentation do not establish that a geometry operation works.
