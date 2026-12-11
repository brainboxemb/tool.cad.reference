{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.edit",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.view.edit.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.view.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.view.edit.json)

## Input JSON Schema

What \`drawing.view.edit\` takes: the view, and what to change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` set ` | [` ViewSet `](#input-json-schema-type-viewset) | Yes |  |  |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type Axonometry

` string ` \| ` object `

A pictorial view's axonometry: isometric (the default: its parent's paper x, paper y and depth at one scale), dimetric (ISO 5456-3's: the depth at half, for a view of main importance), or \{scales: \[x, y, depth\]\}, any three scales in proportion (a trimetric view's; each squared at most the other two squared together).

- ` oneOf 1 ` — ` string `: enum: ` ["isometric", "dimetric"] `
- ` oneOf 2 ` — ` object `
    - ` scales ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: exclusiveMinimum: ` 0 `

#### Input JSON Schema type DetailBoundaryParam

` object ` \| ` object `

A detail's region: a circle or a rectangle with its sides along x and y.

- ` oneOf 1 ` — ` object `
    - ` circle ` — ` object ` (required in this object)
        - ` centre ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
        - ` radius ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 2 ` — ` object `
    - ` rectangle ` — ` object ` (required in this object)
        - ` max ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
        - ` min ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)

#### Input JSON Schema type DrawingScale

` string `

The scale as paper:model text, such as "1:2" or "5:1", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type DrawingView

` string ` \| ` object `

Which way the view looks: a named view (front when not given; iso is iso\_front\_right), or \{direction, up, origin?\}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given).

- ` anyOf 1 ` — ` string `: enum: ` ["front", "back", "top", "bottom", "left", "right", "iso_front_right", "iso_front_left", "iso_back_right", "iso_back_left", "iso"] `
- ` anyOf 2 ` — ` object `
    - ` direction ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` up ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

#### Input JSON Schema type DrawingViewId

` string `

A view's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type HiddenBodyParam

` object `

One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root (\`\[\]\`, the default, for the design's own bodies), and its definition's body name, as \`drawing.view.inspect\` lists the bodies a view draws.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | No |  | default: ` [] ` |


#### Input JSON Schema type LabelSet

` object `

The parts of a view's label \`drawing.view.edit\` changes, each only when given (#13044).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` letter ` | ` string ` | No | Its letter: one to three capitals, one no other view of the drawing holds. | default: ` null ` |
| ` name ` | ` string ` | No | A name under its letter's line; "" for none. | default: ` null ` |
| ` offset ` | ` array \| null ` | No | Where its middle sits from the view's centre, in paper millimetres; null puts it back above the view. | default: ` null `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` scale_words ` | ` string ` | No | The words before its scale (\`SCALE\`). | default: ` null ` |
| ` show_letter ` | ` boolean ` | No |  | default: ` null ` |
| ` show_scale ` | ` boolean ` | No | Its scale, shown when it isn't its sheet's. | default: ` null ` |
| ` shown ` | ` boolean ` | No | Whether it is drawn at all: false takes it off the sheet, and the view keeps its letter. | default: ` null ` |
| ` words ` | ` string ` | No | The words before its letter (\`VIEW\`); "" for the letter alone. | default: ` null ` |


#### Input JSON Schema type LineGroup

` string `

An ISO 128 line group, by its wide line in millimetres. enum: ` ["0.25", "0.35", "0.5", "0.7", "1", "1.4", "2"] `


#### Input JSON Schema type PlaceParam

` object ` \| ` object `

Where a saved view's centre sits on its sheet, in paper millimetres.

- ` oneOf 1 ` — ` object `: At this point of the sheet, from its lower-left corner.
    - ` at ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
- ` oneOf 2 ` — ` object `: Lined up with its parent, this far along the free axis (a projected view only).
    - ` aligned ` — ` number ` (required in this object): format: ` "double" `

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

#### Input JSON Schema type ViewSet

` object `

The settings \`drawing.view.edit\` changes, each only when given. For those that can follow the view's parent, \`null\` means follow it (a base view's scale can't: it has no parent; a base view's line group follows its sheet's, then its drawing's).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axonometry ` | [` Axonometry `](#input-json-schema-type-axonometry) | No | A pictorial view's axonometry. | default: ` null ` |
| ` border ` | ` boolean ` | No | Whether a detail view draws its region's outline round itself, thin. | default: ` null ` |
| ` boundary ` | [` DetailBoundaryParam `](#input-json-schema-type-detailboundaryparam) | No | A detail view's region on its parent's plane, in model millimetres (give this or \`boundary\_mm\`). |  |
| ` boundary_mm ` | [` DetailBoundaryParam `](#input-json-schema-type-detailboundaryparam) | No | A detail view's region as drawn round its parent on the sheet, in paper millimetres (give this or \`boundary\`). |  |
| ` configuration ` | [` ViewConfiguration `](#input-json-schema-type-viewconfiguration) \| ` null ` | No | The configuration of the design it draws. |  |
| ` exploded ` | [` ViewExploded `](#input-json-schema-type-viewexploded) \| ` null ` | No | The state of the assembly it draws. |  |
| ` hide ` | ` array \| null ` | No | Occurrence paths it leaves out, with everything under them. | default: ` null ` |
| ` hide_bodies ` | ` array \| null ` | No | Bodies of its parts it leaves out, each on its own. | default: ` null ` |
| ` label ` | [` LabelSet `](#input-json-schema-type-labelset) | No | Its label's parts (a view placed apart from its projection place has one). |  |
| ` line_group ` | [` LineGroup `](#input-json-schema-type-linegroup) \| ` null ` | No | The line group its lines and dimensions are drawn in. |  |
| ` linked ` | ` boolean ` | No | A projected view's display settings (styles, reference parts, tangent edges, line group) all following its parent (true), or all its own, at the values they have now (false). | default: ` null ` |
| ` overlays ` | ` array \| null ` | No | The other positions of its assembly it draws over its own, in phantom lines. |  |
| ` place ` | [` PlaceParam `](#input-json-schema-type-placeparam) | No |  | default: ` null ` |
| ` pose ` | [` ViewPose `](#input-json-schema-type-viewpose) \| ` null ` | No | The position of its assembly it draws. |  |
| ` reference_hides_model ` | ` boolean \| null ` | No |  | default: ` null ` |
| ` reference_shown_percent ` | ` number ` | No | How far the view's boundary grows from the model's box towards the box that also holds its reference parts, each side on its own: 0 to 100. | default: ` null `; format: ` "double" ` |
| ` reference_style ` | [` VisualStyle `](#input-json-schema-type-visualstyle) \| ` null ` | No |  |  |
| ` rotation ` | ` number ` | No | How far it is turned on its sheet about its centre, in degrees anticlockwise (#13044): any angle, kept as 0 up to 360 to 0.01°; 0 turns it back. Its lines, dimensions, notes and balloons turn with it, the way it looks doesn't, and a view lined up with it, or it with its parent, is placed apart where it is. | default: ` null `; format: ` "double" ` |
| ` scale ` | [` DrawingScale `](#input-json-schema-type-drawingscale) \| ` null ` | No |  |  |
| ` shows ` | [` Shows `](#input-json-schema-type-shows) \| ` null ` | No | Which bodies it draws: every one, or only those the design shows. |  |
| ` source ` | [` SourceParam `](#input-json-schema-type-sourceparam) \| ` null ` | No | The occurrence subtrees it draws. |  |
| ` tangent_edges ` | [` TangentEdges `](#input-json-schema-type-tangentedges) \| ` null ` | No |  |  |
| ` view ` | [` DrawingView `](#input-json-schema-type-drawingview) | No | A base view's direction. |  |
| ` visual_style ` | [` VisualStyle `](#input-json-schema-type-visualstyle) \| ` null ` | No |  |  |


#### Input JSON Schema type VisualStyle

` string `

How the model draws: visible (the default), visible\_hidden, shaded, shaded\_visible, shaded\_visible\_hidden or unlit\_visible (assigned colours without lighting, with visible edges). enum: ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden", "unlit_visible"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Axonometry": {
      "description": "A pictorial view's axonometry: isometric (the default: its parent's paper x, paper y and depth at one scale), dimetric (ISO 5456-3's: the depth at half, for a view of main importance), or {scales: [x, y, depth]}, any three scales in proportion (a trimetric view's; each squared at most the other two squared together).",
      "oneOf": [
        {
          "enum": [
            "isometric",
            "dimetric"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "scales": {
              "items": {
                "exclusiveMinimum": 0,
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "scales"
          ],
          "type": "object"
        }
      ]
    },
    "DetailBoundaryParam": {
      "description": "A detail's region: a circle or a rectangle with its sides along x and y.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "circle": {
              "additionalProperties": false,
              "properties": {
                "centre": {
                  "$ref": "#/$defs/Point2"
                },
                "radius": {
                  "format": "double",
                  "type": "number"
                }
              },
              "required": [
                "centre",
                "radius"
              ],
              "type": "object"
            }
          },
          "required": [
            "circle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "rectangle": {
              "additionalProperties": false,
              "properties": {
                "max": {
                  "$ref": "#/$defs/Point2"
                },
                "min": {
                  "$ref": "#/$defs/Point2"
                }
              },
              "required": [
                "min",
                "max"
              ],
              "type": "object"
            }
          },
          "required": [
            "rectangle"
          ],
          "type": "object"
        }
      ]
    },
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
        }
      ],
      "description": "Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given)."
    },
    "DrawingViewId": {
      "description": "A view's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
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
    "LabelSet": {
      "additionalProperties": false,
      "description": "The parts of a view's label `drawing.view.edit` changes, each only when given (#13044).",
      "properties": {
        "letter": {
          "default": null,
          "description": "Its letter: one to three capitals, one no other view of the drawing holds.",
          "type": "string"
        },
        "name": {
          "default": null,
          "description": "A name under its letter's line; \"\" for none.",
          "type": "string"
        },
        "offset": {
          "default": null,
          "description": "Where its middle sits from the view's centre, in paper millimetres; null puts it back above the view.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "scale_words": {
          "default": null,
          "description": "The words before its scale (`SCALE`).",
          "type": "string"
        },
        "show_letter": {
          "default": null,
          "type": "boolean"
        },
        "show_scale": {
          "default": null,
          "description": "Its scale, shown when it isn't its sheet's.",
          "type": "boolean"
        },
        "shown": {
          "default": null,
          "description": "Whether it is drawn at all: false takes it off the sheet, and the view keeps its letter.",
          "type": "boolean"
        },
        "words": {
          "default": null,
          "description": "The words before its letter (`VIEW`); \"\" for the letter alone.",
          "type": "string"
        }
      },
      "type": "object"
    },
    "LineGroup": {
      "description": "An ISO 128 line group, by its wide line in millimetres.",
      "enum": [
        "0.25",
        "0.35",
        "0.5",
        "0.7",
        "1",
        "1.4",
        "2"
      ],
      "type": "string"
    },
    "PlaceParam": {
      "description": "Where a saved view's centre sits on its sheet, in paper millimetres.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "At this point of the sheet, from its lower-left corner.",
          "properties": {
            "at": {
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
            "at"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Lined up with its parent, this far along the free axis (a projected view only).",
          "properties": {
            "aligned": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "aligned"
          ],
          "type": "object"
        }
      ]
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
    "ViewSet": {
      "additionalProperties": false,
      "description": "The settings `drawing.view.edit` changes, each only when given. For those that can follow\nthe view's parent, `null` means follow it (a base view's scale can't: it has no parent; a base\nview's line group follows its sheet's, then its drawing's).",
      "properties": {
        "axonometry": {
          "$ref": "#/$defs/Axonometry",
          "default": null,
          "description": "A pictorial view's axonometry."
        },
        "border": {
          "default": null,
          "description": "Whether a detail view draws its region's outline round itself, thin.",
          "type": "boolean"
        },
        "boundary": {
          "$ref": "#/$defs/DetailBoundaryParam",
          "description": "A detail view's region on its parent's plane, in model millimetres (give this or `boundary_mm`)."
        },
        "boundary_mm": {
          "$ref": "#/$defs/DetailBoundaryParam",
          "description": "A detail view's region as drawn round its parent on the sheet, in paper millimetres (give this\nor `boundary`)."
        },
        "configuration": {
          "anyOf": [
            {
              "$ref": "#/$defs/ViewConfiguration"
            },
            {
              "type": "null"
            }
          ],
          "description": "The configuration of the design it draws."
        },
        "exploded": {
          "anyOf": [
            {
              "$ref": "#/$defs/ViewExploded"
            },
            {
              "type": "null"
            }
          ],
          "description": "The state of the assembly it draws."
        },
        "hide": {
          "default": null,
          "description": "Occurrence paths it leaves out, with everything under them.",
          "items": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "hide_bodies": {
          "default": null,
          "description": "Bodies of its parts it leaves out, each on its own.",
          "items": {
            "$ref": "#/$defs/HiddenBodyParam"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "label": {
          "$ref": "#/$defs/LabelSet",
          "description": "Its label's parts (a view placed apart from its projection place has one)."
        },
        "line_group": {
          "anyOf": [
            {
              "$ref": "#/$defs/LineGroup"
            },
            {
              "type": "null"
            }
          ],
          "description": "The line group its lines and dimensions are drawn in."
        },
        "linked": {
          "default": null,
          "description": "A projected view's display settings (styles, reference parts, tangent edges, line group) all following\nits parent (true), or all its own, at the values they have now (false).",
          "type": "boolean"
        },
        "overlays": {
          "description": "The other positions of its assembly it draws over its own, in phantom lines.",
          "items": {
            "$ref": "#/$defs/ViewPose"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "place": {
          "$ref": "#/$defs/PlaceParam",
          "default": null
        },
        "pose": {
          "anyOf": [
            {
              "$ref": "#/$defs/ViewPose"
            },
            {
              "type": "null"
            }
          ],
          "description": "The position of its assembly it draws."
        },
        "reference_hides_model": {
          "default": null,
          "type": [
            "boolean",
            "null"
          ]
        },
        "reference_shown_percent": {
          "default": null,
          "description": "How far the view's boundary grows from the model's box towards the box that also holds its\nreference parts, each side on its own: 0 to 100.",
          "format": "double",
          "type": "number"
        },
        "reference_style": {
          "anyOf": [
            {
              "$ref": "#/$defs/VisualStyle"
            },
            {
              "type": "null"
            }
          ]
        },
        "rotation": {
          "default": null,
          "description": "How far it is turned on its sheet about its centre, in degrees anticlockwise (#13044): any angle,\nkept as 0 up to 360 to 0.01°; 0 turns it back. Its lines, dimensions, notes and balloons turn with\nit, the way it looks doesn't, and a view lined up with it, or it with its parent, is placed apart\nwhere it is.",
          "format": "double",
          "type": "number"
        },
        "scale": {
          "anyOf": [
            {
              "$ref": "#/$defs/DrawingScale"
            },
            {
              "type": "null"
            }
          ]
        },
        "shows": {
          "anyOf": [
            {
              "$ref": "#/$defs/Shows"
            },
            {
              "type": "null"
            }
          ],
          "description": "Which bodies it draws: every one, or only those the design shows."
        },
        "source": {
          "anyOf": [
            {
              "$ref": "#/$defs/SourceParam"
            },
            {
              "type": "null"
            }
          ],
          "description": "The occurrence subtrees it draws."
        },
        "tangent_edges": {
          "anyOf": [
            {
              "$ref": "#/$defs/TangentEdges"
            },
            {
              "type": "null"
            }
          ]
        },
        "view": {
          "$ref": "#/$defs/DrawingView",
          "description": "A base view's direction."
        },
        "visual_style": {
          "anyOf": [
            {
              "$ref": "#/$defs/VisualStyle"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "type": "object"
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
  "description": "What `drawing.view.edit` takes: the view, and what to change.",
  "properties": {
    "set": {
      "$ref": "#/$defs/ViewSet"
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId"
    }
  },
  "required": [
    "view",
    "set"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.view.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The fields the edit changed. |  |
| ` followers ` | ` array ` of (` string `) | Yes | The other views whose resolved settings changed with it: the views projected from it. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` outside ` | ` array ` of ([` OutsideResult `](#output-json-schema-type-outsideresult)) | No | It and the views lined up with it, when the edit moved it or changed its size and their boundary leaves the sheet's drawing space or lies over its title block; none is moved back in. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` followers `

- ` Array item ` — ` string `

### Structure: ` outside `

- ` Array item ` — [` OutsideResult `](#output-json-schema-type-outsideresult)

### Structure: ` param_warnings `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.view.edit` returns.",
  "properties": {
    "changed": {
      "description": "The fields the edit changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "followers": {
      "description": "The other views whose resolved settings changed with it: the views projected from it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "outside": {
      "description": "It and the views lined up with it, when the edit moved it or changed its size and their\nboundary leaves the sheet's drawing space or lies over its title block; none is moved back in.",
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
    "view": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "changed",
    "followers"
  ],
  "title": "EditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: a saved view's id; set: {scale?, visual_style?, reference_style?, reference_hides_model?, tangent_edges?, line_group?: an ISO 128 line group by its wide line (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (design is refused on a view of a linked design or a flat pattern view) as drawing.view.snapshot's, exploded?, pose?, overlays?, configuration?: as drawing.view.base's: each a value, or null to follow the parent (a base view keeps a scale; a base view's line group follows its sheet's, then its drawing's); reference_shown_percent?; view?: a base view's direction; place?: {at: [x, y]} or {aligned: n}; linked?: a projected view's display settings all following its parent (true) or all its own, as they are now (false); axonometry?: a pictorial view's, as drawing.view.projected takes it; boundary? or boundary_mm?: a detail view's region, as drawing.view.detail takes it; border?: whether a detail view draws its region's outline round itself} → {view, changed: [fields], followers: [the views projected from it whose settings changed with it], outside?: [it and the views lined up with it, when it moved or changed size and their boundary leaves the sheet's drawing space or lies over its title block, none moved back in]}. One undo step; no model is evaluated, but to check a new source, hide or hide_bodies, a view of another configuration evaluates a copy of the design; the design is unchanged.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.view.edit",
  "label": "Edit Drawing View",
  "panel": "",
  "params": "view: a saved view's id; set: {scale?, visual_style?, reference_style?, reference_hides_model?, tangent_edges?, line_group?: an ISO 128 line group by its wide line (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (design is refused on a view of a linked design or a flat pattern view) as drawing.view.snapshot's, exploded?, pose?, overlays?, configuration?: as drawing.view.base's: each a value, or null to follow the parent (a base view keeps a scale; a base view's line group follows its sheet's, then its drawing's); reference_shown_percent?; view?: a base view's direction; place?: {at: [x, y]} or {aligned: n}; linked?: a projected view's display settings all following its parent (true) or all its own, as they are now (false); axonometry?: a pictorial view's, as drawing.view.projected takes it; boundary? or boundary_mm?: a detail view's region, as drawing.view.detail takes it; border?: whether a detail view draws its region's outline round itself} → {view, changed: [fields], followers: [the views projected from it whose settings changed with it], outside?: [it and the views lined up with it, when it moved or changed size and their boundary leaves the sheet's drawing space or lies over its title block, none moved back in]}. One undo step; no model is evaluated, but to check a new source, hide or hide_bodies, a view of another configuration evaluates a copy of the design; the design is unchanged.",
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
| 0.61.0 (current) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/drawing.view.edit.md) | metadata changed | input: modified |
| [0.56.0](../../0.56.0/commands/drawing.view.edit.md) | unchanged | input: modified |
| [0.54.1](../../0.54.1/commands/drawing.view.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.view.edit.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/drawing.view.edit.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/drawing.view.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.view.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.view.edit.md) | unchanged | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/drawing.view.edit.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
