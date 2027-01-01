{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.undercuts",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.undercuts.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.undercuts.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.undercuts.json)

## Input JSON Schema

\`inspect.undercuts\`: which areas of a body can't come free along a pull direction.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The body to check (default: the only visible solid body). | default: ` null ` |
| ` max_steps ` | ` integer \| null ` | No | The most steps the check may take; the faces it doesn't reach are listed under \`unchecked\`. It doesn't bound the whole time: the faces' own areas and boxes are read first and are not counted. | default: ` null `; minimum: ` 1 `; format: ` "uint64" ` |
| ` pull ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | The pull direction, not zero (default \`\[0, 0, 1\]\`). The part is pulled both ways along it. Give all its digits: a wall more than 0.000001 radians off it is no longer upright. |  |


### Structure: ` pull `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Direction3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.undercuts`: which areas of a body can't come free along a pull direction.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body to check (default: the only visible solid body).",
      "type": [
        "string",
        "null"
      ]
    },
    "max_steps": {
      "default": null,
      "description": "The most steps the check may take; the faces it doesn't reach are listed under\n`unchecked`. It doesn't bound the whole time: the faces' own areas and boxes are read\nfirst and are not counted.",
      "format": "uint64",
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "pull": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "The pull direction, not zero (default `[0, 0, 1]`). The part is pulled both ways along\nit. Give all its digits: a wall more than 0.000001 radians off it is no longer upright."
    }
  },
  "title": "UndercutsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`inspect.undercuts\`'s reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` areas_mm2 ` | [` UndercutAreas `](#output-json-schema-type-undercutareas) | Yes | The areas by group. |  |
| ` body ` | ` string ` | Yes | The body checked. |  |
| ` clear ` | ` boolean ` | Yes | The verdict: \`complete\`, and nothing undercut, possibly undercut or sealed. |  |
| ` complete ` | ` boolean ` | Yes | Every face was judged and the limit was not reached. |  |
| ` free_tolerance_mm ` | ` number ` | Yes | "Free" means free down to this size, in mm. It is 0.004, and more where a tall wall leans a little off the pull. Beside a sharp inner corner or a round face a wider strip of a wall can be missed. | format: ` "double" ` |
| ` limit_reached ` | ` boolean ` | Yes | The limit on the work ran out. \`unchecked\` may still be empty, when only the work on the errors was left: read \`complete\`. |  |
| ` possible_undercuts ` | ` array ` of ([` UndercutFace `](#output-json-schema-type-undercutface)) | Yes | The faces to look at: the area found may be a real undercut or the method's own error. |  |
| ` pull ` | ` array ` of (` number `) | Yes | The pull, as a unit direction. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` sealed ` | ` array ` of (` integer `) | Yes | The faces of hollows without a way out, by index, curved ones too. |  |
| ` steps ` | ` integer ` | Yes | The steps the check took. | minimum: ` 0 `; format: ` "uint64" ` |
| ` unchecked ` | ` array ` of ([` UncheckedFace `](#output-json-schema-type-uncheckedface)) | Yes | The faces, or parts of faces, that could not be judged. |  |
| ` undercuts ` | ` array ` of ([` UndercutFace `](#output-json-schema-type-undercutface)) | Yes | The faces with an area that can't come free. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` possible_undercuts `

- ` Array item ` — [` UndercutFace `](#output-json-schema-type-undercutface)

### Structure: ` pull `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` sealed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` unchecked `

- ` Array item ` — [` UncheckedFace `](#output-json-schema-type-uncheckedface)

### Structure: ` undercuts `

- ` Array item ` — [` UndercutFace `](#output-json-schema-type-undercutface)

### Referenced types

#### Output JSON Schema type UncheckedFace

` object `

A face, or part of one, that could not be judged.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number \| null ` | Yes | The area not judged in mm², \`null\` when the face's area isn't known. | format: ` "double" ` |
| ` face ` | ` integer ` | Yes | The face's index, as in \`model.faces\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | [` UncheckedReason `](#output-json-schema-type-uncheckedreason) | Yes | Why. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UncheckedReason

` "curved_face" ` \| ` "unreadable" ` \| ` "not_covered" ` \| ` "behind_unchecked" ` \| ` "work_limit" `

Why a face, or part of one, could not be judged.

- ` oneOf 1 ` — ` "curved_face" `: It is neither flat nor a round cylinder. One in a hollow without a way out is listed under \`sealed\` instead.
- ` oneOf 2 ` — ` "unreadable" `: The face or one of its edges can't be read, or its outline has a gap.
- ` oneOf 3 ` — ` "not_covered" `: Its outline doesn't match its surface or its area.
- ` oneOf 4 ` — ` "behind_unchecked" `: A face that is itself unchecked may block it.
- ` oneOf 5 ` — ` "work_limit" `: The limit on the work ran out first.

#### Output JSON Schema type UndercutAreas

` object `

The areas of the whole body in mm², by group. A face whose area isn't known is in none.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approximate ` | ` boolean ` | Yes | Whether any of these areas is approximate. |  |
| ` possible_undercut ` | ` number ` | Yes | An undercut no larger than the method's own error: it may be real or not. | format: ` "double" ` |
| ` sealed ` | ` number ` | Yes | Lies in a hollow without a way out. | format: ` "double" ` |
| ` side_a ` | ` number ` | Yes | Comes free along the pull. | format: ` "double" ` |
| ` side_b ` | ` number ` | Yes | Comes free against the pull. | format: ` "double" ` |
| ` straight ` | ` number ` | Yes | Runs along the pull and comes free at least one way. | format: ` "double" ` |
| ` unchecked ` | ` number ` | Yes | Not known. | format: ` "double" ` |
| ` undercut ` | ` number ` | Yes | Can't come free. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UndercutFace

` object `

A face with an area that can't come free, or may not.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approximate ` | ` boolean ` | Yes | Whether the face's areas are approximate. |  |
| ` area_mm2 ` | ` number ` | Yes | The area that can't come free, in mm². | format: ` "double" ` |
| ` at ` | ` array ` of (` number `) | Yes | A point of that area, which can be used as a face pick. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` blocked_by ` | ` array ` of (` integer `) | Yes | The faces found above or below it, by index. A face may block itself. |  |
| ` error_estimate_mm2 ` | ` number \| null ` | Yes | An estimate, not a bound, of how far off \`area\_mm2\` is, in mm²: 0 when it is exact, \`null\` when it could not be worked out. | format: ` "double" ` |
| ` face ` | ` integer ` | Yes | The face's index, as in \`model.faces\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` face_area_mm2 ` | ` number ` | Yes | The whole face's area in mm². | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "UncheckedFace": {
      "description": "A face, or part of one, that could not be judged.",
      "properties": {
        "area_mm2": {
          "description": "The area not judged in mm², `null` when the face's area isn't known.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "face": {
          "description": "The face's index, as in `model.faces`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "$ref": "#/$defs/UncheckedReason",
          "description": "Why."
        }
      },
      "required": [
        "face",
        "area_mm2",
        "reason"
      ],
      "type": "object"
    },
    "UncheckedReason": {
      "description": "Why a face, or part of one, could not be judged.",
      "oneOf": [
        {
          "const": "curved_face",
          "description": "It is neither flat nor a round cylinder. One in a hollow without a way out is listed\nunder `sealed` instead.",
          "type": "string"
        },
        {
          "const": "unreadable",
          "description": "The face or one of its edges can't be read, or its outline has a gap.",
          "type": "string"
        },
        {
          "const": "not_covered",
          "description": "Its outline doesn't match its surface or its area.",
          "type": "string"
        },
        {
          "const": "behind_unchecked",
          "description": "A face that is itself unchecked may block it.",
          "type": "string"
        },
        {
          "const": "work_limit",
          "description": "The limit on the work ran out first.",
          "type": "string"
        }
      ]
    },
    "UndercutAreas": {
      "description": "The areas of the whole body in mm², by group. A face whose area isn't known is in none.",
      "properties": {
        "approximate": {
          "description": "Whether any of these areas is approximate.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "possible_undercut": {
          "description": "An undercut no larger than the method's own error: it may be real or not.",
          "format": "double",
          "type": "number"
        },
        "sealed": {
          "description": "Lies in a hollow without a way out.",
          "format": "double",
          "type": "number"
        },
        "side_a": {
          "description": "Comes free along the pull.",
          "format": "double",
          "type": "number"
        },
        "side_b": {
          "description": "Comes free against the pull.",
          "format": "double",
          "type": "number"
        },
        "straight": {
          "description": "Runs along the pull and comes free at least one way.",
          "format": "double",
          "type": "number"
        },
        "unchecked": {
          "description": "Not known.",
          "format": "double",
          "type": "number"
        },
        "undercut": {
          "description": "Can't come free.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "side_a",
        "side_b",
        "straight",
        "undercut",
        "possible_undercut",
        "sealed",
        "unchecked",
        "approximate"
      ],
      "type": "object"
    },
    "UndercutFace": {
      "description": "A face with an area that can't come free, or may not.",
      "properties": {
        "approximate": {
          "description": "Whether the face's areas are approximate.",
          "type": "boolean"
        },
        "area_mm2": {
          "description": "The area that can't come free, in mm².",
          "format": "double",
          "type": "number"
        },
        "at": {
          "description": "A point of that area, which can be used as a face pick.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "blocked_by": {
          "description": "The faces found above or below it, by index. A face may block itself.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "error_estimate_mm2": {
          "description": "An estimate, not a bound, of how far off `area_mm2` is, in mm²: 0 when it is exact,\n`null` when it could not be worked out.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "face": {
          "description": "The face's index, as in `model.faces`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "face_area_mm2": {
          "description": "The whole face's area in mm².",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "area_mm2",
        "face_area_mm2",
        "at",
        "blocked_by",
        "approximate",
        "error_estimate_mm2"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`inspect.undercuts`'s reply.",
  "properties": {
    "areas_mm2": {
      "$ref": "#/$defs/UndercutAreas",
      "description": "The areas by group."
    },
    "body": {
      "description": "The body checked.",
      "type": "string"
    },
    "clear": {
      "description": "The verdict: `complete`, and nothing undercut, possibly undercut or sealed.",
      "type": "boolean"
    },
    "complete": {
      "description": "Every face was judged and the limit was not reached.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "free_tolerance_mm": {
      "description": "\"Free\" means free down to this size, in mm. It is 0.004, and more where a tall wall\nleans a little off the pull. Beside a sharp inner corner or a round face a wider strip\nof a wall can be missed.",
      "format": "double",
      "type": "number"
    },
    "limit_reached": {
      "description": "The limit on the work ran out. `unchecked` may still be empty, when only the work on the\nerrors was left: read `complete`.",
      "type": "boolean"
    },
    "possible_undercuts": {
      "description": "The faces to look at: the area found may be a real undercut or the method's own error.",
      "items": {
        "$ref": "#/$defs/UndercutFace"
      },
      "type": "array"
    },
    "pull": {
      "description": "The pull, as a unit direction.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "sealed": {
      "description": "The faces of hollows without a way out, by index, curved ones too.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "steps": {
      "description": "The steps the check took.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "unchecked": {
      "description": "The faces, or parts of faces, that could not be judged.",
      "items": {
        "$ref": "#/$defs/UncheckedFace"
      },
      "type": "array"
    },
    "undercuts": {
      "description": "The faces with an area that can't come free.",
      "items": {
        "$ref": "#/$defs/UndercutFace"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "pull",
    "areas_mm2",
    "undercuts",
    "possible_undercuts",
    "sealed",
    "unchecked",
    "free_tolerance_mm",
    "steps",
    "limit_reached",
    "complete",
    "clear"
  ],
  "title": "Undercuts",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: name (default: the only visible solid body); pull?: [x,y,z] (default [0,0,1]; the part is pulled both ways along it); max_steps?: whole number above 0 → body, pull, areas_mm2: {side_a, side_b, straight, undercut, possible_undercut, sealed, unchecked, approximate}, undercuts: [{face (as in model.faces), area_mm2, face_area_mm2, at: [x,y,z] (picks the face), blocked_by: [faces], approximate, error_estimate_mm2}], possible_undercuts: [the same], sealed: [faces], unchecked: [{face, area_mm2 (null: not known), reason: curved_face | unreadable | not_covered | behind_unchecked | work_limit}], free_tolerance_mm, steps, limit_reached, complete, clear. Reports what no parting surface can release. A part can be free here and still lock in a mold split at a flat plane. Free means free down to `free_tolerance_mm`; it is not a proof. Beside a sharp inner corner or a round face a wider strip of a wall can be missed. A face counts as running along the pull only within 0.000001 radians, so with a pull slightly off, one side of an upright wall can be an undercut: give `pull` with all its digits. The part is free of undercuts only when `clear` is true. Look at every place in `possible_undercuts`: it may be a real undercut or the method's own error. `approximate` areas come with `error_estimate_mm2`, an estimate and not a bound. It is null when it could not be worked out. `max_steps` ends a long check early and lists the rest under `unchecked`. Use it from a script, where nobody can press Stop. The faces' own areas and boxes are read first and are not counted, so a body of many thousand faces can take some seconds whatever the limit. A cone, ball, ring or free-form face is listed under `unchecked`, and so is what it may block. In the browser, and when the check runs on the window's own thread, a long check ends early and lists the rest there too. When `limit_reached` is true `unchecked` may still be empty, because the limit can also end the work on the errors: read `complete`. A curved face in a hollow without a way out is listed under `sealed`.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.undercuts",
  "label": "Find Undercuts",
  "panel": "",
  "params": "body?: name (default: the only visible solid body); pull?: [x,y,z] (default [0,0,1]; the part is pulled both ways along it); max_steps?: whole number above 0 → body, pull, areas_mm2: {side_a, side_b, straight, undercut, possible_undercut, sealed, unchecked, approximate}, undercuts: [{face (as in model.faces), area_mm2, face_area_mm2, at: [x,y,z] (picks the face), blocked_by: [faces], approximate, error_estimate_mm2}], possible_undercuts: [the same], sealed: [faces], unchecked: [{face, area_mm2 (null: not known), reason: curved_face | unreadable | not_covered | behind_unchecked | work_limit}], free_tolerance_mm, steps, limit_reached, complete, clear. Reports what no parting surface can release. A part can be free here and still lock in a mold split at a flat plane. Free means free down to `free_tolerance_mm`; it is not a proof. Beside a sharp inner corner or a round face a wider strip of a wall can be missed. A face counts as running along the pull only within 0.000001 radians, so with a pull slightly off, one side of an upright wall can be an undercut: give `pull` with all its digits. The part is free of undercuts only when `clear` is true. Look at every place in `possible_undercuts`: it may be a real undercut or the method's own error. `approximate` areas come with `error_estimate_mm2`, an estimate and not a bound. It is null when it could not be worked out. `max_steps` ends a long check early and lists the rest under `unchecked`. Use it from a script, where nobody can press Stop. The faces' own areas and boxes are read first and are not counted, so a body of many thousand faces can take some seconds whatever the limit. A cone, ball, ring or free-form face is listed under `unchecked`, and so is what it may block. In the browser, and when the check runs on the window's own thread, a long check ends early and lists the rest there too. When `limit_reached` is true `unchecked` may still be empty, because the limit can also end the work on the errors: read `complete`. A curved face in a hollow without a way out is listed under `sealed`.",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
