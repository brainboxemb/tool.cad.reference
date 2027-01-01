{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.to_bodies",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.to_bodies.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.to_bodies.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.to_bodies.json)

## Input JSON Schema

Convert welds to bodies (W78): each bead copied into a body of its own, as any other.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ids ` | ` array ` of (` integer `) | No | Weld identities returned by weld.create; none: every weld. | default: ` [] ` |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Convert welds to bodies (W78): each bead copied into a body of its own, as any other.",
  "properties": {
    "ids": {
      "default": [],
      "description": "Weld identities returned by weld.create; none: every weld.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "title": "WeldToBodiesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The welds converted to bodies, and those that could not be.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` converted ` | ` array ` of ([` WeldBodyMade `](#output-json-schema-type-weldbodymade)) | Yes |  |  |
| ` skipped ` | ` array ` of ([` WeldNotConverted `](#output-json-schema-type-weldnotconverted)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` converted `

- ` Array item ` — [` WeldBodyMade `](#output-json-schema-type-weldbodymade)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — [` WeldNotConverted `](#output-json-schema-type-weldnotconverted)

### Referenced types

#### Output JSON Schema type WeldBodyMade

` object `

A bead that is a body now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` feature ` | ` integer ` | Yes | The base feature that holds the body. | minimum: ` 0 `; format: ` "uint64" ` |
| ` weld ` | ` integer ` | Yes | The weld's identity. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` material ` | ` string \| null ` | No | The design material the body is made of, which has the weld's density. Left out for a weld with no density: its bodies are given no material. |  |


#### Output JSON Schema type WeldNotConverted

` object `

A weld left as it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` why ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "WeldBodyMade": {
      "description": "A bead that is a body now.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "feature": {
          "description": "The base feature that holds the body.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "material": {
          "description": "The design material the body is made of, which has the weld's density. Left out for a weld\nwith no density: its bodies are given no material.",
          "type": [
            "string",
            "null"
          ]
        },
        "weld": {
          "description": "The weld's identity.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "weld",
        "feature",
        "body"
      ],
      "type": "object"
    },
    "WeldNotConverted": {
      "description": "A weld left as it is.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The welds converted to bodies, and those that could not be.",
  "properties": {
    "converted": {
      "items": {
        "$ref": "#/$defs/WeldBodyMade"
      },
      "type": "array"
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
    },
    "skipped": {
      "items": {
        "$ref": "#/$defs/WeldNotConverted"
      },
      "type": "array"
    }
  },
  "required": [
    "converted",
    "skipped"
  ],
  "title": "WeldsToBodies",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
ids?: weld identities (else every weld) → converted: [{weld, feature, body, material?}], a base feature per bead holding a copy of it, an ordinary body that does not follow the weld or its parts; material: a design material of the weld's density now, left out for a weld with no density, whose bodies are given no material; skipped: [{id, name, why}]. The welds stay, their own beads not drawn while the bodies are there. One undo step; refused when none can be converted
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "body",
  "id": "weld.to_bodies",
  "label": "Convert Welds to Bodies",
  "panel": "",
  "params": "ids?: weld identities (else every weld) → converted: [{weld, feature, body, material?}], a base feature per bead holding a copy of it, an ordinary body that does not follow the weld or its parts; material: a design material of the weld's density now, left out for a weld with no density, whose bodies are given no material; skipped: [{id, name, why}]. The welds stay, their own beads not drawn while the bodies are there. One undo step; refused when none can be converted",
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
| 0.77.0 | metadata changed | output: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
