{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "body.repair",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/body.repair.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/body.repair.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/body.repair.json)

## Input JSON Schema

Repair a part the modelling kernel refuses, or an open part that should be a solid: faces SMLib refuses on their own are rebuilt on their own surfaces (geometry unchanged), free edges that pair up within \`gap\` are sewn (each sewn edge carries its own gap as its tolerance; the body's and the other edges' stay), and with \`patch\_holes\` the loops of free edges left (missing faces) are patched and sewn in. One undoable feature; refused, with why, when nothing applies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The part (body name). |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The widest gap between two free edges that is sewn, more than 0 and at most 1 mm. Default: 0.2 mm. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` patch_holes ` | ` boolean \| null ` | No | Patch each loop of free edges no pair explains (a missing face) and sew the patch in: the plane of the faces around it where they are all that plane, else a patch tangent to them (G1). Default: false (the reply offers the patches). | default: ` null ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Repair a part the modelling kernel refuses, or an open part that should be a solid: faces\nSMLib refuses on their own are rebuilt on their own surfaces (geometry unchanged), free edges\nthat pair up within `gap` are sewn (each sewn edge carries its own gap as its tolerance; the\nbody's and the other edges' stay), and with `patch_holes` the loops of free edges left (missing\nfaces) are patched and sewn in. One undoable feature; refused, with why, when nothing applies.",
  "properties": {
    "body": {
      "description": "The part (body name).",
      "type": "string"
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The widest gap between two free edges that is sewn, more than 0 and at most 1 mm.\nDefault: 0.2 mm."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "patch_holes": {
      "default": null,
      "description": "Patch each loop of free edges no pair explains (a missing face) and sew the patch in: the\nplane of the faces around it where they are all that plane, else a patch tangent to them\n(G1). Default: false (the reply offers the patches).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "body"
  ],
  "title": "RepairParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.repair\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` repair ` | [` RepairDone `](#output-json-schema-type-repairdone) | Yes |  |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a hole left open, refused faces, or remaining SMLib check failures), or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RepairDone

` object `

What the repair did, face by face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | The part is a closed solid now. |  |
| ` faces ` | ` array ` of (` integer `) | Yes | Faces before and after. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` holes ` | ` array ` of ([` RepairHole `](#output-json-schema-type-repairhole)) | Yes |  |  |
| ` largest_edge_tolerance ` | ` array ` of (` number `) | Yes | The largest edge tolerance before and after, mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` modelling ` | ` boolean ` | Yes | The modelling kernel takes the part now. |  |
| ` rebuilt ` | ` array ` of ([` RepairFace `](#output-json-schema-type-repairface)) | Yes |  |  |
| ` refused ` | ` array ` of ([` RepairFace `](#output-json-schema-type-repairface)) | Yes | Faces SMLib refuses that could not be rebuilt (the part may still be taken as a whole). |  |
| ` sewn ` | ` array ` of ([` RepairSewn `](#output-json-schema-type-repairsewn)) | Yes |  |  |
| ` volume ` | ` number \| null ` | Yes | Its volume, mm³, when it is a closed solid. | format: ` "double" ` |
| ` cusp_healed ` | ` string \| null ` | No | B-spline curve cusps and spurious UV trim curvature failures (\`SmBSplineCurve::Test #13\` and \`#14\`) healed without raising tolerances, in a line. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` gap_repaired ` | ` string \| null ` | No | Bad edge/surface, vertex/edge, and vertex/face gaps (\`SmBrep::Test #0–#4\`) certified and repaired within \`gap\`, in a line. |  |
| ` heal_failed ` | ` string \| null ` | No | That heal failed inside the kernel, and why: the repair went on from the part as it was. |  |
| ` healed ` | ` string \| null ` | No | The tolerance-scale defects SMLib's check fails that were healed first (edges shorter than their tolerance, sliver faces between coincident edges, curve pieces of no length), in a line; face indices in the rest of the report are the healed part's. |  |
| ` loop_healed ` | ` string \| null ` | No | Face loops that ran the wrong way or enclosed no area (\`SmTrimmingTools::Test #3\`, \`#4\`) fixed without moving geometry, in a line. |  |
| ` reoriented ` | ` boolean ` | No | The part was a closed solid inside out (negative volume) and its faces were turned over. |  |
| ` seam_healed ` | ` string \| null ` | No | Periodic-surface seam defects (\`SmFace::Test #36\`, \`#29\`, \`#31\`, \`SmVertexuse::Test #5\`) healed without growing tolerances, in a line. |  |


#### Output JSON Schema type RepairFace

` object `

A face rebuilt on its own surface, or one SMLib still refuses.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | ` integer ` | Yes | The face's index in the part's face order before the repair (from 0). | minimum: ` 0 `; format: ` "uint" ` |
| ` surface ` | ` string ` | Yes | Its surface: plane, cylinder, cone, sphere, torus or freeform. |  |
| ` why ` | ` string ` | Yes | What SMLib said about it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RepairHole

` object `

A loop of free edges no pair explains: a missing face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` continuity ` | ` string ` | Yes | g0 (a patch in the plane of the faces around it) or g1 (tangent to curved neighbours). |  |
| ` faces ` | ` array ` of (` integer `) | Yes | The faces around it, by index before the repair. |  |
| ` patch ` | ` not specified ` | Yes | The Patch that fills it: \`\{command: "surface.patch", params\}\`. |  |
| ` patched ` | ` boolean ` | Yes | The patch was made and sewn in. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No | Why it was not, when \`patch\_holes\` asked for it. |  |


#### Output JSON Schema type RepairSewn

` object `

Two free edges sewn into one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | A point halfway along the gap, \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` faces ` | ` array ` of (` integer `) | Yes | The faces on either side, by index before the repair. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` gap ` | ` number ` | Yes | The widest distance between the two edges, mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RepairDone": {
      "description": "What the repair did, face by face.",
      "properties": {
        "closed": {
          "description": "The part is a closed solid now.",
          "type": "boolean"
        },
        "cusp_healed": {
          "description": "B-spline curve cusps and spurious UV trim curvature failures (`SmBSplineCurve::Test #13`\nand `#14`) healed without raising tolerances, in a line.",
          "type": [
            "string",
            "null"
          ]
        },
        "faces": {
          "description": "Faces before and after.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_repaired": {
          "description": "Bad edge/surface, vertex/edge, and vertex/face gaps (`SmBrep::Test #0–#4`) certified and\nrepaired within `gap`, in a line.",
          "type": [
            "string",
            "null"
          ]
        },
        "heal_failed": {
          "description": "That heal failed inside the kernel, and why: the repair went on from the part as it was.",
          "type": [
            "string",
            "null"
          ]
        },
        "healed": {
          "description": "The tolerance-scale defects SMLib's check fails that were healed first (edges shorter\nthan their tolerance, sliver faces between coincident edges, curve pieces of no length),\nin a line; face indices in the rest of the report are the healed part's.",
          "type": [
            "string",
            "null"
          ]
        },
        "holes": {
          "items": {
            "$ref": "#/$defs/RepairHole"
          },
          "type": "array"
        },
        "largest_edge_tolerance": {
          "description": "The largest edge tolerance before and after, mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "loop_healed": {
          "description": "Face loops that ran the wrong way or enclosed no area (`SmTrimmingTools::Test #3`, `#4`)\nfixed without moving geometry, in a line.",
          "type": [
            "string",
            "null"
          ]
        },
        "modelling": {
          "description": "The modelling kernel takes the part now.",
          "type": "boolean"
        },
        "rebuilt": {
          "items": {
            "$ref": "#/$defs/RepairFace"
          },
          "type": "array"
        },
        "refused": {
          "description": "Faces SMLib refuses that could not be rebuilt (the part may still be taken as a whole).",
          "items": {
            "$ref": "#/$defs/RepairFace"
          },
          "type": "array"
        },
        "reoriented": {
          "description": "The part was a closed solid inside out (negative volume) and its faces were turned over.",
          "type": "boolean"
        },
        "seam_healed": {
          "description": "Periodic-surface seam defects (`SmFace::Test #36`, `#29`, `#31`, `SmVertexuse::Test #5`)\nhealed without growing tolerances, in a line.",
          "type": [
            "string",
            "null"
          ]
        },
        "sewn": {
          "items": {
            "$ref": "#/$defs/RepairSewn"
          },
          "type": "array"
        },
        "volume": {
          "description": "Its volume, mm³, when it is a closed solid.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "rebuilt",
        "refused",
        "sewn",
        "holes",
        "faces",
        "largest_edge_tolerance",
        "closed",
        "modelling",
        "volume"
      ],
      "type": "object"
    },
    "RepairFace": {
      "description": "A face rebuilt on its own surface, or one SMLib still refuses.",
      "properties": {
        "face": {
          "description": "The face's index in the part's face order before the repair (from 0).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "surface": {
          "description": "Its surface: plane, cylinder, cone, sphere, torus or freeform.",
          "type": "string"
        },
        "why": {
          "description": "What SMLib said about it.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "surface",
        "why"
      ],
      "type": "object"
    },
    "RepairHole": {
      "description": "A loop of free edges no pair explains: a missing face.",
      "properties": {
        "continuity": {
          "description": "g0 (a patch in the plane of the faces around it) or g1 (tangent to curved neighbours).",
          "type": "string"
        },
        "faces": {
          "description": "The faces around it, by index before the repair.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "patch": {
          "description": "The Patch that fills it: `{command: \"surface.patch\", params}`."
        },
        "patched": {
          "description": "The patch was made and sewn in.",
          "type": "boolean"
        },
        "why": {
          "description": "Why it was not, when `patch_holes` asked for it.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "faces",
        "continuity",
        "patched",
        "patch"
      ],
      "type": "object"
    },
    "RepairSewn": {
      "description": "Two free edges sewn into one.",
      "properties": {
        "at": {
          "description": "A point halfway along the gap, [x, y, z].",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "faces": {
          "description": "The faces on either side, by index before the repair.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap": {
          "description": "The widest distance between the two edges, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "faces",
        "gap",
        "at"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.repair` returns.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "repair": {
      "$ref": "#/$defs/RepairDone"
    },
    "warning": {
      "description": "A warning from the evaluation (a hole left open, refused faces, or remaining SMLib check failures), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms",
    "repair"
  ],
  "title": "RepairResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name (a part the modelling kernel refuses, or an open part that should be a solid); gap?: expr (default 0.2 mm, at most 1 mm: free edges that pair up within it are sewn, each sewn edge carrying its own gap as its tolerance); patch_holes?: bool (default false: loops of free edges left are patched, in the plane of the faces around them where those are that plane, else tangent to them, and sewn in; otherwise the reply offers the patches); name? → the feature, and repair: what changed face by face (rebuilt and refused faces, sewn gaps, holes with their surface.patch), faces and largest edge tolerance before and after, closed, modelling, volume. Refused with why when nothing applies
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "body",
  "id": "body.repair",
  "label": "Repair Part",
  "panel": "",
  "params": "body: its name (a part the modelling kernel refuses, or an open part that should be a solid); gap?: expr (default 0.2 mm, at most 1 mm: free edges that pair up within it are sewn, each sewn edge carrying its own gap as its tolerance); patch_holes?: bool (default false: loops of free edges left are patched, in the plane of the faces around them where those are that plane, else tangent to them, and sewn in; otherwise the reply offers the patches); name? → the feature, and repair: what changed face by face (rebuilt and refused faces, sewn gaps, holes with their surface.patch), faces and largest edge tolerance before and after, closed, modelling, volume. Refused with why when nothing applies",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
