{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "solid.thread",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/solid.thread.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/solid.thread.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/solid.thread.json)

## Input JSON Schema

Put a cosmetic or modelled thread on cylindrical faces: a shaft's (external) or a hole's (internal). Cosmetic: the model is unchanged and \`model.threads\` lists the thread. Modelled (\`modeled: true\`): the thread's profile is cut into the body. Past a free end the groove runs out a pitch into the air (or through a chamfer). At a shoulder, a head or a blind hole's bottom it stops with its section clear of it. A hole as wide as the thread or wider is narrowed to the thread's minor diameter first, and the reply's \`warning\` says so, unless its wall is open along the thread (a cross hole, a cut through the side, a slanted end), which is refused with the drill to use. A shaft thicker than the thread is refused with the size to make it. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chamfer_angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | A chamfered tip's angle to the axis. Default: 45 deg. Only with \`tip: start\` or \`both\`. |  |
| ` chamfer_depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | A chamfered tip's depth, radial from the major diameter. Default for a metric thread: down to the external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows; other forms give their own. Only with \`tip: start\` or \`both\`. |  |
| ` continuous_flanks ` | ` boolean ` | No | False keeps the older construction: half-turn faces, and the groove cut before the chamfer. Default: true. |  |
| ` designation ` | ` string \| null ` | No | The size, as its standard writes it: metric "M8", "M8x1", "M16xPh3P1.5", with an optional ISO 965-1 tolerance class kept in the callout ("M8-6g" on a shaft, "M8-6H" in a hole); unified "1/4-20 UNC-2A", "#10-32 UNF"; trapezoidal "Tr20x4", "Tr40x14(P7)"; buttress "S20x4"; acme "1/2-10 ACME"; buttress\_asme "2.5-8 BUTT"; bspp "G 1/2"; rp "Rp 1/2"; bspt "R 1/2" (external) or "Rc 1/2" (internal); npt "1/2-14 NPT". Blank text is the same as left out. Also accepts a text parameter name or a text expression, as in sketch.text (\`size\_name\` or \`'M' + number(size, 0)\`). Literal designations take precedence. The expression is saved and evaluated on every rebuild, including configuration changes. An unknown evaluated designation is refused with its evaluated text. pitch x included angle, mm and degrees, 20° to 90°). Blank text is the same as left out. Default: the standard size that fits the face: a shaft by its major diameter, a hole by its nominal diameter (a 12 mm hole is M12), else the size whose tap drill it is. | default: ` null ` |
| ` ease_in ` | ` not specified ` | No | Gone: always refused, with a note. A thread's start runs off its free end, plain or chamfered (\`tip: start\`); fade the inner end with \`ease\_out\`. | default: ` null ` |
| ` ease_out ` | [` ThreadRunout `](#input-json-schema-type-threadrunout) \| ` null ` | No |  |  |
| ` extent ` | ` string \| null ` | No | How far the thread runs: full (the whole face, with no \`length\` or \`up\_to\`), length (needs \`length\`) or up\_to (needs \`up\_to\`). Default: length when \`length\` is given, up\_to when \`up\_to\` is, else full. | default: ` null `; enum: ` ["full", "length", "up_to", null] ` |
| ` face ` | [` ThreadFacePoint `](#input-json-schema-type-threadfacepoint) \| ` null ` | No |  |  |
| ` faces ` | [` ThreadFaces `](#input-json-schema-type-threadfaces) | No |  |  |
| ` form ` | ` string \| null ` | No | The thread's form: metric (ISO 68-1), unified (ASME B1.1), trapezoidal (ISO 2904), acme (ASME B1.5), buttress (DIN 513, 3°/30°), buttress\_asme (ASME B1.9, 7°/45°), bspp (ISO 228-1, 55° parallel), rp (ISO 7-1's parallel internal thread), bspt (ISO 7-1, 55° taper), npt (ASME B1.20.1, 60° taper) or custom (not a standard: the ISO 68-1 basic profile at the included angle its designation gives, 20° to 90°). Matching ignores case and surrounding spaces. square is refused: no current standard defines it. Default: the form \`designation\` names, else metric. | default: ` null ` |
| ` from ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point near the end of the face the thread starts at, in mm. Default: the face's only free end (the one with no material past it); else the end the \`face\` point lies within a third of the face of. A pick in the middle of a face whose ends are alike is refused. |  |
| ` hand ` | ` string \| null ` | No | Which way the thread turns: right, left, or both (a right- and a left-handed groove crossing, as on a reversing screw). Default: right. | default: ` null `; enum: ` ["right", "left", "both", null] ` |
| ` length ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far the thread runs, from where it starts (the end it starts at, or \`offset\` in from it). Not with \`up\_to\`. |  |
| ` modeled ` | ` boolean \| null ` | No | True: cut the thread into the body. False: a cosmetic thread, which leaves the model as it is. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far in from the end it starts at (\`from\`) the thread starts, leaving that much of the face plain; \`length\` and \`up\_to\` are measured from there. 0 or more, shorter than the face; not with \`tip: start\` or a taper pipe thread. Default: 0, the thread starts at that end. |  |
| ` old_auto_size ` | ` boolean \| null ` | No | True: an automatic size keeps the rule of designs saved before a hole was sized by its nominal diameter (a 12 mm hole is M14). Set on those threads, so they stay as they were when edited. Ignored with a \`designation\`. Default: false. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, which every feature records; each an existing body or \`\*\`. A thread finds its faces by their points (and the bodies \`faces\` names), whatever this lists. |  |
| ` single_face_selection ` | ` boolean ` | No | True: the Thread came from a single face picked on its own, and keeps replacing that one face when it is edited. Needs exactly one entry in \`faces\`. Default: false. |  |
| ` starts ` | ` integer \| null ` | No | How many grooves, each a turn's starts-th further round: the lead is starts times the pitch. A whole number from 1 to 8. A designation that gives the lead gives the starts. Default: 1. | default: ` null `; minimum: ` 1 `; maximum: ` 8 `; format: ` "uint32" ` |
| ` steep_flank ` | ` string \| null ` | No | For the buttress forms only (refused with any other form): which end of the thread the steep flank of the screw's teeth faces, start or end. Default: end, the way the thread's axis points. | default: ` null `; enum: ` ["start", "end", null] ` |
| ` tip ` | ` string \| null ` | No | Modelled external threads: a chamfered end as in ISO 4753, the last teeth tapering into the cone. none; start (the end the thread starts from, which must be free); or both (each free end the thread reaches). Default: none. A cosmetic thread refuses start and both. | default: ` null `; enum: ` ["none", "start", "both", null] ` |
| ` up_to ` | [` ThreadUpTo `](#input-json-schema-type-threadupto) \| ` null ` | No |  |  |


### Structure: ` chamfer_angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` chamfer_depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` ease_out `

- ` anyOf 1 ` — [` ThreadRunout `](#input-json-schema-type-threadrunout)
- ` anyOf 2 ` — ` null `

### Structure: ` face `

- ` anyOf 1 ` — [` ThreadFacePoint `](#input-json-schema-type-threadfacepoint)
- ` anyOf 2 ` — ` null `

### Structure: ` from `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` length `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` up_to `

- ` anyOf 1 ` — [` ThreadUpTo `](#input-json-schema-type-threadupto)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` not specified ` \| ` not specified `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\} or \{"origin"?, "normal"\}: directions \[x, y, z\] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` not specified ` \| ` not specified `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` anyOf 1 ` — ` not specified `
        - ` x_dir ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` y_dir ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` normal ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type ThreadFacePoint

[` Point3 `](#input-json-schema-type-point3) \| ` object `

A point on the cylindrical face to thread, in mm: \[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}. Give it or \`faces\`.

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type ThreadFaces

` array ` of (` object `)

The cylindrical faces to thread with the same options, 1 to 1024, each \{"body", "point"\}: the body's exact world name or an unambiguous definition name, and a point on the face in mm. Every body must belong to the same component. An automatic size fits each face on its own. Not with \`face\`. minItems: ` 1 `; maxItems: ` 1024 `

- ` Array item ` — ` object `
    - ` body ` — ` string ` (required in this object)
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type ThreadRunout

` string ` \| [` LengthExpr `](#input-json-schema-type-lengthexpr)

Modelled threads: the inner end, away from where the thread starts, fades out over this length (it may be shorter than a turn), its section moving out of the material as it turns. standard is 2.5 pitches and short 1.25 pitches (ISO 3508). It lies past the full-form length, up to a shoulder's clearance; at a free end it lies inside the face. 0 or left out: the groove stops square, ending in its own profile. The start never fades: it runs off its free end, plain or chamfered (\`tip\`).

- ` anyOf 1 ` — ` string `: enum: ` ["standard", "short"] `
- ` anyOf 2 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

#### Input JSON Schema type ThreadUpTo

[` Point3 `](#input-json-schema-type-point3) \| [` Plane `](#input-json-schema-type-plane)

Where the thread ends: a point in mm, such as on a shoulder face (the thread runs to its place along the axis), or a plane (the thread runs to where the plane crosses the axis). Not with \`length\`.

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — [` Plane `](#input-json-schema-type-plane)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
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
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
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
    "Plane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "anyOf": [
            {
              "properties": {
                "x_dir": {
                  "$ref": "#/$defs/Point3"
                },
                "y_dir": {
                  "$ref": "#/$defs/Point3"
                }
              },
              "required": [
                "x_dir",
                "y_dir"
              ]
            },
            {
              "properties": {
                "normal": {
                  "$ref": "#/$defs/Point3"
                }
              },
              "required": [
                "normal"
              ]
            }
          ],
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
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
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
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
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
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
    },
    "ThreadFacePoint": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        }
      ],
      "description": "A point on the cylindrical face to thread, in mm: [x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}. Give it or `faces`."
    },
    "ThreadFaces": {
      "description": "The cylindrical faces to thread with the same options, 1 to 1024, each {\"body\", \"point\"}: the body's exact world name or an unambiguous definition name, and a point on the face in mm. Every body must belong to the same component. An automatic size fits each face on its own. Not with `face`.",
      "items": {
        "properties": {
          "body": {
            "type": "string"
          },
          "point": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "body",
          "point"
        ],
        "type": "object"
      },
      "maxItems": 1024,
      "minItems": 1,
      "type": "array"
    },
    "ThreadRunout": {
      "anyOf": [
        {
          "enum": [
            "standard",
            "short"
          ],
          "type": "string"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        }
      ],
      "description": "Modelled threads: the inner end, away from where the thread starts, fades out over this length (it may be shorter than a turn), its section moving out of the material as it turns. standard is 2.5 pitches and short 1.25 pitches (ISO 3508). It lies past the full-form length, up to a shoulder's clearance; at a free end it lies inside the face. 0 or left out: the groove stops square, ending in its own profile. The start never fades: it runs off its free end, plain or chamfered (`tip`)."
    },
    "ThreadUpTo": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "$ref": "#/$defs/Plane"
        }
      ],
      "description": "Where the thread ends: a point in mm, such as on a shoulder face (the thread runs to its place along the axis), or a plane (the thread runs to where the plane crosses the axis). Not with `length`."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Put a cosmetic or modelled thread on cylindrical faces: a shaft's (external) or a hole's\n(internal). Cosmetic: the model is unchanged and `model.threads` lists the thread. Modelled\n(`modeled: true`): the thread's profile is cut into the body. Past a free end the groove runs\nout a pitch into the air (or through a chamfer). At a shoulder, a head or a blind hole's bottom\nit stops with its section clear of it. A hole as wide as the thread or wider is narrowed to the\nthread's minor diameter first, and the reply's `warning` says so, unless its wall is open along\nthe thread (a cross hole, a cut through the side, a slanted end), which is refused with the\ndrill to use. A shaft thicker than the thread is refused with the size to make it. One undo\nstep.",
  "properties": {
    "chamfer_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfered tip's angle to the axis. Default: 45 deg. Only with `tip: start` or `both`."
    },
    "chamfer_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfered tip's depth, radial from the major diameter. Default for a metric thread: down to\nthe external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows; other\nforms give their own. Only with `tip: start` or `both`."
    },
    "continuous_flanks": {
      "description": "False keeps the older construction: half-turn faces, and the groove cut before the chamfer.\nDefault: true.",
      "type": "boolean"
    },
    "designation": {
      "default": null,
      "description": "The size, as its standard writes it: metric \"M8\", \"M8x1\", \"M16xPh3P1.5\", with an optional\nISO 965-1 tolerance class kept in the callout (\"M8-6g\" on a shaft, \"M8-6H\" in a hole); unified\n\"1/4-20 UNC-2A\", \"#10-32 UNF\"; trapezoidal \"Tr20x4\", \"Tr40x14(P7)\"; buttress \"S20x4\"; acme\n\"1/2-10 ACME\"; buttress_asme \"2.5-8 BUTT\"; bspp \"G 1/2\"; rp \"Rp 1/2\"; bspt \"R 1/2\"\n(external) or \"Rc 1/2\" (internal); npt \"1/2-14 NPT\". Blank text is the same as left out.\nAlso accepts a text parameter name or a text expression, as in sketch.text\n(`size_name` or `'M' + number(size, 0)`). Literal designations take precedence.\nThe expression is saved and evaluated on every rebuild, including configuration changes.\nAn unknown evaluated designation is refused with its evaluated text.\npitch x included angle, mm and degrees, 20° to 90°). Blank text is the same as left out.\nDefault: the standard size that fits the face: a shaft by its major diameter, a hole by its\nnominal diameter (a 12 mm hole is M12), else the size whose tap drill it is.",
      "type": [
        "string",
        "null"
      ]
    },
    "ease_in": {
      "default": null,
      "description": "Gone: always refused, with a note. A thread's start runs off its free end, plain or\nchamfered (`tip: start`); fade the inner end with `ease_out`."
    },
    "ease_out": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadRunout"
        },
        {
          "type": "null"
        }
      ]
    },
    "extent": {
      "default": null,
      "description": "How far the thread runs: full (the whole face, with no `length` or `up_to`), length (needs `length`) or up_to (needs `up_to`). Default: length when `length` is given, up_to when `up_to` is, else full.",
      "enum": [
        "full",
        "length",
        "up_to",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadFacePoint"
        },
        {
          "type": "null"
        }
      ]
    },
    "faces": {
      "$ref": "#/$defs/ThreadFaces"
    },
    "form": {
      "default": null,
      "description": "The thread's form: metric (ISO 68-1), unified (ASME B1.1), trapezoidal (ISO 2904), acme (ASME B1.5), buttress (DIN 513, 3°/30°), buttress_asme (ASME B1.9, 7°/45°), bspp (ISO 228-1, 55° parallel), rp (ISO 7-1's parallel internal thread), bspt (ISO 7-1, 55° taper), npt (ASME B1.20.1, 60° taper) or custom (not a standard: the ISO 68-1 basic profile at the included angle its designation gives, 20° to 90°). Matching ignores case and surrounding spaces. square is refused: no current standard defines it. Default: the form `designation` names, else metric.",
      "type": [
        "string",
        "null"
      ]
    },
    "from": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point near the end of the face the thread starts at, in mm. Default: the face's only free\nend (the one with no material past it); else the end the `face` point lies within a third of\nthe face of. A pick in the middle of a face whose ends are alike is refused."
    },
    "hand": {
      "default": null,
      "description": "Which way the thread turns: right, left, or both (a right- and a left-handed groove crossing, as on a reversing screw). Default: right.",
      "enum": [
        "right",
        "left",
        "both",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "length": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far the thread runs, from where it starts (the end it starts at, or `offset` in from it).\nNot with `up_to`."
    },
    "modeled": {
      "default": null,
      "description": "True: cut the thread into the body. False: a cosmetic thread, which leaves the model as it\nis. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far in from the end it starts at (`from`) the thread starts, leaving that much of the face\nplain; `length` and `up_to` are measured from there. 0 or more, shorter than the face; not\nwith `tip: start` or a taper pipe thread. Default: 0, the thread starts at that end."
    },
    "old_auto_size": {
      "default": null,
      "description": "True: an automatic size keeps the rule of designs saved before a hole was sized by its\nnominal diameter (a 12 mm hole is M14). Set on those threads, so they stay as they were when\nedited. Ignored with a `designation`. Default: false.",
      "type": [
        "boolean",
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
      "description": "The bodies taking part, which every feature records; each an existing body or `*`. A\nthread finds its faces by their points (and the bodies `faces` names), whatever this lists."
    },
    "single_face_selection": {
      "description": "True: the Thread came from a single face picked on its own, and keeps replacing that one\nface when it is edited. Needs exactly one entry in `faces`. Default: false.",
      "type": "boolean"
    },
    "starts": {
      "default": null,
      "description": "How many grooves, each a turn's starts-th further round: the lead is starts times the\npitch. A whole number from 1 to 8. A designation that gives the lead gives the starts.\nDefault: 1.",
      "format": "uint32",
      "maximum": 8,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "steep_flank": {
      "default": null,
      "description": "For the buttress forms only (refused with any other form): which end of the thread the steep flank of the screw's teeth faces, start or end. Default: end, the way the thread's axis points.",
      "enum": [
        "start",
        "end",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "tip": {
      "default": null,
      "description": "Modelled external threads: a chamfered end as in ISO 4753, the last teeth tapering into the cone. none; start (the end the thread starts from, which must be free); or both (each free end the thread reaches). Default: none. A cosmetic thread refuses start and both.",
      "enum": [
        "none",
        "start",
        "both",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "up_to": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadUpTo"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "title": "ThreadParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.thread\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` thread ` | [` ModelThread `](#output-json-schema-type-modelthread) \| ` null ` | Yes | The cosmetic thread as \`model.threads\` lists it (the first face's, with \`faces\`), or \`null\` for a modelled thread. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` threads ` | ` array \| null ` | No | With \`faces\`: each face's cosmetic thread, in the order given (empty for a modelled thread). Left out with \`face\`. |  |
| ` warning ` | ` string \| null ` | No | A warning from the evaluation, such as a hole narrowed to the thread's minor diameter. Left out when there is none. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` thread `

- ` anyOf 1 ` — [` ModelThread `](#output-json-schema-type-modelthread)
- ` anyOf 2 ` — ` null `

### Structure: ` threads `

- ` Array item ` — [` ModelThread `](#output-json-schema-type-modelthread)

### Referenced types

#### Output JSON Schema type ModelThread

` object `

A cosmetic thread: on which cylinder, its size, and the threaded part of the axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The axis direction, a unit vector. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` axis_point ` | ` array ` of (` number `) | Yes | A point on the axis, which \`start\` and \`end\` are measured from. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body it is on. |  |
| ` designation ` | ` string ` | Yes | Its size and any tolerance class, such as \`M6x1\`, \`M8-6g\` or \`1/4-20 UNC-2A\`. |  |
| ` end ` | ` number ` | Yes | Where it ends (mm). | format: ` "double" ` |
| ` feature ` | ` integer ` | Yes | The id of the thread feature. | minimum: ` 0 `; format: ` "uint64" ` |
| ` form ` | [` ThreadForm `](#output-json-schema-type-threadform) | Yes | Its form. |  |
| ` hand ` | [` ThreadHand `](#output-json-schema-type-threadhand) | Yes | Which way it turns. |  |
| ` internal ` | ` boolean ` | Yes | Whether it is cut into a hole rather than on a shaft. |  |
| ` major_diameter ` | ` number ` | Yes | Its major diameter (mm). | format: ` "double" ` |
| ` pitch ` | ` number ` | Yes | Its pitch (mm). | format: ` "double" ` |
| ` radius ` | ` number ` | Yes | The radius of the cylindrical face it is on (mm). | format: ` "double" ` |
| ` start ` | ` number ` | Yes | Where the threaded part starts along the axis from \`axis\_point\` (mm). | format: ` "double" ` |
| ` starts ` | ` integer ` | Yes | How many starts it has. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadForm

` string `

A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°, buttress inch 7°/45°, square, the 55° and 60° pipe threads, and a custom profile (the ISO 68-1 basic profile at the included angle its designation gives). enum: ` ["metric", "unified", "trapezoidal", "acme", "buttress", "buttress_asme", "square", "bspp", "rp", "bspt", "npt", "custom"] `


#### Output JSON Schema type ThreadHand

` string ` \| ` "both" `

Which way a thread turns.

- ` oneOf 1 ` — ` string `: enum: ` ["right", "left"] `
- ` oneOf 2 ` — ` "both" `: A right- and a left-handed groove crossing on one face (a reversing screw).

### Exact Output JSON Schema

```json
{
  "$defs": {
    "ModelThread": {
      "description": "A cosmetic thread: on which cylinder, its size, and the threaded part of the axis.",
      "properties": {
        "axis": {
          "description": "The axis direction, a unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "axis_point": {
          "description": "A point on the axis, which `start` and `end` are measured from.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "The body it is on.",
          "type": "string"
        },
        "designation": {
          "description": "Its size and any tolerance class, such as `M6x1`, `M8-6g` or `1/4-20 UNC-2A`.",
          "type": "string"
        },
        "end": {
          "description": "Where it ends (mm).",
          "format": "double",
          "type": "number"
        },
        "feature": {
          "description": "The id of the thread feature.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "form": {
          "$ref": "#/$defs/ThreadForm",
          "description": "Its form."
        },
        "hand": {
          "$ref": "#/$defs/ThreadHand",
          "description": "Which way it turns."
        },
        "internal": {
          "description": "Whether it is cut into a hole rather than on a shaft.",
          "type": "boolean"
        },
        "major_diameter": {
          "description": "Its major diameter (mm).",
          "format": "double",
          "type": "number"
        },
        "pitch": {
          "description": "Its pitch (mm).",
          "format": "double",
          "type": "number"
        },
        "radius": {
          "description": "The radius of the cylindrical face it is on (mm).",
          "format": "double",
          "type": "number"
        },
        "start": {
          "description": "Where the threaded part starts along the axis from `axis_point` (mm).",
          "format": "double",
          "type": "number"
        },
        "starts": {
          "description": "How many starts it has.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "feature",
        "body",
        "designation",
        "major_diameter",
        "radius",
        "pitch",
        "internal",
        "form",
        "hand",
        "starts",
        "axis_point",
        "axis",
        "start",
        "end"
      ],
      "type": "object"
    },
    "ThreadForm": {
      "description": "A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, the 55° and 60° pipe threads, and a custom profile (the ISO 68-1\nbasic profile at the included angle its designation gives).",
      "enum": [
        "metric",
        "unified",
        "trapezoidal",
        "acme",
        "buttress",
        "buttress_asme",
        "square",
        "bspp",
        "rp",
        "bspt",
        "npt",
        "custom"
      ],
      "type": "string"
    },
    "ThreadHand": {
      "description": "Which way a thread turns.",
      "oneOf": [
        {
          "enum": [
            "right",
            "left"
          ],
          "type": "string"
        },
        {
          "const": "both",
          "description": "A right- and a left-handed groove crossing on one face (a reversing screw).",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `solid.thread` returns.",
  "properties": {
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
    "thread": {
      "anyOf": [
        {
          "$ref": "#/$defs/ModelThread"
        },
        {
          "type": "null"
        }
      ],
      "description": "The cosmetic thread as `model.threads` lists it (the first face's, with `faces`), or `null`\nfor a modelled thread."
    },
    "threads": {
      "description": "With `faces`: each face's cosmetic thread, in the order given (empty for a modelled thread).\nLeft out with `face`.",
      "items": {
        "$ref": "#/$defs/ModelThread"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "warning": {
      "description": "A warning from the evaluation, such as a hole narrowed to the thread's minor diameter.\nLeft out when there is none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "thread"
  ],
  "title": "ThreadFeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] on a cylindrical face OR faces: [{body, point:[x,y,z]}, ...] (1 to 1024 selected faces of the same component in one Thread feature; every plural face requires its body identity; exact world body names or unambiguous definition names; do not combine with face); single_face_selection?: bool (default false; true requires exactly one entry in faces and keeps single-face replacement when editing); shared options apply to every face, automatic size fits each independently; cosmetic replies include threads for faces and retain thread as the first; form?: metric|unified|trapezoidal|acme|buttress|buttress_asme|bspp|rp|bspt|npt (default: the one `designation` names, else metric; square is refused: no current standard defines it); designation?: the size, as its standard writes it: metric "M8", "M8x1", "M16xPh3P1.5" (ISO 68-1, ISO 261, ISO 965-1), optionally then an ISO 965-1 tolerance class after a hyphen, "M8-6g", "M8x1-6H", "M10x1.25-5g6g" (e, f, g or h on a shaft, G or H in a hole; kept in the callout, refused on the wrong side, changes no geometry); unified "1/4-20 UNC-2A", "#10-32 UNF" (ASME B1.1, 60 degrees; <size>-<TPI> UNC|UNF|UNEF|UN, optional -1A/-2A/-3A external or -1B/-2B/-3B internal, class retained; size #0..#12 or fractional/decimal inches, major from size, pitch exactly 25.4/TPI; automatic unified uses nearest catalogued UNC, default automatic remains metric); trapezoidal "Tr20x4", "Tr40x14(P7)" (ISO 2904, ISO 2903); buttress "S20x4", "S40x14(P7)" (DIN 513, 3°/30°); acme "1/2-10 ACME" (ASME B1.5); buttress_asme "2.5-8 BUTT" (ASME B1.9, 7°/45°, basic profile; no size table); custom "C10x1.5x90" (not a standard: C<major diameter>x<pitch>x<included angle> in mm and degrees, the ISO 68-1 basic profile at that angle, 20° to 90°; no size table; no chamfered tip); bspp "G 1/2" (ISO 228-1, 55° parallel); rp "Rp 1/2" (ISO 7-1's parallel internal thread, 55°, an R screws into it; internal only); bspt "R 1/2" external, "Rc 1/2" internal (ISO 7-1, 55°, taper 1 in 16); npt "1/2-14 NPT" (ASME B1.20.1, 60°, taper 1 in 16) — a taper thread starts at a free end (the pipe end or the hole mouth) with its standard diameter there, and an external one runs its standard length unless `length` or `up_to` says otherwise (default: the standard size that fits the face, a shaft its major diameter, a hole its nominal diameter (a 12 mm hole is M12) or else the size whose tap drill it is); hand?: right|left|both (default right; both: a right- and a left-handed groove crossing); old_auto_size?: bool (an automatic size keeps the rule of designs saved before a hole was sized by its nominal diameter: a 12 mm hole is M14; set on those threads, keeps them as they were when edited); steep_flank?: start|end (buttress only, default end: the steep flank of the screw's teeth faces the thread's end, the way its axis points); starts?: 1..8 (lead = starts x pitch: that many grooves, each a turn's starts-th further round; a designation that gives the lead gives the starts); ease_out?: expr|standard|short (modelled threads: the inner end, away from where the thread starts, fades out over this length (shorter than a turn too), its section moving out of the material as it turns; standard 2.5 P, short 1.25 P per ISO 3508; it lies past the full-form length, up to a shoulder's clearance; at a free end, inside the face; without it the groove stops square there, ending in its own profile; the start never fades: it runs off its free end, plain or chamfered (`tip`)); tip?: none|start|both (modelled external threads: start chamfers the end the thread starts from, which must be free, both each free end the thread reaches, ISO 4753's chamfered end, the last teeth tapering into the cone; chamfer_angle?: angle expr to the axis, default 45 deg; chamfer_depth?: expr, radial from the major diameter, default for a metric thread down to the external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows; other forms give it); extent?: full|length|up_to (default: length when `length` is given, up_to when `up_to` is, else full: the whole face); length?: expr (from where the thread starts: the end it starts at, or `offset` in from it); offset?: length expr (default 0: how far in from the end it starts at (`from`) the thread starts, leaving that much of the face plain, a lead-in on a bolt or a plain stretch below a hole's mouth; `length` and `up_to` are measured from there, a length past the face's far end stops there, and the runout stays at the inner end; 0 or more and shorter than the face; not with `tip: start`, whose chamfer needs a free end, and not on a taper pipe thread, whose standard diameter is set at the pipe's end or the hole's mouth); up_to?: [x,y,z] (a point, such as on a shoulder face: the thread runs to its place along the axis) | plane name or {origin, normal} (to where the plane crosses the axis); from?: [x,y,z] near the end of the face the thread starts at (default: the face's only free end, the one with no material past it; else the end the `face` point lies within a third of the face of; a pick in the middle of a face whose ends are alike is refused); modeled?: bool (default false); to_bottom?: bool (modelled internal threads, default false: at a blind hole's bottom the groove runs down to the bottom, its last turn trimmed at the bottom's plane, rather than stopping clear of it, as a printed part wants; a square end only, not with `ease_out`; a bottom that rises back along the hole, or one the kernel can't check, keeps the stop clear of it and the reply's warning says so); continuous_flanks?: bool (default true; false keeps the historical half-turn faces and groove-before-chamfer construction). Cosmetic: the model is unchanged, model.threads lists it. Modeled: cuts the thread profile into the body: past a free end the groove runs out a pitch into the air (or through a chamfer); at a shoulder, a head or a blind hole's bottom it stops with its section clear of it, never cutting into it; a hole as wide as the thread or wider is narrowed to the thread's minor diameter first, and the reply's warning says so, unless its wall is open along the thread (a cross hole, a cut through the side, a slanted end), which is refused with the drill to use; a shaft thicker than the thread is refused with the size to make it, never turned down
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "thread",
  "id": "solid.thread",
  "label": "Thread",
  "panel": "CREATE",
  "params": "face: [x,y,z] on a cylindrical face OR faces: [{body, point:[x,y,z]}, ...] (1 to 1024 selected faces of the same component in one Thread feature; every plural face requires its body identity; exact world body names or unambiguous definition names; do not combine with face); single_face_selection?: bool (default false; true requires exactly one entry in faces and keeps single-face replacement when editing); shared options apply to every face, automatic size fits each independently; cosmetic replies include threads for faces and retain thread as the first; form?: metric|unified|trapezoidal|acme|buttress|buttress_asme|bspp|rp|bspt|npt (default: the one `designation` names, else metric; square is refused: no current standard defines it); designation?: the size, as its standard writes it: metric \"M8\", \"M8x1\", \"M16xPh3P1.5\" (ISO 68-1, ISO 261, ISO 965-1), optionally then an ISO 965-1 tolerance class after a hyphen, \"M8-6g\", \"M8x1-6H\", \"M10x1.25-5g6g\" (e, f, g or h on a shaft, G or H in a hole; kept in the callout, refused on the wrong side, changes no geometry); unified \"1/4-20 UNC-2A\", \"#10-32 UNF\" (ASME B1.1, 60 degrees; <size>-<TPI> UNC|UNF|UNEF|UN, optional -1A/-2A/-3A external or -1B/-2B/-3B internal, class retained; size #0..#12 or fractional/decimal inches, major from size, pitch exactly 25.4/TPI; automatic unified uses nearest catalogued UNC, default automatic remains metric); trapezoidal \"Tr20x4\", \"Tr40x14(P7)\" (ISO 2904, ISO 2903); buttress \"S20x4\", \"S40x14(P7)\" (DIN 513, 3°/30°); acme \"1/2-10 ACME\" (ASME B1.5); buttress_asme \"2.5-8 BUTT\" (ASME B1.9, 7°/45°, basic profile; no size table); custom \"C10x1.5x90\" (not a standard: C<major diameter>x<pitch>x<included angle> in mm and degrees, the ISO 68-1 basic profile at that angle, 20° to 90°; no size table; no chamfered tip); bspp \"G 1/2\" (ISO 228-1, 55° parallel); rp \"Rp 1/2\" (ISO 7-1's parallel internal thread, 55°, an R screws into it; internal only); bspt \"R 1/2\" external, \"Rc 1/2\" internal (ISO 7-1, 55°, taper 1 in 16); npt \"1/2-14 NPT\" (ASME B1.20.1, 60°, taper 1 in 16) — a taper thread starts at a free end (the pipe end or the hole mouth) with its standard diameter there, and an external one runs its standard length unless `length` or `up_to` says otherwise (default: the standard size that fits the face, a shaft its major diameter, a hole its nominal diameter (a 12 mm hole is M12) or else the size whose tap drill it is); hand?: right|left|both (default right; both: a right- and a left-handed groove crossing); old_auto_size?: bool (an automatic size keeps the rule of designs saved before a hole was sized by its nominal diameter: a 12 mm hole is M14; set on those threads, keeps them as they were when edited); steep_flank?: start|end (buttress only, default end: the steep flank of the screw's teeth faces the thread's end, the way its axis points); starts?: 1..8 (lead = starts x pitch: that many grooves, each a turn's starts-th further round; a designation that gives the lead gives the starts); ease_out?: expr|standard|short (modelled threads: the inner end, away from where the thread starts, fades out over this length (shorter than a turn too), its section moving out of the material as it turns; standard 2.5 P, short 1.25 P per ISO 3508; it lies past the full-form length, up to a shoulder's clearance; at a free end, inside the face; without it the groove stops square there, ending in its own profile; the start never fades: it runs off its free end, plain or chamfered (`tip`)); tip?: none|start|both (modelled external threads: start chamfers the end the thread starts from, which must be free, both each free end the thread reaches, ISO 4753's chamfered end, the last teeth tapering into the cone; chamfer_angle?: angle expr to the axis, default 45 deg; chamfer_depth?: expr, radial from the major diameter, default for a metric thread down to the external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows; other forms give it); extent?: full|length|up_to (default: length when `length` is given, up_to when `up_to` is, else full: the whole face); length?: expr (from where the thread starts: the end it starts at, or `offset` in from it); offset?: length expr (default 0: how far in from the end it starts at (`from`) the thread starts, leaving that much of the face plain, a lead-in on a bolt or a plain stretch below a hole's mouth; `length` and `up_to` are measured from there, a length past the face's far end stops there, and the runout stays at the inner end; 0 or more and shorter than the face; not with `tip: start`, whose chamfer needs a free end, and not on a taper pipe thread, whose standard diameter is set at the pipe's end or the hole's mouth); up_to?: [x,y,z] (a point, such as on a shoulder face: the thread runs to its place along the axis) | plane name or {origin, normal} (to where the plane crosses the axis); from?: [x,y,z] near the end of the face the thread starts at (default: the face's only free end, the one with no material past it; else the end the `face` point lies within a third of the face of; a pick in the middle of a face whose ends are alike is refused); modeled?: bool (default false); to_bottom?: bool (modelled internal threads, default false: at a blind hole's bottom the groove runs down to the bottom, its last turn trimmed at the bottom's plane, rather than stopping clear of it, as a printed part wants; a square end only, not with `ease_out`; a bottom that rises back along the hole, or one the kernel can't check, keeps the stop clear of it and the reply's warning says so); continuous_flanks?: bool (default true; false keeps the historical half-turn faces and groove-before-chamfer construction). Cosmetic: the model is unchanged, model.threads lists it. Modeled: cuts the thread profile into the body: past a free end the groove runs out a pitch into the air (or through a chamfer); at a shoulder, a head or a blind hole's bottom it stops with its section clear of it, never cutting into it; a hole as wide as the thread or wider is narrowed to the thread's minor diameter first, and the reply's warning says so, unless its wall is open along the thread (a cross hole, a cut through the side, a slanted end), which is refused with the drill to use; a shaft thicker than the thread is refused with the size to make it, never turned down",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.thread.md) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/solid.thread.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/solid.thread.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/solid.thread.md) | metadata changed | input: modified, output: modified |
| 0.53.0 (current) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.thread.md) | metadata changed | input: introduced, output: introduced |
| [0.50.0](../../0.50.0/commands/solid.thread.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/solid.thread.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.thread.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/solid.thread.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/solid.thread.md) | metadata changed | unchanged |
| [0.42.0](../../0.42.0/commands/solid.thread.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
