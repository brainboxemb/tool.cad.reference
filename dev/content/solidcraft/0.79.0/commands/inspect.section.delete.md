{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.section.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.section.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.section.delete.json)

## Input JSON Schema

A saved section by name (\`inspect.section.delete\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` section ` | ` string ` | Yes | The saved section, by name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A saved section by name (`inspect.section.delete`).",
  "properties": {
    "section": {
      "description": "The saved section, by name.",
      "type": "string"
    }
  },
  "required": [
    "section"
  ],
  "title": "SectionNamedParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.section.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes | The name of the saved section that is gone. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.section.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The name of the saved section that is gone.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "deleted"
  ],
  "title": "SectionDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
section: a saved section's name; its planes leave the section on show with it, and other planes on show stay
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "inspect.section.delete",
  "label": "Delete Saved Section Analysis",
  "panel": "",
  "params": "section: a saved section's name; its planes leave the section on show with it, and other planes on show stay",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
