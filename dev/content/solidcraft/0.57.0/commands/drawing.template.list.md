{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.template.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.template.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.template.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.template.list.json)

## Input JSON Schema

List the templates a new drawing can start from.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the templates a new drawing can start from.",
  "title": "TemplateListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.template.list\` returns: the built-in templates, ISO A4 to A0 for a part and for an assembly.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` templates ` | ` array ` of ([` TemplateEntry `](#output-json-schema-type-templateentry)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` templates `

- ` Array item ` — [` TemplateEntry `](#output-json-schema-type-templateentry)

### Referenced types

#### Output JSON Schema type TemplateEntry

` object `

One template a drawing can start from.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assembly ` | ` boolean ` | Yes | Whether it is an assembly's: the general tolerances it carries are an assembly's. |  |
| ` default ` | ` boolean ` | Yes | Whether \`drawing.create\` starts from it for this design when no template is named. |  |
| ` name ` | ` string ` | Yes | Its name, as \`drawing.create\`'s \`template\` takes it. |  |
| ` title ` | ` string ` | Yes | What the app calls it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TemplateEntry": {
      "description": "One template a drawing can start from.",
      "properties": {
        "assembly": {
          "description": "Whether it is an assembly's: the general tolerances it carries are an assembly's.",
          "type": "boolean"
        },
        "default": {
          "description": "Whether `drawing.create` starts from it for this design when no template is named.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name, as `drawing.create`'s `template` takes it.",
          "type": "string"
        },
        "title": {
          "description": "What the app calls it.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "title",
        "assembly",
        "default"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.template.list` returns: the built-in templates, ISO A4 to A0 for a part and for\nan assembly.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "templates": {
      "items": {
        "$ref": "#/$defs/TemplateEntry"
      },
      "type": "array"
    }
  },
  "required": [
    "templates"
  ],
  "title": "TemplateListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ templates: [{name, title, assembly: whether it is an assembly's, default: whether drawing.create starts from it for this design}], the built-ins: ISO A4 to A0 for a part and for an assembly, each with the ISO border, the built-in title block and its kind's general tolerances
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "drawing.template.list",
  "label": "List Drawing Templates",
  "panel": "",
  "params": "→ templates: [{name, title, assembly: whether it is an assembly's, default: whether drawing.create starts from it for this design}], the built-ins: ISO A4 to A0 for a part and for an assembly, each with the ISO border, the built-in title block and its kind's general tolerances",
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
| [0.61.0](../../0.61.0/commands/drawing.template.list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.template.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.template.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.template.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.template.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.template.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.template.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.template.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.template.list.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
