{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.plane.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.plane.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.plane.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.plane.list.json)

## Input JSON Schema

What \`annotation.plane.list\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer \| null ` | No | Only this component's planes. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.plane.list` takes.",
  "properties": {
    "component": {
      "default": null,
      "description": "Only this component's planes.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "PlaneListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`annotation.plane.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` planes ` | ` array ` of ([` PlaneResult `](#output-json-schema-type-planeresult)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` planes `

- ` Array item ` — [` PlaneResult `](#output-json-schema-type-planeresult)

### Referenced types

#### Output JSON Schema type PlaneResult

` object `

One annotation plane, as the list and the add command give it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` datums ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` dimensions ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` frames ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` on ` | ` not specified ` | Yes | What it lies on, as saved. |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` status ` | ` string ` | Yes | \`ok\` or \`lost\` (its face or named plane is gone; it stays where it was last found). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PlaneResult": {
      "description": "One annotation plane, as the list and the add command give it.",
      "properties": {
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "datums": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "dimensions": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frames": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "hidden": {
          "type": "boolean"
        },
        "name": {
          "type": "string"
        },
        "on": {
          "description": "What it lies on, as saved."
        },
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "status": {
          "description": "`ok` or `lost` (its face or named plane is gone; it stays where it was last found).",
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "plane",
        "component",
        "name",
        "on",
        "status",
        "frames",
        "datums",
        "dimensions",
        "hidden"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.plane.list` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "planes": {
      "items": {
        "$ref": "#/$defs/PlaneResult"
      },
      "type": "array"
    }
  },
  "required": [
    "planes"
  ],
  "title": "PlaneListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id → planes: [{plane, component, name, on, status (ok|lost), why?, frames, datums, dimensions, hidden}]. Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "annotation.plane.list",
  "label": "List Annotation Planes",
  "panel": "",
  "params": "component?: id → planes: [{plane, component, name, on, status (ok|lost), why?, frames, datums, dimensions, hidden}]. Read-only.",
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
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
