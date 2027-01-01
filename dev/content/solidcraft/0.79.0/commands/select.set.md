{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "select.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/select.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/select.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/select.set.json)

## Input JSON Schema

Make what is selected the given items, or add them to it. Nothing changes when an item is refused. A body, face or edge must exist in the design; a body or occurrence that isn't there is refused. At most 10,000 items. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Add to the current selection instead of replacing it. Items already selected are not added twice. Default: false. | default: ` null ` |
| ` items ` | ` array \| null ` | No | What to select. Default: none (the selection is cleared, or left as it is with \`add\`). A face or edge may give just an \`index\` or just a \`point\`; the engine fills in the other. |  |


### Structure: ` items `

- ` Array item ` — [` SelectItem `](#input-json-schema-type-selectitem)

### Referenced types

#### Input JSON Schema type SelectItem

` object ` \| ` object ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

What to select, by \`type\`. Keys a type doesn't read are ignored. A face or edge needs \`body\` and an \`index\` or a \`point\` (both are accepted); the engine finds the other.

- ` anyOf 1 ` — ` object `: A body, by name.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "body" ` (required in this object)
- ` anyOf 2 ` — ` object `: A named joint origin, by its exact name.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "joint_origin" ` (required in this object)
- ` anyOf 3 ` — ` not specified ` \| ` not specified `: A face of a body, by index or by a point on it (world mm, within Measure's pick tolerance).
    - ` body ` — ` string ` (required in this object)
    - ` index ` — ` integer `: minimum: ` 0 `
    - ` point ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` type ` — ` "face" ` (required in this object)
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
- ` anyOf 4 ` — ` not specified ` \| ` not specified `: An edge of a body, by index or by a point on it (world mm, within Measure's pick tolerance).
    - ` body ` — ` string ` (required in this object)
    - ` index ` — ` integer `: minimum: ` 0 `
    - ` point ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` type ` — ` "edge" ` (required in this object)
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
- ` anyOf 5 ` — ` object `: A vertex of a body, at a point.
    - ` body ` — ` string ` (required in this object)
    - ` point ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` type ` — ` "vertex" ` (required in this object)
- ` anyOf 6 ` — ` object `: The cut face of a body that a Section Analysis on show has at a point (world mm, on the plane): \`plane\` is the section plane's id. Not a face of the body: commands that change faces don't take it.
    - ` body ` — ` string ` (required in this object)
    - ` plane ` — ` integer ` (required in this object): minimum: ` 1 `
    - ` point ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` type ` — ` "cut_face" ` (required in this object)
- ` anyOf 7 ` — ` object `: An edge around such a cut face, by a point on it: for measuring, not an edge of the body.
    - ` body ` — ` string ` (required in this object)
    - ` plane ` — ` integer ` (required in this object): minimum: ` 1 `
    - ` point ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` type ` — ` "cut_edge" ` (required in this object)
- ` anyOf 8 ` — ` object `: A corner of such a cut face, at a point: for measuring, not a vertex of the body.
    - ` body ` — ` string ` (required in this object)
    - ` plane ` — ` integer ` (required in this object): minimum: ` 1 `
    - ` point ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` type ` — ` "cut_vertex" ` (required in this object)
- ` anyOf 9 ` — ` object `: A placed component, by its path of occurrence ids.
    - ` path ` — ` array ` of (` integer `) (required in this object)
        - ` Array item ` — ` integer `: minimum: ` 0 `
    - ` type ` — ` "occurrence" ` (required in this object)
- ` anyOf 10 ` — ` object `: A timeline feature, by id.
    - ` id ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` type ` — ` "feature" ` (required in this object)
- ` anyOf 11 ` — ` object `: A curve of the active sketch, by id; \`sketch\` names the sketch it is in.
    - ` id ` — ` string ` (required in this object)
    - ` sketch ` — ` integer \| null `: minimum: ` 0 `
    - ` type ` — ` "sketch_curve" ` (required in this object)
- ` anyOf 12 ` — ` object `: A point of the active sketch, by id; \`sketch\` names the sketch it is in.
    - ` id ` — ` string ` (required in this object)
    - ` sketch ` — ` integer \| null `: minimum: ` 0 `
    - ` type ` — ` "sketch_point" ` (required in this object)
- ` anyOf 13 ` — ` object `: The midpoint of a line of the active sketch, by id.
    - ` id ` — ` string ` (required in this object)
    - ` type ` — ` "sketch_midpoint" ` (required in this object)
- ` anyOf 14 ` — ` object `: A curve of another sketch.
    - ` id ` — ` string ` (required in this object)
    - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` type ` — ` "external_sketch_curve" ` (required in this object)
- ` anyOf 15 ` — ` object `: A point of another sketch.
    - ` id ` — ` string ` (required in this object)
    - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` type ` — ` "external_sketch_point" ` (required in this object)
- ` anyOf 16 ` — ` object `: A constraint or dimension of the active sketch, by id.
    - ` id ` — ` string ` (required in this object)
    - ` type ` — ` "sketch_constraint" ` (required in this object)
- ` anyOf 17 ` — ` object `: A closed profile of a sketch, by sketch id and index.
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` type ` — ` "profile" ` (required in this object)
- ` anyOf 18 ` — ` object `: An origin plane (XY, XZ, YZ) or a construction plane, by name.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "plane" ` (required in this object)
- ` anyOf 19 ` — ` object `: A construction point, by feature name.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "construction_point" ` (required in this object)
- ` anyOf 20 ` — ` object `: An origin axis (X, Y, Z) or a construction axis, by name.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "axis" ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SelectItem": {
      "anyOf": [
        {
          "description": "A body, by name.",
          "properties": {
            "name": {
              "type": "string"
            },
            "type": {
              "const": "body"
            }
          },
          "required": [
            "type",
            "name"
          ],
          "type": "object"
        },
        {
          "description": "A named joint origin, by its exact name.",
          "properties": {
            "name": {
              "type": "string"
            },
            "type": {
              "const": "joint_origin"
            }
          },
          "required": [
            "type",
            "name"
          ],
          "type": "object"
        },
        {
          "anyOf": [
            {
              "required": [
                "index"
              ]
            },
            {
              "required": [
                "point"
              ]
            }
          ],
          "description": "A face of a body, by index or by a point on it (world mm, within Measure's pick tolerance).",
          "properties": {
            "body": {
              "type": "string"
            },
            "index": {
              "minimum": 0,
              "type": "integer"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "face"
            }
          },
          "required": [
            "type",
            "body"
          ],
          "type": "object"
        },
        {
          "anyOf": [
            {
              "required": [
                "index"
              ]
            },
            {
              "required": [
                "point"
              ]
            }
          ],
          "description": "An edge of a body, by index or by a point on it (world mm, within Measure's pick tolerance).",
          "properties": {
            "body": {
              "type": "string"
            },
            "index": {
              "minimum": 0,
              "type": "integer"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "edge"
            }
          },
          "required": [
            "type",
            "body"
          ],
          "type": "object"
        },
        {
          "description": "A vertex of a body, at a point.",
          "properties": {
            "body": {
              "type": "string"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "vertex"
            }
          },
          "required": [
            "type",
            "body",
            "point"
          ],
          "type": "object"
        },
        {
          "description": "The cut face of a body that a Section Analysis on show has at a point (world mm, on the plane): `plane` is the section plane's id. Not a face of the body: commands that change faces don't take it.",
          "properties": {
            "body": {
              "type": "string"
            },
            "plane": {
              "minimum": 1,
              "type": "integer"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "cut_face"
            }
          },
          "required": [
            "type",
            "body",
            "plane",
            "point"
          ],
          "type": "object"
        },
        {
          "description": "An edge around such a cut face, by a point on it: for measuring, not an edge of the body.",
          "properties": {
            "body": {
              "type": "string"
            },
            "plane": {
              "minimum": 1,
              "type": "integer"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "cut_edge"
            }
          },
          "required": [
            "type",
            "body",
            "plane",
            "point"
          ],
          "type": "object"
        },
        {
          "description": "A corner of such a cut face, at a point: for measuring, not a vertex of the body.",
          "properties": {
            "body": {
              "type": "string"
            },
            "plane": {
              "minimum": 1,
              "type": "integer"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "cut_vertex"
            }
          },
          "required": [
            "type",
            "body",
            "plane",
            "point"
          ],
          "type": "object"
        },
        {
          "description": "A placed component, by its path of occurrence ids.",
          "properties": {
            "path": {
              "items": {
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "type": {
              "const": "occurrence"
            }
          },
          "required": [
            "type",
            "path"
          ],
          "type": "object"
        },
        {
          "description": "A timeline feature, by id.",
          "properties": {
            "id": {
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "feature"
            }
          },
          "required": [
            "type",
            "id"
          ],
          "type": "object"
        },
        {
          "description": "A curve of the active sketch, by id; `sketch` names the sketch it is in.",
          "properties": {
            "id": {
              "type": "string"
            },
            "sketch": {
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "type": {
              "const": "sketch_curve"
            }
          },
          "required": [
            "type",
            "id"
          ],
          "type": "object"
        },
        {
          "description": "A point of the active sketch, by id; `sketch` names the sketch it is in.",
          "properties": {
            "id": {
              "type": "string"
            },
            "sketch": {
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "type": {
              "const": "sketch_point"
            }
          },
          "required": [
            "type",
            "id"
          ],
          "type": "object"
        },
        {
          "description": "The midpoint of a line of the active sketch, by id.",
          "properties": {
            "id": {
              "type": "string"
            },
            "type": {
              "const": "sketch_midpoint"
            }
          },
          "required": [
            "type",
            "id"
          ],
          "type": "object"
        },
        {
          "description": "A curve of another sketch.",
          "properties": {
            "id": {
              "type": "string"
            },
            "sketch": {
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "external_sketch_curve"
            }
          },
          "required": [
            "type",
            "sketch",
            "id"
          ],
          "type": "object"
        },
        {
          "description": "A point of another sketch.",
          "properties": {
            "id": {
              "type": "string"
            },
            "sketch": {
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "external_sketch_point"
            }
          },
          "required": [
            "type",
            "sketch",
            "id"
          ],
          "type": "object"
        },
        {
          "description": "A constraint or dimension of the active sketch, by id.",
          "properties": {
            "id": {
              "type": "string"
            },
            "type": {
              "const": "sketch_constraint"
            }
          },
          "required": [
            "type",
            "id"
          ],
          "type": "object"
        },
        {
          "description": "A closed profile of a sketch, by sketch id and index.",
          "properties": {
            "index": {
              "minimum": 0,
              "type": "integer"
            },
            "sketch": {
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "profile"
            }
          },
          "required": [
            "type",
            "sketch",
            "index"
          ],
          "type": "object"
        },
        {
          "description": "An origin plane (XY, XZ, YZ) or a construction plane, by name.",
          "properties": {
            "name": {
              "type": "string"
            },
            "type": {
              "const": "plane"
            }
          },
          "required": [
            "type",
            "name"
          ],
          "type": "object"
        },
        {
          "description": "A construction point, by feature name.",
          "properties": {
            "name": {
              "type": "string"
            },
            "type": {
              "const": "construction_point"
            }
          },
          "required": [
            "type",
            "name"
          ],
          "type": "object"
        },
        {
          "description": "An origin axis (X, Y, Z) or a construction axis, by name.",
          "properties": {
            "name": {
              "type": "string"
            },
            "type": {
              "const": "axis"
            }
          },
          "required": [
            "type",
            "name"
          ],
          "type": "object"
        }
      ],
      "description": "What to select, by `type`. Keys a type doesn't read are ignored. A face or edge needs `body` and an `index` or a `point` (both are accepted); the engine finds the other."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make what is selected the given items, or add them to it. Nothing changes when an item is\nrefused. A body, face or edge must exist in the design; a body or occurrence that isn't there\nis refused. At most 10,000 items. Not an undo step.",
  "properties": {
    "add": {
      "default": null,
      "description": "Add to the current selection instead of replacing it. Items already selected are not\nadded twice. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "items": {
      "description": "What to select. Default: none (the selection is cleared, or left as it is with `add`).\nA face or edge may give just an `index` or just a `point`; the engine fills in the other.",
      "items": {
        "$ref": "#/$defs/SelectItem"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "SelectSetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.set` returns.",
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
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SelectSetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
items: [{type: body|edge|face|feature|sketch_curve|sketch_point|profile, …} or {type: joint_origin, name} or {type: cut_face|cut_edge|cut_vertex, body, plane: id of a plane of the section on show, point} or {type: drawing, drawing, object: ids of the drawing open and of a selectable object (including a placed image or a revision tag) of it}], add?: bool; face/edge: body plus point [x,y,z] in world mm or index (both also accepted); a point uses Measure's pick tolerance, an index supplies a point on the item; invalid partial picks leave the selection unchanged
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.set",
  "label": "Select",
  "panel": "",
  "params": "items: [{type: body|edge|face|feature|sketch_curve|sketch_point|profile, …} or {type: joint_origin, name} or {type: cut_face|cut_edge|cut_vertex, body, plane: id of a plane of the section on show, point} or {type: drawing, drawing, object: ids of the drawing open and of a selectable object (including a placed image or a revision tag) of it}], add?: bool; face/edge: body plus point [x,y,z] in world mm or index (both also accepted); a point uses Measure's pick tolerance, an index supplies a point on the item; invalid partial picks leave the selection unchanged",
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
| 0.77.0 | metadata changed | input: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
