{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.cage_check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.prototype.cage_check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.prototype.cage_check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.prototype.cage_check.json)

Check Form Cage

## Input JSON Schema


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "title": "Empty",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Where the active Form's cage is irregular, each list sorted by ID, for the whole Form (both sides of a mirror). Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` free_edges ` | ` array ` of (` array ` of (` integer `)) | Yes | Logical edges of one face, each as its two points, the smaller first. |  |
| ` n_gons ` | ` array ` of ([` CageNGon `](#output-json-schema-type-cagengon)) | Yes | Cage faces with other than four sides; a refined Form has none. |  |
| ` open_rims ` | ` integer ` | Yes | How many separate open rims the free edges make. | minimum: ` 0 `; format: ` "uint" ` |
| ` star_points ` | ` array ` of ([` CageStarPoint `](#output-json-schema-type-cagestarpoint)) | Yes |  |  |
| ` t_points ` | ` array ` of (` integer `) | Yes | Logical points on the side of a face where an edge of a finer neighbour ends; only refined Forms have them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` free_edges `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` n_gons `

- ` Array item ` — [` CageNGon `](#output-json-schema-type-cagengon)

### Structure: ` star_points `

- ` Array item ` — [` CageStarPoint `](#output-json-schema-type-cagestarpoint)

### Structure: ` t_points `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Referenced types

#### Output JSON Schema type CageNGon

` object `

A cage face with other than four sides.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The logical face ID. | minimum: ` 0 `; format: ` "uint" ` |
| ` sides ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CageStarPoint

` object `

A star point of the cage check: a Form point where, in the cage the subdivision runs on, other than four edges meet, or more than three on an open rim.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` rim ` | ` boolean ` | Yes | Whether it lies on an open rim. |  |
| ` valence ` | ` integer ` | Yes | How many cage edges meet there. | minimum: ` 0 `; format: ` "uint" ` |
| ` vertex ` | ` integer ` | Yes | The logical point ID. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CageNGon": {
      "description": "A cage face with other than four sides.",
      "properties": {
        "face": {
          "description": "The logical face ID.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "sides": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "face",
        "sides"
      ],
      "type": "object"
    },
    "CageStarPoint": {
      "description": "A star point of the cage check: a Form point where, in the cage the subdivision runs on, other\nthan four edges meet, or more than three on an open rim.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "rim": {
          "description": "Whether it lies on an open rim.",
          "type": "boolean"
        },
        "valence": {
          "description": "How many cage edges meet there.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "vertex": {
          "description": "The logical point ID.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "vertex",
        "valence",
        "rim"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Where the active Form's cage is irregular, each list sorted by ID, for the whole Form (both\nsides of a mirror). Read-only.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "free_edges": {
      "description": "Logical edges of one face, each as its two points, the smaller first.",
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "n_gons": {
      "description": "Cage faces with other than four sides; a refined Form has none.",
      "items": {
        "$ref": "#/$defs/CageNGon"
      },
      "type": "array"
    },
    "open_rims": {
      "description": "How many separate open rims the free edges make.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "star_points": {
      "items": {
        "$ref": "#/$defs/CageStarPoint"
      },
      "type": "array"
    },
    "t_points": {
      "description": "Logical points on the side of a face where an edge of a finer neighbour ends; only\nrefined Forms have them.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "star_points",
    "n_gons",
    "t_points",
    "free_edges",
    "open_rims"
  ],
  "title": "CageCheckReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters. Changes nothing. Where the active Form's cage is irregular, which is where its surface tends to ripple, for the whole Form (both sides of a mirror): star_points (point IDs where, in the cage the subdivision runs on, other than four edges meet, or more than three on an open rim, with valence and rim; one inside a dissolved region is listed though no face names it), n_gons (faces with other than four sides; a refined Form, or one with a dissolved edge, has none), t_points (points on the side of a refined Form's face where an edge of a finer neighbour ends), free_edges ([a,b], edges of one face) and open_rims (how many rims they make). The IDs are the ones the selection and the other Form commands take.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "form.prototype.cage_check",
  "label": "Check Form Cage",
  "panel": "",
  "params": "No parameters. Changes nothing. Where the active Form's cage is irregular, which is where its surface tends to ripple, for the whole Form (both sides of a mirror): star_points (point IDs where, in the cage the subdivision runs on, other than four edges meet, or more than three on an open rim, with valence and rim; one inside a dissolved region is listed though no face names it), n_gons (faces with other than four sides; a refined Form, or one with a dissolved edge, has none), t_points (points on the side of a refined Form's face where an edge of a finer neighbour ends), free_edges ([a,b], edges of one face) and open_rims (how many rims they make). The IDs are the ones the selection and the other Form commands take.",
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
| 0.74.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
