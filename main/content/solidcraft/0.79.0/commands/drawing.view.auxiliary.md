{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.auxiliary",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.auxiliary.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.auxiliary.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.auxiliary.json)

## Input JSON Schema

What \`drawing.view.auxiliary\` takes: its parent, the edge or the face it looks square to (one of them), the side of its parent it sits on, and where.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` parent ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` edge ` | [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) | No | A straight edge the parent shows as a line: the view looks square to it, so it shows at its true length. |  |
| ` face ` | [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) | No | A flat face the parent shows edge-on: the view looks along its normal, so it shows at its true shape. |  |
| ` mode ` | [` AuxiliaryMode `](#input-json-schema-type-auxiliarymode) | No | \`folded\` (when not given): the view looks square to the edge or along the normal of an edge-on face, as its parent folds. \`along\_reference\`: the view looks along the edge (seen end-on) or square onto the face (at its true shape), whichever way the parent sees it. |  |
| ` place ` | [` PlaceParam `](#input-json-schema-type-placeparam) | No | Where its centre goes: \`\{at: \[x, y\]\}\` only (when not given, lined up with its parent, its boundary a gap past the parent's). |  |
| ` toward ` | ` array ` of (` number `) | No | The side of its parent it sits on, a direction on paper \`\[dx, dy\]\` (when not given, the side away from the middle of what the parent shows). | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` toward `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type AuxiliaryMode

` "folded" ` \| ` "along_reference" `

How an auxiliary view looks at the edge or face it is given.

- ` oneOf 1 ` — ` "folded" `: Folded from its parent, square to the edge or along an edge-on face's normal.
- ` oneOf 2 ` — ` "along_reference" `: Looking along the edge or the face's normal.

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

#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


#### Input JSON Schema type PlaceParam

` object ` \| ` object `

Where a saved view's centre sits on its sheet, in paper millimetres.

- ` oneOf 1 ` — ` object `: At this point of the sheet, from its lower-left corner.
    - ` at ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
- ` oneOf 2 ` — ` object `: Lined up with its parent, this far along the free axis (a projected view only).
    - ` aligned ` — ` number ` (required in this object): format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AuxiliaryMode": {
      "description": "How an auxiliary view looks at the edge or face it is given.",
      "oneOf": [
        {
          "const": "folded",
          "description": "Folded from its parent, square to the edge or along an edge-on face's normal.",
          "type": "string"
        },
        {
          "const": "along_reference",
          "description": "Looking along the edge or the face's normal.",
          "type": "string"
        }
      ]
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
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.auxiliary` takes: its parent, the edge or the face it looks square to (one of\nthem), the side of its parent it sits on, and where.",
  "properties": {
    "edge": {
      "$ref": "#/$defs/DrawingDimensionEdge",
      "description": "A straight edge the parent shows as a line: the view looks square to it, so it shows at its\ntrue length."
    },
    "face": {
      "$ref": "#/$defs/DrawingDimensionFace",
      "description": "A flat face the parent shows edge-on: the view looks along its normal, so it shows at its true\nshape."
    },
    "mode": {
      "$ref": "#/$defs/AuxiliaryMode",
      "description": "`folded` (when not given): the view looks square to the edge or along the normal of an\nedge-on face, as its parent folds. `along_reference`: the view looks along the edge (seen\nend-on) or square onto the face (at its true shape), whichever way the parent sees it."
    },
    "parent": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    },
    "place": {
      "$ref": "#/$defs/PlaceParam",
      "description": "Where its centre goes: `{at: [x, y]}` only (when not given, lined up with its parent, its\nboundary a gap past the parent's)."
    },
    "toward": {
      "description": "The side of its parent it sits on, a direction on paper `[dx, dy]` (when not given, the side\naway from the middle of what the parent shows).",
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
    "parent"
  ],
  "title": "AuxiliaryParams",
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
parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); mode?: folded (default) or along_reference: the view looks along the edge (seen end-on) or square onto the face (at its true shape, whichever way the parent sees them) and saves the direction it looks; toward? then defaults to the side of the parent the view is seen from, and is refused when the view looks along the parent's own axis; edge?: a straight edge the parent shows as a line, as drawing.dimension.add takes one (a point on it [x, y, z], {point} or {body, index}, with path?): the view looks square to it, so it shows at its true length; face?: a flat face the parent shows edge-on, given as an edge is: the view looks along its normal, so it shows at its true shape (give one of edge and face); toward?: [dx, dy], the side of the parent it sits on, a direction on the parent's paper (default: the side away from the middle of what the parent shows); place?: {at: [x, y]} (default: unfolded from its parent, so each point lines up with the parent across the fold line, and moved along its side until its boundary is 20 mm past the parent's; where that shares paper with another view on the sheet or leaves its drawing space, moved on along its side, away from the parent and never along the fold line, past the views in its way, 20 mm past each; with no clear place that way it stays where it unfolds, for drawing.check to list) → {view, sheet: its parent's, scale: its parent's, boundary_mm, outside?}. It saves only its side, not the edge or face; its scale and display settings follow its parent. Refused: an edge that isn't straight or that the parent shows end-on, a face that isn't flat or that the parent doesn't show edge-on (with its angle), a side along the fold line, a pictorial or flat pattern parent. One undo step; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.view.auxiliary",
  "label": "Auxiliary View",
  "panel": "",
  "params": "parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); mode?: folded (default) or along_reference: the view looks along the edge (seen end-on) or square onto the face (at its true shape, whichever way the parent sees them) and saves the direction it looks; toward? then defaults to the side of the parent the view is seen from, and is refused when the view looks along the parent's own axis; edge?: a straight edge the parent shows as a line, as drawing.dimension.add takes one (a point on it [x, y, z], {point} or {body, index}, with path?): the view looks square to it, so it shows at its true length; face?: a flat face the parent shows edge-on, given as an edge is: the view looks along its normal, so it shows at its true shape (give one of edge and face); toward?: [dx, dy], the side of the parent it sits on, a direction on the parent's paper (default: the side away from the middle of what the parent shows); place?: {at: [x, y]} (default: unfolded from its parent, so each point lines up with the parent across the fold line, and moved along its side until its boundary is 20 mm past the parent's; where that shares paper with another view on the sheet or leaves its drawing space, moved on along its side, away from the parent and never along the fold line, past the views in its way, 20 mm past each; with no clear place that way it stays where it unfolds, for drawing.check to list) → {view, sheet: its parent's, scale: its parent's, boundary_mm, outside?}. It saves only its side, not the edge or face; its scale and display settings follow its parent. Refused: an edge that isn't straight or that the parent shows end-on, a face that isn't flat or that the parent doesn't show edge-on (with its angle), a side along the fold line, a pictorial or flat pattern parent. One undo step; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged.",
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
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
