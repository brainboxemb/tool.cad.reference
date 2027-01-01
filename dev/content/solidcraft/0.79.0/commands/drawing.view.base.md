{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.base",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.base.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.base.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.base.json)

## Input JSON Schema

What \`drawing.view.base\` takes: the sheet, which way the view looks, its scale and where its centre goes, and each setting it sets itself (a setting left out follows the default).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` configuration ` | [` ViewConfiguration `](#input-json-schema-type-viewconfiguration) | No | The configuration of the design it draws (the active one when not given). |  |
| ` exploded ` | [` ViewExploded `](#input-json-schema-type-viewexploded) | No | The state of the assembly it draws (assembled when not given). |  |
| ` hide ` | ` array ` of (` array ` of (` integer `)) | No | Occurrence paths it leaves out, with everything under them (none when not given). |  |
| ` hide_bodies ` | ` array ` of ([` HiddenBodyParam `](#input-json-schema-type-hiddenbodyparam)) | No | Bodies of its parts it leaves out, each on its own (none when not given). |  |
| ` overlays ` | ` array ` of ([` ViewPose `](#input-json-schema-type-viewpose)) | No | The other positions of its assembly it draws over its own, in phantom lines (none when not given). |  |
| ` pose ` | [` ViewPose `](#input-json-schema-type-viewpose) | No | The position of its assembly it draws (designed when not given). |  |
| ` position_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | Where its centre goes, in paper millimetres from the sheet's lower-left corner (when not given, the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset). |  |
| ` reference_hides_model ` | ` boolean ` | No |  |  |
| ` reference_shown_percent ` | ` number ` | No | How far the view's boundary grows from the model's box towards the box that also holds its reference parts, each side on its own: 0 to 100 (0 when not given). | format: ` "double" ` |
| ` reference_style ` | [` VisualStyle `](#input-json-schema-type-visualstyle) | No |  |  |
| ` scale ` | [` DrawingScale `](#input-json-schema-type-drawingscale) | No | Its scale. When not given, it follows the sheet's scale if the sheet has one; else it is the largest preset at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block, or 1:1 with nothing to measure, and is saved. |  |
| ` shows ` | [` Shows `](#input-json-schema-type-shows) | No | Which bodies it draws: \`all\` (the default) or \`design\`, only those the design shows. |  |
| ` source ` | [` SourceParam `](#input-json-schema-type-sourceparam) | No | The occurrence subtrees it draws (every body the design places when not given). |  |
| ` tangent_edges ` | [` TangentEdges `](#input-json-schema-type-tangentedges) | No |  |  |
| ` thread_symbols ` | ` boolean ` | No | Whether it draws the design's modeled threads as thread symbols (false when not given). |  |
| ` view ` | [` DrawingView `](#input-json-schema-type-drawingview) | No | Which way it looks (front when not given). |  |
| ` visual_style ` | [` VisualStyle `](#input-json-schema-type-visualstyle) | No |  |  |


### Structure: ` hide `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` hide_bodies `

- ` Array item ` — [` HiddenBodyParam `](#input-json-schema-type-hiddenbodyparam)

### Structure: ` overlays `

- ` Array item ` — [` ViewPose `](#input-json-schema-type-viewpose)

### Referenced types

#### Input JSON Schema type DrawingScale

` string `

The scale as paper:model text, such as "1:2" or "5:1", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type DrawingView

` string ` \| ` object ` \| ` object `

Which way the view looks: a named view (front when not given; iso is iso\_front\_right), or \{direction, up, origin?\}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given); or \{saved\}: the way the design's named view of that name looks now, without its zoom or perspective.

- ` anyOf 1 ` — ` string `: enum: ` ["front", "back", "top", "bottom", "left", "right", "iso_front_right", "iso_front_left", "iso_back_right", "iso_back_left", "iso"] `
- ` anyOf 2 ` — ` object `
    - ` direction ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` up ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` anyOf 3 ` — ` object `
    - ` saved ` — ` string ` (required in this object)

#### Input JSON Schema type HiddenBodyParam

` object `

One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root (\`\[\]\`, the default, for the design's own bodies), and its definition's body name, as \`drawing.view.inspect\` lists the bodies a view draws.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | No |  | default: ` [] ` |


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Shows

` string `

Which bodies the view draws: all (the default, whatever the browser shows) or design (only those the design shows: the browser's eyes on bodies, placements, folders and groups). enum: ` ["all", "design"] `


#### Input JSON Schema type SourceParam

` object `

What a view draws: occurrence paths from the design's root, each the subtree it places, with \`\[\]\` for the design's own bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of (` array ` of (` integer `)) | Yes |  |  |


#### Input JSON Schema type TangentEdges

` string `

Edges where faces meet smoothly: hide (the default) or show. enum: ` ["hide", "show"] `


#### Input JSON Schema type ViewConfiguration

` string ` \| ` integer `

Which configuration of the design the view draws: "active" (the design's active configuration, as the design is now), or a row of its configuration table by its id (a number, as config.table lists it) or its name (text). "active" in any case is the active configuration: choose a row of that name by its id. The view saves the row's id, so a rename keeps it. The design never changes.

- ` oneOf 1 ` — ` string `
- ` oneOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type ViewExploded

` string ` \| ` integer `

Which state of the assembly the view draws: "assembled" (as the design places its parts), or one of the design's exploded views by its name or id. "assembled" in any case is the assembly: choose an exploded view of that name by its id. The design never changes.

- ` oneOf 1 ` — ` string `
- ` oneOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type ViewPose

` string ` \| ` array ` of (` object `) \| ` object `

The position of its assembly the view draws: "designed" (as the design places its parts), some of the design's joints at values of their own, driven as \`joint.drive\` drives them (limits, closed loops and motion links alike), or a step of one of its motion studies, driven as \`motion.play\` drives it. A study step follows the study when it changes. The design never changes.

- ` oneOf 1 ` — ` string `: enum: ` ["designed"] `
- ` oneOf 2 ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 64 `
    - ` Array item ` — ` object `
        - ` joint ` — ` string ` \| ` integer ` (required in this object): The joint, by its id or name.
            - ` oneOf 1 ` — ` string `
            - ` oneOf 2 ` — ` integer `: minimum: ` 0 `
        - ` values ` — ` array ` of (` number ` \| ` string `) (required in this object): Its values in the order \`joint.drive\` takes them: degrees and millimetres, numbers or expressions. minItems: ` 1 `; maxItems: ` 6 `
            - ` Array item ` — ` number ` \| ` string `
                - Further nesting: see exact JSON Schema.
- ` oneOf 3 ` — ` object `
    - ` step ` — ` integer ` (required in this object): A whole step of its timeline, 0 to its steps. minimum: ` 0 `
    - ` study ` — ` string ` \| ` integer ` (required in this object): The motion study, by its id or name.
        - ` oneOf 1 ` — ` string `
        - ` oneOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type VisualStyle

` string `

How the model draws: visible (the default), visible\_hidden, shaded, shaded\_visible, shaded\_visible\_hidden or unlit\_visible (assigned colours without lighting, with visible edges). enum: ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden", "unlit_visible"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingScale": {
      "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "DrawingView": {
      "anyOf": [
        {
          "enum": [
            "front",
            "back",
            "top",
            "bottom",
            "left",
            "right",
            "iso_front_right",
            "iso_front_left",
            "iso_back_right",
            "iso_back_left",
            "iso"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "direction": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "up": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "direction",
            "up"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "saved": {
              "type": "string"
            }
          },
          "required": [
            "saved"
          ],
          "type": "object"
        }
      ],
      "description": "Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given); or {saved}: the way the design's named view of that name looks now, without its zoom or perspective."
    },
    "HiddenBodyParam": {
      "additionalProperties": false,
      "description": "One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root\n(`[]`, the default, for the design's own bodies), and its definition's body name, as\n`drawing.view.inspect` lists the bodies a view draws.",
      "properties": {
        "body": {
          "type": "string"
        },
        "path": {
          "default": [],
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "body"
      ],
      "type": "object"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "Shows": {
      "description": "Which bodies the view draws: all (the default, whatever the browser shows) or design (only those the design shows: the browser's eyes on bodies, placements, folders and groups).",
      "enum": [
        "all",
        "design"
      ],
      "type": "string"
    },
    "SourceParam": {
      "additionalProperties": false,
      "description": "What a view draws: occurrence paths from the design's root, each the subtree it places, with\n`[]` for the design's own bodies.",
      "properties": {
        "occurrences": {
          "items": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "type": "array"
        }
      },
      "required": [
        "occurrences"
      ],
      "type": "object"
    },
    "TangentEdges": {
      "description": "Edges where faces meet smoothly: hide (the default) or show.",
      "enum": [
        "hide",
        "show"
      ],
      "type": "string"
    },
    "ViewConfiguration": {
      "description": "Which configuration of the design the view draws: \"active\" (the design's active configuration, as the design is now), or a row of its configuration table by its id (a number, as config.table lists it) or its name (text). \"active\" in any case is the active configuration: choose a row of that name by its id. The view saves the row's id, so a rename keeps it. The design never changes.",
      "oneOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ]
    },
    "ViewExploded": {
      "description": "Which state of the assembly the view draws: \"assembled\" (as the design places its parts), or one of the design's exploded views by its name or id. \"assembled\" in any case is the assembly: choose an exploded view of that name by its id. The design never changes.",
      "oneOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ]
    },
    "ViewPose": {
      "description": "The position of its assembly the view draws: \"designed\" (as the design places its parts), some of the design's joints at values of their own, driven as `joint.drive` drives them (limits, closed loops and motion links alike), or a step of one of its motion studies, driven as `motion.play` drives it. A study step follows the study when it changes. The design never changes.",
      "oneOf": [
        {
          "enum": [
            "designed"
          ],
          "type": "string"
        },
        {
          "items": {
            "additionalProperties": false,
            "properties": {
              "joint": {
                "description": "The joint, by its id or name.",
                "oneOf": [
                  {
                    "type": "string"
                  },
                  {
                    "minimum": 0,
                    "type": "integer"
                  }
                ]
              },
              "values": {
                "description": "Its values in the order `joint.drive` takes them: degrees and millimetres, numbers or expressions.",
                "items": {
                  "oneOf": [
                    {
                      "type": "number"
                    },
                    {
                      "type": "string"
                    }
                  ]
                },
                "maxItems": 6,
                "minItems": 1,
                "type": "array"
              }
            },
            "required": [
              "joint",
              "values"
            ],
            "type": "object"
          },
          "maxItems": 64,
          "minItems": 1,
          "type": "array"
        },
        {
          "additionalProperties": false,
          "properties": {
            "step": {
              "description": "A whole step of its timeline, 0 to its steps.",
              "minimum": 0,
              "type": "integer"
            },
            "study": {
              "description": "The motion study, by its id or name.",
              "oneOf": [
                {
                  "type": "string"
                },
                {
                  "minimum": 0,
                  "type": "integer"
                }
              ]
            }
          },
          "required": [
            "study",
            "step"
          ],
          "type": "object"
        }
      ]
    },
    "VisualStyle": {
      "description": "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible, shaded_visible_hidden or unlit_visible (assigned colours without lighting, with visible edges).",
      "enum": [
        "visible",
        "visible_hidden",
        "shaded",
        "shaded_visible",
        "shaded_visible_hidden",
        "unlit_visible"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.base` takes: the sheet, which way the view looks, its scale and where its\ncentre goes, and each setting it sets itself (a setting left out follows the default).",
  "properties": {
    "configuration": {
      "$ref": "#/$defs/ViewConfiguration",
      "description": "The configuration of the design it draws (the active one when not given)."
    },
    "exploded": {
      "$ref": "#/$defs/ViewExploded",
      "description": "The state of the assembly it draws (assembled when not given)."
    },
    "hide": {
      "description": "Occurrence paths it leaves out, with everything under them (none when not given).",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "hide_bodies": {
      "description": "Bodies of its parts it leaves out, each on its own (none when not given).",
      "items": {
        "$ref": "#/$defs/HiddenBodyParam"
      },
      "type": "array"
    },
    "overlays": {
      "description": "The other positions of its assembly it draws over its own, in phantom lines (none when not given).",
      "items": {
        "$ref": "#/$defs/ViewPose"
      },
      "type": "array"
    },
    "pose": {
      "$ref": "#/$defs/ViewPose",
      "description": "The position of its assembly it draws (designed when not given)."
    },
    "position_mm": {
      "$ref": "#/$defs/Point2",
      "description": "Where its centre goes, in paper millimetres from the sheet's lower-left corner (when not given,\nthe sheet's centre; with its scale fitted, the middle of the room above, below or beside the\ntitle block when that holds it at a larger preset)."
    },
    "reference_hides_model": {
      "type": "boolean"
    },
    "reference_shown_percent": {
      "description": "How far the view's boundary grows from the model's box towards the box that also holds its\nreference parts, each side on its own: 0 to 100 (0 when not given).",
      "format": "double",
      "type": "number"
    },
    "reference_style": {
      "$ref": "#/$defs/VisualStyle"
    },
    "scale": {
      "$ref": "#/$defs/DrawingScale",
      "description": "Its scale. When not given, it follows the sheet's scale if the sheet has one; else it is the\nlargest preset at which it keeps the room two rows of dimensions take to the sheet's drawing\nborder and title block, or 1:1 with nothing to measure, and is saved."
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    },
    "shows": {
      "$ref": "#/$defs/Shows",
      "description": "Which bodies it draws: `all` (the default) or `design`, only those the design shows."
    },
    "source": {
      "$ref": "#/$defs/SourceParam",
      "description": "The occurrence subtrees it draws (every body the design places when not given)."
    },
    "tangent_edges": {
      "$ref": "#/$defs/TangentEdges"
    },
    "thread_symbols": {
      "description": "Whether it draws the design's modeled threads as thread symbols (false when not given).",
      "type": "boolean"
    },
    "view": {
      "$ref": "#/$defs/DrawingView",
      "description": "Which way it looks (front when not given)."
    },
    "visual_style": {
      "$ref": "#/$defs/VisualStyle"
    }
  },
  "required": [
    "sheet"
  ],
  "title": "BaseParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.view.base\`, \`drawing.view.projected\`, \`drawing.view.auxiliary\`, \`drawing.view.flat\` and \`drawing.view.section\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` scale ` | [` ScaleResult `](#output-json-schema-type-scaleresult) | Yes | The scale it draws at: given or fitted for a base or flat pattern view, its parent's for a projected one. |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes | The new view. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` letter ` | ` string \| null ` | No | The letter it was given, placed apart from its projection place. |  |
| ` outside ` | ` array ` of ([` OutsideResult `](#output-json-schema-type-outsideresult)) | No | It, when its boundary leaves the sheet's drawing space; it isn't moved back in. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` warnings ` | ` array ` of (` string `) | No | A projected view lined up on the other side of its parent than the one asked for, or a flat pattern view whose perforations have more holes than a sheet draws. |  |


### Structure: ` outside `

- ` Array item ` — [` OutsideResult `](#output-json-schema-type-outsideresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BoxResult

` object `

A box on the sheet, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OutsideResult

` object `

A view whose boundary leaves its sheet's drawing space, and where it sits.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` unmeasured ` | ` string \| null ` | No | With nothing to measure, why its boundary is the placeholder's, as \`extents.provenance\` names it in \`drawing.view.inspect\`. |  |


#### Output JSON Schema type ScaleResult

` object `

The scale the view was drawn at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` factor ` | ` number ` | Yes |  | format: ` "double" ` |
| ` fitted ` | ` boolean ` | Yes | Whether the scale was worked out to fit the sheet rather than given. |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoxResult": {
      "description": "A box on the sheet, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "OutsideResult": {
      "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
      "properties": {
        "boundary_mm": {
          "$ref": "#/$defs/BoxResult"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unmeasured": {
          "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
          "type": [
            "string",
            "null"
          ]
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "boundary_mm"
      ],
      "type": "object"
    },
    "ScaleResult": {
      "description": "The scale the view was drawn at.",
      "properties": {
        "factor": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fitted": {
          "description": "Whether the scale was worked out to fit the sheet rather than given.",
          "type": "boolean"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "text",
        "factor",
        "fitted"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.view.base`, `drawing.view.projected`, `drawing.view.auxiliary`, `drawing.view.flat` and\n`drawing.view.section` return.",
  "properties": {
    "boundary_mm": {
      "$ref": "#/$defs/BoxResult"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "letter": {
      "description": "The letter it was given, placed apart from its projection place.",
      "type": [
        "string",
        "null"
      ]
    },
    "outside": {
      "description": "It, when its boundary leaves the sheet's drawing space; it isn't moved back in.",
      "items": {
        "$ref": "#/$defs/OutsideResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "scale": {
      "$ref": "#/$defs/ScaleResult",
      "description": "The scale it draws at: given or fitted for a base or flat pattern view, its parent's for a\nprojected one."
    },
    "sheet": {
      "type": "string"
    },
    "view": {
      "description": "The new view.",
      "type": "string"
    },
    "warnings": {
      "description": "A projected view lined up on the other side of its parent than the one asked for, or a flat pattern\nview whose perforations have more holes than a sheet draws.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "view",
    "sheet",
    "scale",
    "boundary_mm"
  ],
  "title": "CreateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name; view?: as drawing.view.snapshot's (front by default); scale?: "paper:model" (default: the sheet's scale when it has one, which the view then follows, else the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block, centred where it goes, or 1:1 with nothing to measure, and saved); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); visual_style?, reference_style?, reference_hides_model?, reference_shown_percent?, tangent_edges?, source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (as drawing.view.snapshot's), exploded?: "assembled" (default) or an exploded view of the design by its name or id, pose?: "designed" (default), [{joint: id or name, values: [as joint.drive takes them]}] or {study: id or name, step: a whole step of its timeline}, overlays?: up to 8 other positions, each as pose takes one, drawn over its own in narrow phantom lines (the parts each moves, visible lines only), configuration?: "active" (default) or a row of the design's configuration table by its name or id, thread_symbols?: true draws the design's modeled threads as thread symbols, from a copy of the design with them uncut (default false; not in a shaded or flat pattern view): settings it sets itself (each left out follows the default) → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?: [it, when its boundary leaves the sheet's drawing space or lies over its title block]}. A view of the drawing's design. One undo step; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.view.base",
  "label": "Base View",
  "panel": "",
  "params": "sheet: id or name; view?: as drawing.view.snapshot's (front by default); scale?: \"paper:model\" (default: the sheet's scale when it has one, which the view then follows, else the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block, centred where it goes, or 1:1 with nothing to measure, and saved); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); visual_style?, reference_style?, reference_hides_model?, reference_shown_percent?, tangent_edges?, source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (as drawing.view.snapshot's), exploded?: \"assembled\" (default) or an exploded view of the design by its name or id, pose?: \"designed\" (default), [{joint: id or name, values: [as joint.drive takes them]}] or {study: id or name, step: a whole step of its timeline}, overlays?: up to 8 other positions, each as pose takes one, drawn over its own in narrow phantom lines (the parts each moves, visible lines only), configuration?: \"active\" (default) or a row of the design's configuration table by its name or id, thread_symbols?: true draws the design's modeled threads as thread symbols, from a copy of the design with them uncut (default false; not in a shaded or flat pattern view): settings it sets itself (each left out follows the default) → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?: [it, when its boundary leaves the sheet's drawing space or lies over its title block]}. A view of the drawing's design. One undo step; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged.",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
