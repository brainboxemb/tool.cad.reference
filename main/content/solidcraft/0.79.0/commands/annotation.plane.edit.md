{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.plane.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.plane.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.plane.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.plane.edit.json)

## Input JSON Schema

What \`annotation.plane.edit\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` set ` | [` PlaneSet `](#input-json-schema-type-planeset) | Yes |  |  |


### Referenced types

#### Input JSON Schema type PlaneSet

` object `

An annotation plane's changes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hidden ` | ` boolean \| null ` | No | Kept but not drawn. |  |
| ` name ` | ` string \| null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "PlaneSet": {
      "additionalProperties": false,
      "description": "An annotation plane's changes.",
      "properties": {
        "hidden": {
          "description": "Kept but not drawn.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.plane.edit` takes.",
  "properties": {
    "plane": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "set": {
      "$ref": "#/$defs/PlaneSet"
    }
  },
  "required": [
    "plane",
    "set"
  ],
  "title": "PlaneEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What edit and delete return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` needs_attention ` | ` array ` of (` integer `) | No | Frames that now name a letter no datum of their component has: kept, and they need attention. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` needs_attention `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What edit and delete return.",
  "properties": {
    "changed": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "needs_attention": {
      "description": "Frames that now name a letter no datum of their component has: kept, and they need\nattention.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "changed"
  ],
  "title": "ChangeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plane: id; set: {name?, hidden?} → what changed. One undo step if changed.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "annotation.plane.edit",
  "label": "Edit Annotation Plane",
  "panel": "",
  "params": "plane: id; set: {name?, hidden?} → what changed. One undo step if changed.",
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
