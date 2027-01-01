{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.zone",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.zone.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.zone.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.zone.json)

## Input JSON Schema

What \`annotation.zone\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` integer ` | Yes | The feature control frame. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | One placement of the frame's component: the zone is given where that part stands. Default: where the frame's face stands. |  |


### Structure: ` occurrence `

- ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.zone` takes.",
  "properties": {
    "frame": {
      "description": "The feature control frame.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "occurrence": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePath"
        },
        {
          "type": "null"
        }
      ],
      "description": "One placement of the frame's component: the zone is given where that part stands. Default:\nwhere the frame's face stands."
    }
  },
  "required": [
    "frame"
  ],
  "title": "ZoneParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`annotation.zone\` returns. With the status \`ok\` it has every field that describes the zone; with any other it has \`why\` and none of them.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` array ` of (` string `) | Yes | The datums the frame names, by letters, primary first. |  |
| ` frame ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` status ` | ` string ` | Yes | \`ok\`; \`lost\`, \`ambiguous\`, \`suppressed\`, \`failed\` or \`unmeasurable\` when its face or a datum isn't found as one flat face (\`ambiguous\` too when two datum features share a letter, \`unmeasurable\` too when a name is found, but not by its exact history); \`invalid\` when the frame can't have a zone as it is, such as one with a datum on another component's face; \`not\_yet\` when a zone like it isn't described yet. |  |
| ` angle_deg ` | ` number \| null ` | No | An angularity's: the angle between the face and its first datum, 0 to 90. It is the model's, as a frame saves none. | format: ` "double" ` |
| ` covers ` | [` CoveredFace `](#output-json-schema-type-coveredface) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` free ` | ` array ` of ([` ZoneFreedom `](#output-json-schema-type-zonefreedom)) | No | What they leave free. |  |
| ` held ` | ` array ` of ([` ZoneFreedom `](#output-json-schema-type-zonefreedom)) | No | What the datums hold of the zone, empty without a datum. |  |
| ` middle ` | [` MiddlePlane `](#output-json-schema-type-middleplane) | No |  |  |
| ` shape ` | [` ZoneShapeWord `](#output-json-schema-type-zoneshapeword) | No |  |  |
| ` why ` | ` string \| null ` | No | Why there is no zone. |  |
| ` width_mm ` | ` number ` | No | The whole width in mm: half of it lies on each side of the middle plane. | format: ` "double" ` |


### Structure: ` datums `

- ` Array item ` — ` string `

### Structure: ` free `

- ` Array item ` — [` ZoneFreedom `](#output-json-schema-type-zonefreedom)

### Structure: ` held `

- ` Array item ` — [` ZoneFreedom `](#output-json-schema-type-zonefreedom)

### Referenced types

#### Output JSON Schema type CoveredFace

` object `

The face a zone is for.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | ` string ` | Yes | Its persistent name, as \`model.faces\` gives it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` path ` | ` array ` of (` integer `) | No | The occurrences its body is placed through, from the top. |  |


#### Output JSON Schema type MiddlePlane

` object `

The plane halfway between a zone's two planes, in the design's frame.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` normal ` | ` array ` of (` number `) | Yes | Its unit normal, on the side of the face's own, out of the material. For parallelism and perpendicularity it is at exactly 0° or 90° to the first datum, else it is the face's. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point ` | ` array ` of (` number `) | Yes | The middle (centroid) of the face's area, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ZoneFreedom

` "direction" ` \| ` "angle" ` \| ` "turn" ` \| ` "position" `

One thing of a zone the datums hold or leave free.

- ` oneOf 1 ` — ` "direction" `: Which way the zone faces, altogether.
- ` oneOf 2 ` — ` "angle" `: Only the zone's angle to the datum: it can still \`turn\` about the datum's normal.
- ` oneOf 3 ` — ` "turn" `: The turn about the datum's normal.
- ` oneOf 4 ` — ` "position" `: Where the zone lies along its normal.

#### Output JSON Schema type ZoneShapeWord

` "between_two_planes" `

The shape of a tolerance zone.

- ` oneOf 1 ` — ` "between_two_planes" `: Between two parallel planes.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "CoveredFace": {
      "description": "The face a zone is for.",
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "description": "Its persistent name, as `model.faces` gives it.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The occurrences its body is placed through, from the top.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "body",
        "face"
      ],
      "type": "object"
    },
    "MiddlePlane": {
      "description": "The plane halfway between a zone's two planes, in the design's frame.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "normal": {
          "description": "Its unit normal, on the side of the face's own, out of the material. For parallelism and\nperpendicularity it is at exactly 0° or 90° to the first datum, else it is the face's.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "point": {
          "description": "The middle (centroid) of the face's area, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "point",
        "normal"
      ],
      "type": "object"
    },
    "ZoneFreedom": {
      "description": "One thing of a zone the datums hold or leave free.",
      "oneOf": [
        {
          "const": "direction",
          "description": "Which way the zone faces, altogether.",
          "type": "string"
        },
        {
          "const": "angle",
          "description": "Only the zone's angle to the datum: it can still `turn` about the datum's normal.",
          "type": "string"
        },
        {
          "const": "turn",
          "description": "The turn about the datum's normal.",
          "type": "string"
        },
        {
          "const": "position",
          "description": "Where the zone lies along its normal.",
          "type": "string"
        }
      ]
    },
    "ZoneShapeWord": {
      "description": "The shape of a tolerance zone.",
      "oneOf": [
        {
          "const": "between_two_planes",
          "description": "Between two parallel planes.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.zone` returns. With the status `ok` it has every field that describes the zone;\nwith any other it has `why` and none of them.",
  "properties": {
    "angle_deg": {
      "description": "An angularity's: the angle between the face and its first datum, 0 to 90. It is the model's,\nas a frame saves none.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "covers": {
      "$ref": "#/$defs/CoveredFace"
    },
    "datums": {
      "description": "The datums the frame names, by letters, primary first.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "free": {
      "description": "What they leave free.",
      "items": {
        "$ref": "#/$defs/ZoneFreedom"
      },
      "type": "array"
    },
    "held": {
      "description": "What the datums hold of the zone, empty without a datum.",
      "items": {
        "$ref": "#/$defs/ZoneFreedom"
      },
      "type": "array"
    },
    "middle": {
      "$ref": "#/$defs/MiddlePlane"
    },
    "shape": {
      "$ref": "#/$defs/ZoneShapeWord"
    },
    "status": {
      "description": "`ok`; `lost`, `ambiguous`, `suppressed`, `failed` or `unmeasurable` when its face or a datum\nisn't found as one flat face (`ambiguous` too when two datum features share a letter,\n`unmeasurable` too when a name is found, but not by its exact history); `invalid` when the\nframe can't have a zone as it is, such as one with a datum on another component's face;\n`not_yet` when a zone like it isn't described yet.",
      "type": "string"
    },
    "why": {
      "description": "Why there is no zone.",
      "type": [
        "string",
        "null"
      ]
    },
    "width_mm": {
      "description": "The whole width in mm: half of it lies on each side of the middle plane.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "frame",
    "status",
    "datums"
  ],
  "title": "ZoneResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
frame: id; occurrence?: [occurrence ids from the top down] a placement of the frame's component (default: where the frame's face stands) → the tolerance zone the frame asks for, read off the exact model: {frame, status, why?, datums, shape: between_two_planes, width_mm (the whole width, half on each side of the middle), middle: {point, normal} in the design's frame, angle_deg? (angularity: the model's angle between the face and the first datum), covers: {body, face, path?}, held, free}. held and free say what the datums fix: direction (which way the zone faces), angle (only its angle to the datum), turn (about the datum's normal), position (along the zone's normal). For flatness, parallelism, perpendicularity and angularity of a flat face against flat datum faces. Otherwise there is no zone, and status and why say the reason: lost|ambiguous|suppressed|failed|unmeasurable (the face or a datum isn't found as one face, or not by its name's exact history, so it may be another face), invalid (the frame can't have a zone as it is, such as perpendicularity whose first datum isn't at 90°, or a datum on another component's face, which annotation.check lists as other_component), not_yet (not described yet). Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.zone",
  "label": "Inspect Tolerance Zone",
  "panel": "",
  "params": "frame: id; occurrence?: [occurrence ids from the top down] a placement of the frame's component (default: where the frame's face stands) → the tolerance zone the frame asks for, read off the exact model: {frame, status, why?, datums, shape: between_two_planes, width_mm (the whole width, half on each side of the middle), middle: {point, normal} in the design's frame, angle_deg? (angularity: the model's angle between the face and the first datum), covers: {body, face, path?}, held, free}. held and free say what the datums fix: direction (which way the zone faces), angle (only its angle to the datum), turn (about the datum's normal), position (along the zone's normal). For flatness, parallelism, perpendicularity and angularity of a flat face against flat datum faces. Otherwise there is no zone, and status and why say the reason: lost|ambiguous|suppressed|failed|unmeasurable (the face or a datum isn't found as one face, or not by its name's exact history, so it may be another face), invalid (the frame can't have a zone as it is, such as perpendicularity whose first datum isn't at 90°, or a datum on another component's face, which annotation.check lists as other_component), not_yet (not described yet). Read-only.",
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
| 0.74.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
