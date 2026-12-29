{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "timeline.edit",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/timeline.edit.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/timeline.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/timeline.edit.json)

## Input JSON Schema

Change a feature's fields: \`set\` is merged into the feature's definition as \`timeline.inspect\` returns it, and the design is rebuilt. The feature's type can't change. When the edited feature fails to build, the call returns that build error.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The feature, by id or name. |  |
| ` set ` | [` SetFields `](#input-json-schema-type-setfields) | Yes | The fields to change. |  |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type SetFields

` object `

The fields to change, merged into the feature's definition as \`timeline.inspect\` returns it, e.g. \{"extent": \{"distance": "30"\}\} for an extrude or \{"angle": "90 deg"\} for a revolve. A dotted key names a nested field (\{"plane.distance": "8 mm"\} is \{"plane": \{"distance": "8 mm"\}\}). Expressions are text, or a number in mm or degrees. A hole's \`direction\` may be \`null\`: it clears the direction, and the hole drills along the normal of the face its position lies on again. A field the definition doesn't have is refused.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "SetFields": {
      "description": "The fields to change, merged into the feature's definition as `timeline.inspect` returns it, e.g. {\"extent\": {\"distance\": \"30\"}} for an extrude or {\"angle\": \"90 deg\"} for a revolve. A dotted key names a nested field ({\"plane.distance\": \"8 mm\"} is {\"plane\": {\"distance\": \"8 mm\"}}). Expressions are text, or a number in mm or degrees. A hole's `direction` may be `null`: it clears the direction, and the hole drills along the normal of the face its position lies on again. A field the definition doesn't have is refused.",
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a feature's fields: `set` is merged into the feature's definition as\n`timeline.inspect` returns it, and the design is rebuilt. The feature's type can't change. When the edited feature fails to build, the call returns\nthat build error.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature, by id or name."
    },
    "set": {
      "$ref": "#/$defs/SetFields",
      "description": "The fields to change."
    }
  },
  "required": [
    "feature",
    "set"
  ],
  "title": "TimelineEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` recomputed ` | ` integer ` | Yes | How many features were rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` restored ` | ` integer ` | Yes | How many features took an earlier result for the same inputs instead of being rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` failing ` | ` array ` of ([` FailingFeature `](#output-json-schema-type-failingfeature)) | No | Features that worked before the edit and now fail. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | That a loft saved leaning off its guide rails follows them after this edit, or that a reduced fillet, kept at the radius an older version saved it with, gets the size this version builds. Absent otherwise. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FailingFeature": {
      "description": "A feature that worked before a change and now fails to build.",
      "properties": {
        "error": {
          "description": "Why it fails.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.edit` returns.",
  "properties": {
    "failing": {
      "description": "Features that worked before the edit and now fail. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/FailingFeature"
      },
      "type": "array"
    },
    "feature": {
      "description": "The feature, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "note": {
      "description": "That a loft saved leaning off its guide rails follows them after this edit, or that a\nreduced fillet, kept at the radius an older version saved it with, gets the size this\nversion builds. Absent otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "recomputed": {
      "description": "How many features were rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "restored": {
      "description": "How many features took an earlier result for the same inputs instead of being rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "feature",
    "recomputed",
    "restored"
  ],
  "title": "TimelineEditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {"extent": {"distance": "30"}} (extrude), {"angle": "90 deg"} (revolve); a dotted key names a nested field ({"plane.distance": "8 mm"} = {"plane": {"distance": "8 mm"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`; a hole's `clearance: null` (or a `thread` given) drops its bolt record: a hole that followed a bolt parameter keeps the size it has now, and a recess its screw head sized is cut at its field's size, without the allowance, as taking the head off in Edit Hole does; a size given (`diameter`, `hole.cb_diameter`, `far.cb_diameter`) is the hole's own, even at the text it had; a change to `name`, `suppressed` or `component` is refused: timeline.rename, timeline.suppress and component.move_features make it} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "timeline.edit",
  "label": "Edit Feature",
  "panel": "",
  "params": "feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {\"extent\": {\"distance\": \"30\"}} (extrude), {\"angle\": \"90 deg\"} (revolve); a dotted key names a nested field ({\"plane.distance\": \"8 mm\"} = {\"plane\": {\"distance\": \"8 mm\"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`; a hole's `clearance: null` (or a `thread` given) drops its bolt record: a hole that followed a bolt parameter keeps the size it has now, and a recess its screw head sized is cut at its field's size, without the allowance, as taking the head off in Edit Hole does; a size given (`diameter`, `hole.cb_diameter`, `far.cb_diameter`) is the hole's own, even at the text it had; a change to `name`, `suppressed` or `component` is refused: timeline.rename, timeline.suppress and component.move_features make it} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail",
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | metadata changed | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
