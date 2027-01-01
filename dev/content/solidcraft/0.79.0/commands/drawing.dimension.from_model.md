{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.from_model",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.dimension.from_model.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.dimension.from_model.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.dimension.from_model.json)

## Input JSON Schema

Bring the model's own dimensions into a view.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` body ` | ` string ` | No | Only dimensions of this body, by name. |  |
| ` feature ` | ` string ` | No | Only this feature's own dimensions and its sketch's, by id or name. |  |
| ` sketch ` | ` string ` | No | Only this sketch's dimensions, by id or name. |  |


### Referenced types

#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Bring the model's own dimensions into a view.",
  "properties": {
    "body": {
      "description": "Only dimensions of this body, by name.",
      "type": "string"
    },
    "feature": {
      "description": "Only this feature's own dimensions and its sketch's, by id or name.",
      "type": "string"
    },
    "sketch": {
      "description": "Only this sketch's dimensions, by id or name.",
      "type": "string"
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    }
  },
  "required": [
    "view"
  ],
  "title": "FromModelParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.dimension.from\_model\` returns, each list in timeline order, then in the sketch's own order of dimensions.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` added ` | ` array ` of ([` Added `](#output-json-schema-type-added)) | Yes |  |  |
| ` skipped ` | ` array ` of ([` Skipped `](#output-json-schema-type-skipped)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` added `

- ` Array item ` — [` Added `](#output-json-schema-type-added)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — [` Skipped `](#output-json-schema-type-skipped)

### Referenced types

#### Output JSON Schema type Added

` object `

A model dimension brought in.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | ` string ` | Yes | The new dimension, by id. |  |
| ` from ` | [` ModelSource `](#output-json-schema-type-modelsource) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ModelSource

` object `

A model dimension: a sketch and its constraint's id, or a feature and its parameter's label.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` SourceKind `](#output-json-schema-type-sourcekind) | Yes |  |  |
| ` constraint ` | ` string \| null ` | No | The constraint's id, for a sketch's dimension. |  |
| ` feature ` | ` integer \| null ` | No | The feature's id, for a feature's parameter. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param ` | ` string \| null ` | No | The parameter's label, for a feature's parameter. |  |
| ` sketch ` | ` integer \| null ` | No | The sketch's feature id, for a sketch's dimension. | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type SkipReason

` "already_shown" ` \| ` "not_supported" ` \| ` "driven" ` \| ` "not_face_on" ` \| ` "not_found" ` \| ` "not_drawn" ` \| ` "unmeasurable" ` \| ` "value_differs" ` \| ` "in_component" `

Why a model dimension wasn't brought in. A closed list, so a script can act on it.

- ` oneOf 1 ` — ` "already_shown" `: A dimension of the drawing already shows it.
- ` oneOf 2 ` — ` "not_supported" `: A kind this command doesn't bring in yet.
- ` oneOf 3 ` — ` "driven" `: A driven (reference) sketch dimension.
- ` oneOf 4 ` — ` "not_face_on" `: The view doesn't look along the sketch's normal.
- ` oneOf 5 ` — ` "not_found" `: What it measures isn't found as one edge, corner or face.
- ` oneOf 6 ` — ` "not_drawn" `: The view doesn't draw its body.
- ` oneOf 7 ` — ` "unmeasurable" `: The view can't measure it so.
- ` oneOf 8 ` — ` "value_differs" `: What it found reads another value.
- ` oneOf 9 ` — ` "in_component" `: A sketch in a component placed through an occurrence.

#### Output JSON Schema type Skipped

` object `

A model dimension left out, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` ModelSource `](#output-json-schema-type-modelsource) | Yes |  |  |
| ` reason ` | [` SkipReason `](#output-json-schema-type-skipreason) | Yes |  |  |
| ` why ` | ` string ` | Yes | Why, in words. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` shown_as ` | ` string \| null ` | No | The dimension that already shows it, by id. |  |


#### Output JSON Schema type SourceKind

` string `

What defines a model dimension. A closed list. enum: ` ["sketch", "feature"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Added": {
      "description": "A model dimension brought in.",
      "properties": {
        "dimension": {
          "description": "The new dimension, by id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/ModelSource"
        }
      },
      "required": [
        "dimension",
        "from"
      ],
      "type": "object"
    },
    "ModelSource": {
      "description": "A model dimension: a sketch and its constraint's id, or a feature and its parameter's label.",
      "properties": {
        "constraint": {
          "description": "The constraint's id, for a sketch's dimension.",
          "type": [
            "string",
            "null"
          ]
        },
        "feature": {
          "description": "The feature's id, for a feature's parameter.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/SourceKind"
        },
        "param": {
          "description": "The parameter's label, for a feature's parameter.",
          "type": [
            "string",
            "null"
          ]
        },
        "sketch": {
          "description": "The sketch's feature id, for a sketch's dimension.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    "SkipReason": {
      "description": "Why a model dimension wasn't brought in. A closed list, so a script can act on it.",
      "oneOf": [
        {
          "const": "already_shown",
          "description": "A dimension of the drawing already shows it.",
          "type": "string"
        },
        {
          "const": "not_supported",
          "description": "A kind this command doesn't bring in yet.",
          "type": "string"
        },
        {
          "const": "driven",
          "description": "A driven (reference) sketch dimension.",
          "type": "string"
        },
        {
          "const": "not_face_on",
          "description": "The view doesn't look along the sketch's normal.",
          "type": "string"
        },
        {
          "const": "not_found",
          "description": "What it measures isn't found as one edge, corner or face.",
          "type": "string"
        },
        {
          "const": "not_drawn",
          "description": "The view doesn't draw its body.",
          "type": "string"
        },
        {
          "const": "unmeasurable",
          "description": "The view can't measure it so.",
          "type": "string"
        },
        {
          "const": "value_differs",
          "description": "What it found reads another value.",
          "type": "string"
        },
        {
          "const": "in_component",
          "description": "A sketch in a component placed through an occurrence.",
          "type": "string"
        }
      ]
    },
    "Skipped": {
      "description": "A model dimension left out, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/ModelSource"
        },
        "reason": {
          "$ref": "#/$defs/SkipReason"
        },
        "shown_as": {
          "description": "The dimension that already shows it, by id.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "description": "Why, in words.",
          "type": "string"
        }
      },
      "required": [
        "from",
        "reason",
        "why"
      ],
      "type": "object"
    },
    "SourceKind": {
      "description": "What defines a model dimension. A closed list.",
      "enum": [
        "sketch",
        "feature"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.dimension.from_model` returns, each list in timeline order, then in the sketch's\nown order of dimensions.",
  "properties": {
    "added": {
      "items": {
        "$ref": "#/$defs/Added"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "items": {
        "$ref": "#/$defs/Skipped"
      },
      "type": "array"
    }
  },
  "required": [
    "added",
    "skipped"
  ],
  "title": "FromModelResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); sketch?: a sketch's id or name (only its dimensions); feature?: a feature's id or name (only its own dimensions and its sketch's); body?: a body's name (only dimensions of features that made a face of it); the filters narrow together → {added: [{dimension, from}], skipped: [{from, reason, why, shown_as?}]}, in timeline order, then the sketch's own order: the model's own dimensions brought into the view as dimensions of the drawing, each placed where drawing.dimension.add places one (they can overlap: nothing is laid out). from is {kind: sketch, sketch, constraint} or {kind: feature, feature, param}. A sketch's Length, Distance, DistanceX, DistanceY, PointLineDistance, Radius, Diameter, SlotOverallLength and Angle come in on a view that sees the sketch face on, found at the sketch's points on the model (a point's distance from a line from its corner to a corner at an end of the line, square to the line; a slot's overall length between the outermost points of its two round ends, not on a section view); its CircleCircleDistance on a view that sees the circles' walls side on, as the distance between a silhouette of each wall its circle's edge bounds, near or far as the distance takes the circles' edges; an extrude's Distance comes in as the distance between its two caps, a box's Length, Width and Height as the distance between its two faces along x, y or z, a fillet's Radius and a hole's Diameter as the radial dimension of a circular edge of that size on a face it made (a hole's on a view that sees that edge edge-on as the diameter between its wall's silhouettes), a cylinder's Height as the distance between its caps and its Radius as a cap edge's radius, or on a side view as its diameter between its silhouettes. Each is kept only when it reads the model dimension's value. One that shows a sketch's dimension shows that one's tolerance, fit or role (sketch.dimension_tolerance) too, and follows it when it changes in the sketch, but only on what was made from that sketch: another feature's hole of the same size on the same axis comes in without it. reason is one of a closed list: already_shown (a dimension of the drawing shows it: shown_as), not_supported, driven (a driven sketch dimension), not_face_on, not_found (no edge, corner or face, or several, at its points), not_drawn (the view doesn't draw its body), unmeasurable, value_differs (what was found reads another value), in_component (a sketch or feature of a placed component, not supported yet). Each model dimension shows once on the drawing: deleting its dimension frees it. One undo step; none when nothing is added.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.from_model",
  "label": "Model Dimensions",
  "panel": "",
  "params": "view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); sketch?: a sketch's id or name (only its dimensions); feature?: a feature's id or name (only its own dimensions and its sketch's); body?: a body's name (only dimensions of features that made a face of it); the filters narrow together → {added: [{dimension, from}], skipped: [{from, reason, why, shown_as?}]}, in timeline order, then the sketch's own order: the model's own dimensions brought into the view as dimensions of the drawing, each placed where drawing.dimension.add places one (they can overlap: nothing is laid out). from is {kind: sketch, sketch, constraint} or {kind: feature, feature, param}. A sketch's Length, Distance, DistanceX, DistanceY, PointLineDistance, Radius, Diameter, SlotOverallLength and Angle come in on a view that sees the sketch face on, found at the sketch's points on the model (a point's distance from a line from its corner to a corner at an end of the line, square to the line; a slot's overall length between the outermost points of its two round ends, not on a section view); its CircleCircleDistance on a view that sees the circles' walls side on, as the distance between a silhouette of each wall its circle's edge bounds, near or far as the distance takes the circles' edges; an extrude's Distance comes in as the distance between its two caps, a box's Length, Width and Height as the distance between its two faces along x, y or z, a fillet's Radius and a hole's Diameter as the radial dimension of a circular edge of that size on a face it made (a hole's on a view that sees that edge edge-on as the diameter between its wall's silhouettes), a cylinder's Height as the distance between its caps and its Radius as a cap edge's radius, or on a side view as its diameter between its silhouettes. Each is kept only when it reads the model dimension's value. One that shows a sketch's dimension shows that one's tolerance, fit or role (sketch.dimension_tolerance) too, and follows it when it changes in the sketch, but only on what was made from that sketch: another feature's hole of the same size on the same axis comes in without it. reason is one of a closed list: already_shown (a dimension of the drawing shows it: shown_as), not_supported, driven (a driven sketch dimension), not_face_on, not_found (no edge, corner or face, or several, at its points), not_drawn (the view doesn't draw its body), unmeasurable, value_differs (what was found reads another value), in_component (a sketch or feature of a placed component, not supported yet). Each model dimension shows once on the drawing: deleting its dimension frees it. One undo step; none when nothing is added.",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
