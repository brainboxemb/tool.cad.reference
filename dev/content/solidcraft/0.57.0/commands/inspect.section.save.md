{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "inspect.section.save",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/inspect.section.save.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/inspect.section.save.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/inspect.section.save.json)

## Input JSON Schema

Keep the Section Analysis on show as a named one of the design (\`inspect.section.save\`). One undo step. A saved section of the same name is replaced.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The name, 1 to 128 characters once surrounding spaces are cut. |  |
| ` plane ` | ` integer \| null ` | No | Keep only this plane of the section (by id), as one on show, instead of the whole section. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keep the Section Analysis on show as a named one of the design (`inspect.section.save`). One\nundo step. A saved section of the same name is replaced.",
  "properties": {
    "name": {
      "description": "The name, 1 to 128 characters once surrounding spaces are cut.",
      "type": "string"
    },
    "plane": {
      "description": "Keep only this plane of the section (by id), as one on show, instead of the whole section.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "name"
  ],
  "title": "SectionSaveParams",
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
name: what to call the Section Analysis on show (its planes, hidden ones too, and its hatch); a saved section of that name is replaced. Saved with the design; plane?: a plane's id, to keep only that plane (as one on show)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section.save",
  "label": "Save Section Analysis",
  "panel": "",
  "params": "name: what to call the Section Analysis on show (its planes, hidden ones too, and its hatch); a saved section of that name is replaced. Saved with the design; plane?: a plane's id, to keep only that plane (as one on show)",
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
| [0.61.0](../../0.61.0/commands/inspect.section.save.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.section.save.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/inspect.section.save.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.section.save.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.section.save.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.section.save.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
