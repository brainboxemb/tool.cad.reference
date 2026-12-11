{
  "referenceKind": "overview",
  "title": "SolidCraft",
  "type": "reference",
  "url": "/solidcraft/"
}

| Version | Commands | Schemas (in / out) | Registry changes from | Typed changes from |
| --- | --- | --- | --- | --- |
| [0.61.0](0.61.0/_index.md) | 1144 | 1080 / 1078 | [0.57.0: +54 / −0 / 93 changed](0.61.0/changes.md) | [0.57.0: +54 / −0 / 332 changed](0.61.0/changes.md) |
| [0.57.0](0.57.0/_index.md) | 1090 | 1025 / 1023 | [0.56.0: +12 / −0 / 1078 changed](0.57.0/changes.md) | [0.56.0: +12 / −0 / 151 changed](0.57.0/changes.md) |
| [0.56.0](0.56.0/_index.md) | 1078 | 1013 / 1011 | [0.54.1: +50 / −0 / 69 changed](0.56.0/changes.md) | [0.54.1: +50 / −0 / 212 changed](0.56.0/changes.md) |
| [0.54.1](0.54.1/_index.md) | 1028 | 963 / 961 | [0.53.0: +16 / −0 / 63 changed](0.54.1/changes.md) | [0.53.0: +16 / −0 / 109 changed](0.54.1/changes.md) |
| [0.53.0](0.53.0/_index.md) | 1012 | 947 / 945 | [0.52.0: +18 / −0 / 62 changed](0.53.0/changes.md) | [0.52.0: +18 / −0 / 134 changed](0.53.0/changes.md) |
| [0.52.0](0.52.0/_index.md) | 994 | 929 / 927 | [0.50.0: +64 / −0 / 83 changed](0.52.0/changes.md) | [0.50.0: +64 / −0 / 151 changed](0.52.0/changes.md) |
| [0.50.0](0.50.0/_index.md) | 930 | 864 / 862 | [0.49.0: +44 / −0 / 72 changed](0.50.0/changes.md) | [0.49.0: +44 / −0 / 81 changed](0.50.0/changes.md) |
| [0.49.0](0.49.0/_index.md) | 886 | 821 / 819 | [0.48.1: +20 / −0 / 35 changed](0.49.0/changes.md) | [0.48.1: +20 / −0 / 46 changed](0.49.0/changes.md) |
| [0.48.1](0.48.1/_index.md) | 866 | 801 / 799 | [0.45.0: +50 / −3 / 78 changed](0.48.1/changes.md) | [0.45.0: +50 / −3 / 751 changed](0.48.1/changes.md) |
| [0.45.0](0.45.0/_index.md) | 819 | 738 / 736 | [0.43.0: +161 / −0 / 76 changed](0.45.0/changes.md) | [0.43.0: +161 / −0 / 127 changed](0.45.0/changes.md) |
| [0.43.0](0.43.0/_index.md) | 658 | 628 / 628 | [0.42.0: +11 / −0 / 26 changed](0.43.0/changes.md) | [0.42.0: +11 / −0 / 29 changed](0.43.0/changes.md) |
| [0.42.0](0.42.0/_index.md) | 647 | 612 / 612 | Baseline | Baseline |

Changes compare captured native metadata, not verified compatibility. Baseline means no earlier captured release.

## Engineering reference

Version-scoped research notes. Read each note's scope and limitations; native API declarations are not runtime verification.

- [Box placement and length expressions — SolidCraft 0.50.0](research/0.50.0-box-dimensions.md)
- [Sketch-to-solid profile selection — SolidCraft 0.52.0](research/0.52.0-sketch-to-solid.md)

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
