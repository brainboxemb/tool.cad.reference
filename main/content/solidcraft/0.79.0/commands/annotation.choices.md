{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.choices",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.choices.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.choices.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.choices.json)

## Input JSON Schema

What \`annotation.choices\` takes: \`pick\` for what a kind of pick allows, or \`plane\` and \`controls\` for what fits the picked face, edge or dimension itself.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` characteristic ` | [` GdtCharacteristic `](#input-json-schema-type-gdtcharacteristic) | Yes |  |  |
| ` component ` | ` integer ` | No | With \`plane\`, the plane's component. | default: ` 0 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` controls ` | [` ModelControlsParam `](#input-json-schema-type-modelcontrolsparam) \| ` null ` | No | What the frame would control, as \`annotation.frame.add\` takes it. |  |
| ` datums ` | ` array ` of ([` DatumRefParam `](#input-json-schema-type-datumrefparam)) | No | The datums the frame would name, in its order (default: whichever of the component's fits). |  |
| ` pick ` | [` ModelPickKind `](#input-json-schema-type-modelpickkind) \| ` null ` | No | Needed without \`controls\`, which say it themselves. |  |
| ` plane ` | ` integer \| null ` | No | The annotation plane the frame would go on. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |


### Structure: ` controls `

- ` anyOf 1 ` — [` ModelControlsParam `](#input-json-schema-type-modelcontrolsparam)
- ` anyOf 2 ` — ` null `

### Structure: ` datums `

- ` Array item ` — [` DatumRefParam `](#input-json-schema-type-datumrefparam)

### Structure: ` pick `

- ` anyOf 1 ` — [` ModelPickKind `](#input-json-schema-type-modelpickkind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DatumRefParam

` object `

One datum compartment: its letters and an optional modifier on the datum.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` letters ` | ` string ` | Yes |  |  |
| ` material ` | [` MaterialParam `](#input-json-schema-type-materialparam) \| ` null ` | No |  | default: ` null ` |


#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionFace

` array ` of (` number `) \| ` object `

A face: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's faces as the model lists them), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type GdtCharacteristic

` string `

The geometric characteristic a frame controls; enum: ` ["straightness", "flatness", "roundness", "cylindricity", "line_profile", "surface_profile", "parallelism", "perpendicularity", "angularity", "position", "concentricity", "symmetry", "circular_runout", "total_runout"] `


#### Input JSON Schema type MaterialParam

` "none" ` \| ` "maximum" ` \| ` "least" `

A material modifier, or none.

- ` oneOf 1 ` — ` "none" `: No modifier: the standard's default.
- ` oneOf 2 ` — ` "maximum" `: Maximum material (Ⓜ).
- ` oneOf 3 ` — ` "least" `: Least material (Ⓛ).

#### Input JSON Schema type ModelControlsParam

` object ` \| ` object ` \| ` object `

What a frame controls, or what a datum feature is, on the model: \`\{face\}\` a face (the leader ends where it is picked), \`\{edge, along?\}\` an edge (the leader ends \`along\` it, 0 to 1 from its start; default its middle), or \`\{dimension\}\` a size dimension on the same plane (its constraint id).

- ` oneOf 1 ` — ` object `
    - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
- ` oneOf 2 ` — ` object `
    - ` edge ` — ` object ` (required in this object)
        - ` along ` — ` number \| null `: default: ` null `; format: ` "double" `
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 3 ` — ` object `
    - ` dimension ` — ` string ` (required in this object)

#### Input JSON Schema type ModelPickKind

` string `

What a model frame is on: a surface (a face or an edge), or a size dimension on its plane. enum: ` ["surface", "size"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DatumRefParam": {
      "additionalProperties": false,
      "description": "One datum compartment: its letters and an optional modifier on the datum.",
      "properties": {
        "letters": {
          "type": "string"
        },
        "material": {
          "anyOf": [
            {
              "$ref": "#/$defs/MaterialParam"
            },
            {
              "type": "null"
            }
          ],
          "default": null
        }
      },
      "required": [
        "letters"
      ],
      "type": "object"
    },
    "DrawingDimensionEdge": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
    },
    "DrawingDimensionFace": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
    },
    "GdtCharacteristic": {
      "description": "The geometric characteristic a frame controls",
      "enum": [
        "straightness",
        "flatness",
        "roundness",
        "cylindricity",
        "line_profile",
        "surface_profile",
        "parallelism",
        "perpendicularity",
        "angularity",
        "position",
        "concentricity",
        "symmetry",
        "circular_runout",
        "total_runout"
      ],
      "type": "string"
    },
    "MaterialParam": {
      "description": "A material modifier, or none.",
      "oneOf": [
        {
          "const": "none",
          "description": "No modifier: the standard's default.",
          "type": "string"
        },
        {
          "const": "maximum",
          "description": "Maximum material (Ⓜ).",
          "type": "string"
        },
        {
          "const": "least",
          "description": "Least material (Ⓛ).",
          "type": "string"
        }
      ]
    },
    "ModelControlsParam": {
      "description": "What a frame controls, or what a datum feature is, on the model: `{face}` a face (the leader\nends where it is picked), `{edge, along?}` an edge (the leader ends `along` it, 0 to 1 from its\nstart; default its middle), or `{dimension}` a size dimension on the same plane (its constraint\nid).",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "face": {
              "$ref": "#/$defs/DrawingDimensionFace"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "edge": {
              "additionalProperties": false,
              "properties": {
                "along": {
                  "default": null,
                  "format": "double",
                  "type": [
                    "number",
                    "null"
                  ]
                },
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                }
              },
              "required": [
                "edge"
              ],
              "type": "object"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "dimension": {
              "type": "string"
            }
          },
          "required": [
            "dimension"
          ],
          "type": "object"
        }
      ]
    },
    "ModelPickKind": {
      "description": "What a model frame is on: a surface (a face or an edge), or a size dimension on its plane.",
      "enum": [
        "surface",
        "size"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.choices` takes: `pick` for what a kind of pick allows, or `plane` and\n`controls` for what fits the picked face, edge or dimension itself.",
  "properties": {
    "characteristic": {
      "$ref": "#/$defs/GdtCharacteristic"
    },
    "component": {
      "default": 0,
      "description": "With `plane`, the plane's component.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "controls": {
      "anyOf": [
        {
          "$ref": "#/$defs/ModelControlsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the frame would control, as `annotation.frame.add` takes it."
    },
    "datums": {
      "description": "The datums the frame would name, in its order (default: whichever of the component's fits).",
      "items": {
        "$ref": "#/$defs/DatumRefParam"
      },
      "type": "array"
    },
    "pick": {
      "anyOf": [
        {
          "$ref": "#/$defs/ModelPickKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "Needed without `controls`, which say it themselves."
    },
    "plane": {
      "default": null,
      "description": "The annotation plane the frame would go on.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "characteristic"
  ],
  "title": "ChoicesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`annotation.choices\` returns: \`drawing.gdt.choices\`' reply for a component, and with \`controls\` what the pick is and which rule each unfitting choice breaks.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` characteristics ` | ` array ` of ([` ModelChoiceResult `](#output-json-schema-type-modelchoiceresult)) | Yes |  |  |
| ` letters ` | ` array ` of (` string `) | Yes |  |  |
| ` needs_datum ` | ` boolean ` | Yes |  |  |
| ` options ` | ` array ` of ([` ModelChoiceResult `](#output-json-schema-type-modelchoiceresult)) | Yes |  |  |
| ` standard ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` next_letter ` | ` string \| null ` | No |  |  |
| ` shape ` | [` ShapeWord `](#output-json-schema-type-shapeword) \| ` null ` | No | With \`controls\`: what the pick is on the exact model. |  |


### Structure: ` characteristics `

- ` Array item ` — [` ModelChoiceResult `](#output-json-schema-type-modelchoiceresult)

### Structure: ` letters `

- ` Array item ` — ` string `

### Structure: ` options `

- ` Array item ` — [` ModelChoiceResult `](#output-json-schema-type-modelchoiceresult)

### Structure: ` shape `

- ` anyOf 1 ` — [` ShapeWord `](#output-json-schema-type-shapeword)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type CheckKind

` "lost" ` \| ` "ambiguous" ` \| ` "suppressed" ` \| ` "failed" ` \| ` "unmeasurable" ` \| ` "missing_datum" ` \| ` "invalid_frame" ` \| ` "duplicate_datum" ` \| ` "other_component" ` \| ` "not_a_size" ` \| ` "turned_part" ` \| ` "shape_mismatch" ` \| ` "self_datum" ` \| ` "angle_mismatch" ` \| ` "no_datum_axis" ` \| ` "zone_shape" `

What a finding of \`annotation.check\` is about.

- ` oneOf 1 ` — ` "lost" `: What it references is gone from the model.
- ` oneOf 2 ` — ` "ambiguous" `: Its name finds several faces or edges, and none is chosen.
- ` oneOf 3 ` — ` "suppressed" `: A feature it depends on is suppressed or rolled back.
- ` oneOf 4 ` — ` "failed" `: A feature it depends on failed.
- ` oneOf 5 ` — ` "unmeasurable" `: It can't be worked out yet (for example on a placed component).
- ` oneOf 6 ` — ` "missing_datum" `: A frame names a datum letter no datum feature of its component has.
- ` oneOf 7 ` — ` "invalid_frame" `: A frame whose grammar its component's standard or its pick refuses.
- ` oneOf 8 ` — ` "duplicate_datum" `: A datum feature whose letters another of its component has too.
- ` oneOf 9 ` — ` "other_component" `: A frame or datum feature on a face or edge of a body of another component.
- ` oneOf 10 ` — ` "not_a_size" `: A frame or datum feature on a plane dimension that measures no feature of size: a location, a pitch, a length along an arc, or two faces that face the same way.
- ` oneOf 11 ` — ` "turned_part" `: A plane with dimensions that an older version put on a face of a part standing turned: they measure the face as if seen from another side.
- ` oneOf 12 ` — ` "shape_mismatch" `: A form tolerance on a shape it is not the form of, such as flatness on a hole's wall.
- ` oneOf 13 ` — ` "self_datum" `: A frame that names its own feature as a datum.
- ` oneOf 14 ` — ` "angle_mismatch" `: Parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its feature.
- ` oneOf 15 ` — ` "no_datum_axis" `: A runout with no datum that gives an axis.
- ` oneOf 16 ` — ` "zone_shape" `: A diameter zone on a feature with no axis.

#### Output JSON Schema type ModelChoiceResult

` object `

One choice: open, or why not.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` rule ` | [` CheckKind `](#output-json-schema-type-checkkind) \| ` null ` | No | With \`controls\`: the rule it doesn't fit the pick by, as \`annotation.check\` names it. A \`why\_not\` without a rule is the grammar's: a frame like that is refused. One with a rule is still accepted. |  |
| ` unchecked ` | ` string \| null ` | No | With \`controls\`: why it can't be told whether it fits. It stays open. |  |
| ` why_not ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type ShapeWord

` string ` \| ` "freeform_face" ` \| ` "round_edge" ` \| ` "diameter" ` \| ` "width" ` \| ` "unknown" `

What a picked face, edge or dimension is on the exact model.

- ` oneOf 1 ` — ` string `: enum: ` ["flat_face", "cylinder_face", "cone_face", "sphere_face", "torus_face", "straight_edge"] `
- ` oneOf 2 ` — ` "freeform_face" `: A face held as a spline surface that isn't flat.
- ` oneOf 3 ` — ` "round_edge" `: A circle or an arc.
- ` oneOf 4 ` — ` "diameter" `: A diameter or radius dimension.
- ` oneOf 5 ` — ` "width" `: A dimension between two flat faces.
- ` oneOf 6 ` — ` "unknown" `: The model doesn't say.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckKind": {
      "description": "What a finding of `annotation.check` is about.",
      "oneOf": [
        {
          "const": "lost",
          "description": "What it references is gone from the model.",
          "type": "string"
        },
        {
          "const": "ambiguous",
          "description": "Its name finds several faces or edges, and none is chosen.",
          "type": "string"
        },
        {
          "const": "suppressed",
          "description": "A feature it depends on is suppressed or rolled back.",
          "type": "string"
        },
        {
          "const": "failed",
          "description": "A feature it depends on failed.",
          "type": "string"
        },
        {
          "const": "unmeasurable",
          "description": "It can't be worked out yet (for example on a placed component).",
          "type": "string"
        },
        {
          "const": "missing_datum",
          "description": "A frame names a datum letter no datum feature of its component has.",
          "type": "string"
        },
        {
          "const": "invalid_frame",
          "description": "A frame whose grammar its component's standard or its pick refuses.",
          "type": "string"
        },
        {
          "const": "duplicate_datum",
          "description": "A datum feature whose letters another of its component has too.",
          "type": "string"
        },
        {
          "const": "other_component",
          "description": "A frame or datum feature on a face or edge of a body of another component.",
          "type": "string"
        },
        {
          "const": "not_a_size",
          "description": "A frame or datum feature on a plane dimension that measures no feature of size: a\nlocation, a pitch, a length along an arc, or two faces that face the same way.",
          "type": "string"
        },
        {
          "const": "turned_part",
          "description": "A plane with dimensions that an older version put on a face of a part standing turned: they measure\nthe face as if seen from another side.",
          "type": "string"
        },
        {
          "const": "shape_mismatch",
          "description": "A form tolerance on a shape it is not the form of, such as flatness on a hole's wall.",
          "type": "string"
        },
        {
          "const": "self_datum",
          "description": "A frame that names its own feature as a datum.",
          "type": "string"
        },
        {
          "const": "angle_mismatch",
          "description": "Parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its\nfeature.",
          "type": "string"
        },
        {
          "const": "no_datum_axis",
          "description": "A runout with no datum that gives an axis.",
          "type": "string"
        },
        {
          "const": "zone_shape",
          "description": "A diameter zone on a feature with no axis.",
          "type": "string"
        }
      ]
    },
    "ModelChoiceResult": {
      "description": "One choice: open, or why not.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "rule": {
          "anyOf": [
            {
              "$ref": "#/$defs/CheckKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `controls`: the rule it doesn't fit the pick by, as `annotation.check` names it. A\n`why_not` without a rule is the grammar's: a frame like that is refused. One with a rule is\nstill accepted."
        },
        "unchecked": {
          "description": "With `controls`: why it can't be told whether it fits. It stays open.",
          "type": [
            "string",
            "null"
          ]
        },
        "why_not": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    },
    "ShapeWord": {
      "description": "What a picked face, edge or dimension is on the exact model.",
      "oneOf": [
        {
          "enum": [
            "flat_face",
            "cylinder_face",
            "cone_face",
            "sphere_face",
            "torus_face",
            "straight_edge"
          ],
          "type": "string"
        },
        {
          "const": "freeform_face",
          "description": "A face held as a spline surface that isn't flat.",
          "type": "string"
        },
        {
          "const": "round_edge",
          "description": "A circle or an arc.",
          "type": "string"
        },
        {
          "const": "diameter",
          "description": "A diameter or radius dimension.",
          "type": "string"
        },
        {
          "const": "width",
          "description": "A dimension between two flat faces.",
          "type": "string"
        },
        {
          "const": "unknown",
          "description": "The model doesn't say.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.choices` returns: `drawing.gdt.choices`' reply for a component, and with\n`controls` what the pick is and which rule each unfitting choice breaks.",
  "properties": {
    "characteristics": {
      "items": {
        "$ref": "#/$defs/ModelChoiceResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "letters": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "needs_datum": {
      "type": "boolean"
    },
    "next_letter": {
      "type": [
        "string",
        "null"
      ]
    },
    "options": {
      "items": {
        "$ref": "#/$defs/ModelChoiceResult"
      },
      "type": "array"
    },
    "shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/ShapeWord"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `controls`: what the pick is on the exact model."
    },
    "standard": {
      "type": "string"
    }
  },
  "required": [
    "standard",
    "characteristics",
    "options",
    "needs_datum",
    "letters"
  ],
  "title": "ChoicesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id; pick: surface (a face or an edge) | size (a size dimension); characteristic → as drawing.gdt.choices: the component's standard, each characteristic with why_not, the options with why_not, needs_datum, the component's datum letters and the next free one. Or, in place of pick, plane: id; controls (as annotation.frame.add); datums?: [{letters}], in the frame's order (default: whichever of the component's fits) → the same for the picked face, edge or dimension itself, read off the exact model: shape (flat_face|cylinder_face|cone_face|sphere_face|torus_face|freeform_face|straight_edge|round_edge|diameter|width|unknown), and on a choice that doesn't fit it why_not and rule (shape_mismatch|self_datum|angle_mismatch|no_datum_axis|zone_shape, as annotation.check names them), or unchecked: why that can't be told. annotation.frame.add still accepts a choice a rule objects to; it refuses only a why_not without a rule. Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.choices",
  "label": "Annotation Choices",
  "panel": "",
  "params": "component?: id; pick: surface (a face or an edge) | size (a size dimension); characteristic → as drawing.gdt.choices: the component's standard, each characteristic with why_not, the options with why_not, needs_datum, the component's datum letters and the next free one. Or, in place of pick, plane: id; controls (as annotation.frame.add); datums?: [{letters}], in the frame's order (default: whichever of the component's fits) → the same for the picked face, edge or dimension itself, read off the exact model: shape (flat_face|cylinder_face|cone_face|sphere_face|torus_face|freeform_face|straight_edge|round_edge|diameter|width|unknown), and on a choice that doesn't fit it why_not and rule (shape_mismatch|self_datum|angle_mismatch|no_datum_axis|zone_shape, as annotation.check names them), or unchecked: why that can't be told. annotation.frame.add still accepts a choice a rule objects to; it refuses only a why_not without a rule. Read-only.",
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
| 0.79.0 (current) | unchanged | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
