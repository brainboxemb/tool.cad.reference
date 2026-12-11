{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "weld.create",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/weld.create.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/weld.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/weld.create.json)

## Input JSON Schema

Save one weld graphic, without adding timeline features or bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` weld_type ` | ` string ` | Yes | Type id: fillet, butt, edge, plug, spot, seam, stud, surfacing or tack. |  |
| ` add_fillet ` | ` boolean \| null ` | No | Add a fillet to the butt weld. Default: false. |  |
| ` all_around ` | ` boolean \| null ` | No | all around. Default: false. | default: ` null ` |
| ` blend_toes ` | ` boolean \| null ` | No | blend toes. Default: false. | default: ` null ` |
| ` both_sides ` | ` boolean \| null ` | No | both sides. Default: false. | default: ` null ` |
| ` density ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Material density in kg/m³, as a number or unitless expression. Omitted: no mass. |  |
| ` different_halves ` | ` boolean \| null ` | No | different halves. Default: false. | default: ` null ` |
| ` ends ` | ` string \| null ` | No | End treatment: square (default), tapered or rounded. | default: ` null ` |
| ` face ` | ` string \| null ` | No | Face: flat, convex or concave. Default: flat for butt/plug, convex otherwise. | default: ` null ` |
| ` field_weld ` | ` boolean \| null ` | No | field weld. Default: false. | default: ` null ` |
| ` filler ` | ` string \| null ` | No | Filler metal designation, one line of at most 128 bytes. | default: ` null ` |
| ` groove ` | ` string \| null ` | No | Butt groove: square, v (default), bevel, u, j, y, hy, x or k. |  |
| ` merge_crossing ` | ` boolean \| null ` | No | merge crossing. Default: true. | default: ` null ` |
| ` ndt ` | [` WeldNdtParams `](#input-json-schema-type-weldndtparams) \| ` null ` | No | Non-destructive testing: methods VT, PT, MT, UT, RT with their extent in per cent, and a note. |  |
| ` nugget_depth ` | ` number \| null ` | No | A seam weld's nugget depth: the fraction, over 0 and under 1, of each sheet it reaches into. Omitted: half. Drawn when spot\_look is ball (the nugget alone) or marks\_ball. | default: ` null `; format: ` "double" ` |
| ` overlap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Optional overlap (mm); omitted follows h. |  |
| ` passes_shown ` | ` boolean \| null ` | No | passes shown. Default: false. | default: ` null ` |
| ` penetration ` | ` string \| null ` | No | Butt penetration: full (default, no s) or partial (requires s). |  |
| ` penetration_shown ` | ` boolean \| null ` | No | penetration shown. Default: false. | default: ` null ` |
| ` picks ` | ` object \| null ` | No | Pick groups: line, groove, point, hole, ring, area or backing (the face of a butt weld's backing strip, with a backing root). Default: empty. |  |
| ` position ` | ` string \| null ` | No | ISO 6947 main welding position: PA, PB, PC, PD, PE, PF, PG, PH, PJ or PK. | default: ` null ` |
| ` process ` | ` string \| null ` | No | Optional ISO 4063 process: 1-3 digits ("135", group "13"), an optional variant ("131-D"), several joined by + for a hybrid ("522+15"). | default: ` null ` |
| ` quality ` | ` string \| null ` | No | Quality level: ISO 5817, ISO 10042, ISO 13919-1 or ISO 13919-2, then -B, -C or -D, e.g. "ISO 5817-C". | default: ` null ` |
| ` reference_plane ` | ` string \| null ` | No | Reference plane: sketch. | default: ` null ` |
| ` root ` | ` string \| null ` | No | Butt root: as\_welded (default), melt\_through, backing\_run, backing\_permanent (backing strip left in place, ISO 2553 M) or backing\_removable (taken off after welding, MR). |  |
| ` root_gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Optional root gap in mm (zero is allowed). |  |
| ` sharp_mitre ` | ` boolean \| null ` | No | sharp mitre. Default: false. | default: ` null ` |
| ` sheet_picked ` | ` boolean \| null ` | No | sheet picked. Default: false. | default: ` null ` |
| ` side ` | ` string \| null ` | No | Semantic side: arrow (default) or other. | default: ` null ` |
| ` size ` | ` object \| null ` | No | Type-specific positive sizes: a,z,z1,z2,h,s,d,w,t,l,e (length expressions), n (unitless positive integer). |  |
| ` size_by_leg ` | ` boolean \| null ` | No | size by leg. Default: false. | default: ` null ` |
| ` spans ` | [` WeldSpansParams `](#input-json-schema-type-weldspansparams) \| ` null ` | No | Optional intermittent elements: count, length\_mm and pitch\_mm. |  |
| ` spot_look ` | ` string \| null ` | No | Spot appearance: marks, ball, marks\_ball, marks\_pin, pin or dent. | default: ` null ` |
| ` staggered ` | ` boolean \| null ` | No | staggered. Default: false. | default: ` null ` |
| ` symbol ` | [` SymbolSchema `](#input-json-schema-type-symbolschema) \| ` null ` | No | Welding symbol built from the settings; validated using the geometry record's rules. | default: ` null ` |
| ` symbol_standard ` | ` string \| null ` | No | Symbol convention: iso2553\_2019\_a (default), iso2553\_2019\_b or aws\_a2\_4\_2020. |  |
| ` tack_mode ` | ` string \| null ` | No | Tack placement: pitch (default), count or points. Size n is a positive integer. |  |
| ` tail_text ` | ` string \| null ` | No | Free text for the symbol's tail, one line of at most 256 bytes. | default: ` null ` |
| ` tangent_chain ` | ` boolean \| null ` | No | tangent chain. Default: false. | default: ` null ` |
| ` treatment ` | [` WeldTreatmentParams `](#input-json-schema-type-weldtreatmentparams) \| ` null ` | No | Pre-heat, post-weld heat treatment and low hydrogen, as the WPS or drawing gives them. |  |
| ` wps ` | ` string \| null ` | No | Welding procedure specification reference, one line of at most 64 bytes. | default: ` null ` |
| ` wrap_corners ` | ` boolean \| null ` | No | wrap corners (an edge weld's cap round its path's corners, not following the material). Default: false. | default: ` null ` |


### Structure: ` density `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` ndt `

- ` anyOf 1 ` — [` WeldNdtParams `](#input-json-schema-type-weldndtparams)
- ` anyOf 2 ` — ` null `

### Structure: ` overlap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` root_gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` spans `

- ` anyOf 1 ` — [` WeldSpansParams `](#input-json-schema-type-weldspansparams)
- ` anyOf 2 ` — ` null `

### Structure: ` symbol `

- ` anyOf 1 ` — [` SymbolSchema `](#input-json-schema-type-symbolschema)
- ` anyOf 2 ` — ` null `

### Structure: ` treatment `

- ` anyOf 1 ` — [` WeldTreatmentParams `](#input-json-schema-type-weldtreatmentparams)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Contour

` string `

enum: ` ["flush", "convex", "concave"] `


#### Input JSON Schema type Intermittent

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` pitch_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` count ` | ` integer \| null ` | No |  | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SymbolKind

` string `

enum: ` ["fillet", "square_butt", "single_v_butt"] `


#### Input JSON Schema type SymbolSchema

` object `

Optional manufacturing symbol, independent of bead geometry.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all_round ` | ` boolean ` | Yes |  |  |
| ` field ` | ` boolean ` | Yes |  |  |
| ` arrow_side ` | [` SymbolSide `](#input-json-schema-type-symbolside) \| ` null ` | No |  |  |
| ` other_side ` | [` SymbolSide `](#input-json-schema-type-symbolside) \| ` null ` | No |  |  |
| ` tail ` | ` string \| null ` | No |  |  |


#### Input JSON Schema type SymbolSide

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` SymbolKind `](#input-json-schema-type-symbolkind) | Yes |  |  |
| ` contour ` | [` Contour `](#input-json-schema-type-contour) \| ` null ` | No |  |  |
| ` intermittent ` | [` Intermittent `](#input-json-schema-type-intermittent) \| ` null ` | No |  |  |
| ` length_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` size ` | [` SymbolSize `](#input-json-schema-type-symbolsize) \| ` null ` | No |  |  |


#### Input JSON Schema type SymbolSize

` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` kind ` — ` "leg" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 2 ` — ` object `
    - ` kind ` — ` "throat" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 3 ` — ` object `
    - ` kind ` — ` "deep_penetration_throat" ` (required in this object)
    - ` mm ` — ` object ` (required in this object)
        - ` nominal_mm ` — ` number ` (required in this object): format: ` "double" `
        - ` total_mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 4 ` — ` object `
    - ` kind ` — ` "butt_penetration" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `

#### Input JSON Schema type WeldNdtParams

` object `

Non-destructive testing of one weld.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` methods ` | ` object ` | No | Method (VT, PT, MT, UT, RT) -\> extent in per cent of the weld, above 0 and at most 100. | default: ` {} ` |
| ` note ` | ` string \| null ` | No | One plain line of at most 256 bytes. | default: ` null ` |


#### Input JSON Schema type WeldPickParams

` object `

A fixed point, or an edge/face with a body name and exact topology index.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | Model body name for an edge or face. A body/index pair alone means a face in groove/area/backing groups, otherwise an edge. | default: ` null ` |
| ` edge ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Point on the edge in mm; requires body and index. |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Point on the face in mm; requires body and index. |  |
| ` index ` | ` integer \| null ` | No | Zero-based exact edge/face index. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Fixed point in mm; cannot have body/index or edge/face. |  |
| ` source ` | [` WeldPickSource `](#input-json-schema-type-weldpicksource) \| ` null ` | No | On a spot weld's fixed point: the id it has in the system it came from, kept with the point. |  |


#### Input JSON Schema type WeldPickSource

` object `

Where a spot weld's point came from. The id is used once in its system, and once among the points with no system; a weld that repeats one is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The point's id there: 1 to 256 bytes of text. |  |
| ` system ` | ` string \| null ` | No | The originating program or data set, as the user names it; never a file's path. | default: ` null ` |


#### Input JSON Schema type WeldSpansParams

` object `

Intermittent elements; dimensions accept length expressions in mm.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` length_mm ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |
| ` pitch_mm ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes |  |  |


#### Input JSON Schema type WeldTreatmentParams

` object `

A weld's treatment; at least one field set.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` low_hydrogen ` | ` boolean ` | No | Low-hydrogen consumables and practice required. | default: ` false ` |
| ` preheat ` | ` string \| null ` | No | Pre-heat, one plain line of at most 64 bytes, e.g. "min 100 °C". | default: ` null ` |
| ` pwht ` | ` string \| null ` | No | Post-weld heat treatment, one plain line of at most 128 bytes. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Contour": {
      "enum": [
        "flush",
        "convex",
        "concave"
      ],
      "type": "string"
    },
    "Intermittent": {
      "additionalProperties": false,
      "properties": {
        "count": {
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "pitch_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "pitch_mm"
      ],
      "type": "object"
    },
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
    "NumberExpr": {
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
      "description": "A number with no unit, or an expression such as \"k / 2\"."
    },
    "Point3": {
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
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "SymbolKind": {
      "enum": [
        "fillet",
        "square_butt",
        "single_v_butt"
      ],
      "type": "string"
    },
    "SymbolSchema": {
      "additionalProperties": false,
      "description": "Optional manufacturing symbol, independent of bead geometry.",
      "properties": {
        "all_round": {
          "type": "boolean"
        },
        "arrow_side": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "field": {
          "type": "boolean"
        },
        "other_side": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "tail": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "all_round",
        "field"
      ],
      "type": "object"
    },
    "SymbolSide": {
      "additionalProperties": false,
      "properties": {
        "contour": {
          "anyOf": [
            {
              "$ref": "#/$defs/Contour"
            },
            {
              "type": "null"
            }
          ]
        },
        "intermittent": {
          "anyOf": [
            {
              "$ref": "#/$defs/Intermittent"
            },
            {
              "type": "null"
            }
          ]
        },
        "kind": {
          "$ref": "#/$defs/SymbolKind"
        },
        "length_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "size": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSize"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    "SymbolSize": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "leg",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "throat",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "deep_penetration_throat",
              "type": "string"
            },
            "mm": {
              "additionalProperties": false,
              "properties": {
                "nominal_mm": {
                  "format": "double",
                  "type": "number"
                },
                "total_mm": {
                  "format": "double",
                  "type": "number"
                }
              },
              "required": [
                "total_mm",
                "nominal_mm"
              ],
              "type": "object"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "butt_penetration",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        }
      ]
    },
    "WeldNdtParams": {
      "additionalProperties": false,
      "description": "Non-destructive testing of one weld.",
      "properties": {
        "methods": {
          "additionalProperties": {
            "format": "double",
            "type": "number"
          },
          "default": {},
          "description": "Method (VT, PT, MT, UT, RT) -> extent in per cent of the weld, above 0 and at most 100.",
          "type": "object"
        },
        "note": {
          "default": null,
          "description": "One plain line of at most 256 bytes.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "WeldPickParams": {
      "additionalProperties": false,
      "description": "A fixed point, or an edge/face with a body name and exact topology index.",
      "properties": {
        "body": {
          "default": null,
          "description": "Model body name for an edge or face. A body/index pair alone means a face in groove/area/backing groups, otherwise an edge.",
          "type": [
            "string",
            "null"
          ]
        },
        "edge": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Point on the edge in mm; requires body and index."
        },
        "face": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Point on the face in mm; requires body and index."
        },
        "index": {
          "default": null,
          "description": "Zero-based exact edge/face index.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "point": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "Fixed point in mm; cannot have body/index or edge/face."
        },
        "source": {
          "anyOf": [
            {
              "$ref": "#/$defs/WeldPickSource"
            },
            {
              "type": "null"
            }
          ],
          "description": "On a spot weld's fixed point: the id it has in the system it came from, kept with the point."
        }
      },
      "type": "object"
    },
    "WeldPickSource": {
      "additionalProperties": false,
      "description": "Where a spot weld's point came from. The id is used once in its system, and once among the\npoints with no system; a weld that repeats one is refused.",
      "properties": {
        "id": {
          "description": "The point's id there: 1 to 256 bytes of text.",
          "type": "string"
        },
        "system": {
          "default": null,
          "description": "The originating program or data set, as the user names it; never a file's path.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id"
      ],
      "type": "object"
    },
    "WeldSpansParams": {
      "additionalProperties": false,
      "description": "Intermittent elements; dimensions accept length expressions in mm.",
      "properties": {
        "count": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "length_mm": {
          "$ref": "#/$defs/LengthExpr"
        },
        "pitch_mm": {
          "$ref": "#/$defs/LengthExpr"
        }
      },
      "required": [
        "count",
        "length_mm",
        "pitch_mm"
      ],
      "type": "object"
    },
    "WeldTreatmentParams": {
      "additionalProperties": false,
      "description": "A weld's treatment; at least one field set.",
      "properties": {
        "low_hydrogen": {
          "default": false,
          "description": "Low-hydrogen consumables and practice required.",
          "type": "boolean"
        },
        "preheat": {
          "default": null,
          "description": "Pre-heat, one plain line of at most 64 bytes, e.g. \"min 100 °C\".",
          "type": [
            "string",
            "null"
          ]
        },
        "pwht": {
          "default": null,
          "description": "Post-weld heat treatment, one plain line of at most 128 bytes.",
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
  "description": "Save one weld graphic, without adding timeline features or bodies.",
  "properties": {
    "add_fillet": {
      "description": "Add a fillet to the butt weld. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "all_around": {
      "default": null,
      "description": "all around. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "blend_toes": {
      "default": null,
      "description": "blend toes. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "both_sides": {
      "default": null,
      "description": "both sides. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "density": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Material density in kg/m³, as a number or unitless expression. Omitted: no mass."
    },
    "different_halves": {
      "default": null,
      "description": "different halves. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ends": {
      "default": null,
      "description": "End treatment: square (default), tapered or rounded.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "default": null,
      "description": "Face: flat, convex or concave. Default: flat for butt/plug, convex otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "field_weld": {
      "default": null,
      "description": "field weld. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "filler": {
      "default": null,
      "description": "Filler metal designation, one line of at most 128 bytes.",
      "type": [
        "string",
        "null"
      ]
    },
    "groove": {
      "description": "Butt groove: square, v (default), bevel, u, j, y, hy, x or k.",
      "type": [
        "string",
        "null"
      ]
    },
    "merge_crossing": {
      "default": null,
      "description": "merge crossing. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ndt": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldNdtParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Non-destructive testing: methods VT, PT, MT, UT, RT with their extent in per cent, and a note."
    },
    "nugget_depth": {
      "default": null,
      "description": "A seam weld's nugget depth: the fraction, over 0 and under 1, of each sheet it reaches\ninto. Omitted: half. Drawn when spot_look is ball (the nugget alone) or marks_ball.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "overlap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional overlap (mm); omitted follows h."
    },
    "passes_shown": {
      "default": null,
      "description": "passes shown. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "penetration": {
      "description": "Butt penetration: full (default, no s) or partial (requires s).",
      "type": [
        "string",
        "null"
      ]
    },
    "penetration_shown": {
      "default": null,
      "description": "penetration shown. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "picks": {
      "additionalProperties": {
        "items": {
          "$ref": "#/$defs/WeldPickParams"
        },
        "type": "array"
      },
      "description": "Pick groups: line, groove, point, hole, ring, area or backing (the face of a butt weld's\nbacking strip, with a backing root). Default: empty.",
      "type": [
        "object",
        "null"
      ]
    },
    "position": {
      "default": null,
      "description": "ISO 6947 main welding position: PA, PB, PC, PD, PE, PF, PG, PH, PJ or PK.",
      "type": [
        "string",
        "null"
      ]
    },
    "process": {
      "default": null,
      "description": "Optional ISO 4063 process: 1-3 digits (\"135\", group \"13\"), an optional variant (\"131-D\"), several joined by + for a hybrid (\"522+15\").",
      "type": [
        "string",
        "null"
      ]
    },
    "quality": {
      "default": null,
      "description": "Quality level: ISO 5817, ISO 10042, ISO 13919-1 or ISO 13919-2, then -B, -C or -D, e.g. \"ISO 5817-C\".",
      "type": [
        "string",
        "null"
      ]
    },
    "reference_plane": {
      "default": null,
      "description": "Reference plane: sketch.",
      "type": [
        "string",
        "null"
      ]
    },
    "root": {
      "description": "Butt root: as_welded (default), melt_through, backing_run, backing_permanent (backing strip\nleft in place, ISO 2553 M) or backing_removable (taken off after welding, MR).",
      "type": [
        "string",
        "null"
      ]
    },
    "root_gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional root gap in mm (zero is allowed)."
    },
    "sharp_mitre": {
      "default": null,
      "description": "sharp mitre. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sheet_picked": {
      "default": null,
      "description": "sheet picked. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "side": {
      "default": null,
      "description": "Semantic side: arrow (default) or other.",
      "type": [
        "string",
        "null"
      ]
    },
    "size": {
      "additionalProperties": {
        "$ref": "#/$defs/LengthExpr"
      },
      "description": "Type-specific positive sizes: a,z,z1,z2,h,s,d,w,t,l,e (length expressions), n (unitless positive integer).",
      "type": [
        "object",
        "null"
      ]
    },
    "size_by_leg": {
      "default": null,
      "description": "size by leg. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "spans": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldSpansParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional intermittent elements: count, length_mm and pitch_mm."
    },
    "spot_look": {
      "default": null,
      "description": "Spot appearance: marks, ball, marks_ball, marks_pin, pin or dent.",
      "type": [
        "string",
        "null"
      ]
    },
    "staggered": {
      "default": null,
      "description": "staggered. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "symbol": {
      "anyOf": [
        {
          "$ref": "#/$defs/SymbolSchema"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Welding symbol built from the settings; validated using the geometry record's rules."
    },
    "symbol_standard": {
      "description": "Symbol convention: iso2553_2019_a (default), iso2553_2019_b or aws_a2_4_2020.",
      "type": [
        "string",
        "null"
      ]
    },
    "tack_mode": {
      "description": "Tack placement: pitch (default), count or points. Size n is a positive integer.",
      "type": [
        "string",
        "null"
      ]
    },
    "tail_text": {
      "default": null,
      "description": "Free text for the symbol's tail, one line of at most 256 bytes.",
      "type": [
        "string",
        "null"
      ]
    },
    "tangent_chain": {
      "default": null,
      "description": "tangent chain. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "treatment": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldTreatmentParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Pre-heat, post-weld heat treatment and low hydrogen, as the WPS or drawing gives them."
    },
    "weld_type": {
      "description": "Type id: fillet, butt, edge, plug, spot, seam, stud, surfacing or tack.",
      "type": "string"
    },
    "wps": {
      "default": null,
      "description": "Welding procedure specification reference, one line of at most 64 bytes.",
      "type": [
        "string",
        "null"
      ]
    },
    "wrap_corners": {
      "default": null,
      "description": "wrap corners (an edge weld's cap round its path's corners, not following the material).\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "weld_type"
  ],
  "title": "WeldCreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Identity assigned to the new weld graphic.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Shared document identity. | minimum: ` 0 `; format: ` "uint64" ` |
| ` number ` | ` string ` | Yes | Visible weld number, W1, W2, etc. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | Parameter diagnostics in warn mode. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Identity assigned to the new weld graphic.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "Shared document identity.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "number": {
      "description": "Visible weld number, W1, W2, etc.",
      "type": "string"
    },
    "param_warnings": {
      "description": "Parameter diagnostics in warn mode.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "number"
  ],
  "title": "WeldCreated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
weld_type: fillet|butt|edge|plug|spot|seam|stud|surfacing|tack; size?: type-specific {a,z,z1,z2,h,s,d,w,t,l,e: length expr; n: positive integer}; picks?: grouped exact references; side?: arrow|other; process?: ISO 4063 text (135, 131-D, 522+15); position?: PA..PK; quality?: e.g. ISO 5817-C; wps?, tail_text?, filler?: text; treatment?: {preheat?, pwht?: text, low_hydrogen?: bool}; ndt?: {methods: {VT|PT|MT|UT|RT: extent %}, note?}; density?, overlap?: optional expressions; spans?: {count,length_mm,pitch_mm}; symbol_standard?: iso2553_2019_a|iso2553_2019_b|aws_a2_4_2020; groove?, penetration?, root?, tack_mode?: names; root_gap?: length; add_fillet?: bool; ends?, spot_look?, reference_plane?: names; nugget_depth?: seam nugget depth, fraction of each sheet (0..1, default 0.5); symbol?: settings symbol → id, number
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.create",
  "label": "Weld",
  "panel": "CREATE",
  "params": "weld_type: fillet|butt|edge|plug|spot|seam|stud|surfacing|tack; size?: type-specific {a,z,z1,z2,h,s,d,w,t,l,e: length expr; n: positive integer}; picks?: grouped exact references; side?: arrow|other; process?: ISO 4063 text (135, 131-D, 522+15); position?: PA..PK; quality?: e.g. ISO 5817-C; wps?, tail_text?, filler?: text; treatment?: {preheat?, pwht?: text, low_hydrogen?: bool}; ndt?: {methods: {VT|PT|MT|UT|RT: extent %}, note?}; density?, overlap?: optional expressions; spans?: {count,length_mm,pitch_mm}; symbol_standard?: iso2553_2019_a|iso2553_2019_b|aws_a2_4_2020; groove?, penetration?, root?, tack_mode?: names; root_gap?: length; add_fillet?: bool; ends?, spot_look?, reference_plane?: names; nugget_depth?: seam nugget depth, fraction of each sheet (0..1, default 0.5); symbol?: settings symbol → id, number",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "WELDMENTS"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/weld.create.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/weld.create.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/weld.create.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/weld.create.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/weld.create.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
