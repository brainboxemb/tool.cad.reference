{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "inspect.section.rename",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/inspect.section.rename.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/inspect.section.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/inspect.section.rename.json)

## Input JSON Schema

Rename a saved section (\`inspect.section.rename\`). One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The new name, 1 to 128 characters once surrounding spaces are cut; no other saved section may have it. |  |
| ` section ` | ` string ` | Yes | The saved section to rename, by name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a saved section (`inspect.section.rename`). One undo step.",
  "properties": {
    "name": {
      "description": "The new name, 1 to 128 characters once surrounding spaces are cut; no other saved\nsection may have it.",
      "type": "string"
    },
    "section": {
      "description": "The saved section to rename, by name.",
      "type": "string"
    }
  },
  "required": [
    "section",
    "name"
  ],
  "title": "SectionRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.section.save\` and \`inspect.section.rename\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` planes ` | ` integer ` | Yes | How many planes it holds, hidden ones included. | minimum: ` 0 `; format: ` "uint" ` |
| ` section ` | ` string ` | Yes | The name the section is kept under. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.section.save` and `inspect.section.rename` return.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "planes": {
      "description": "How many planes it holds, hidden ones included.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "section": {
      "description": "The name the section is kept under.",
      "type": "string"
    }
  },
  "required": [
    "section",
    "planes"
  ],
  "title": "SectionSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
section: a saved section's name, name: the new one
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "inspect.section.rename",
  "label": "Rename Saved Section Analysis",
  "panel": "",
  "params": "section: a saved section's name, name: the new one",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/inspect.section.rename.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.section.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.section.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.section.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.section.rename.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.section.rename.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
