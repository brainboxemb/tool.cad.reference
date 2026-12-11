{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "timeline.reorder_many",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/timeline.reorder_many.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/timeline.reorder_many.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/timeline.reorder_many.json)

## Input JSON Schema

Move several features together to one place in the timeline, as one block that keeps the order the features have there. Refused when a feature that worked would fail, unless \`allow\_errors\` is true.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | [` FeatureListNonEmpty `](#input-json-schema-type-featurelistnonempty) | Yes | The features to move, by id or name: at least one. |  |
| ` position ` | [` SlotNumber `](#input-json-schema-type-slotnumber) | Yes | Where the block goes: the insertion slot among the timeline's features, counted before the block is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a number past the end is the end. |  |
| ` active ` | ` boolean \| null ` | No | True: the moved features end up before the history marker. False: behind it. Other features keep their state. Default: the marker stays where it is. \`null\` is read as absent. |  |
| ` allow_errors ` | ` boolean \| null ` | No | True: make the move even when it breaks features that worked; they are listed in \`broken\`. Default: false, the move is refused. \`null\` is read as absent. |  |


### Referenced types

#### Input JSON Schema type FeatureListNonEmpty

` array ` of ([` FeatureRef `](#input-json-schema-type-featureref))

Features, each by id or name. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` FeatureRef `](#input-json-schema-type-featureref)

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type SlotNumber

` number `

exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureListNonEmpty": {
      "description": "Features, each by id or name.",
      "items": {
        "$ref": "#/$defs/FeatureRef"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "SlotNumber": {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move several features together to one place in the timeline, as one block that keeps the\norder the features have there. Refused when a feature that worked would fail, unless\n`allow_errors` is true.",
  "properties": {
    "active": {
      "description": "True: the moved features end up before the history marker. False: behind it. Other\nfeatures keep their state. Default: the marker stays where it is. `null` is read as\nabsent.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "allow_errors": {
      "description": "True: make the move even when it breaks features that worked; they are listed in `broken`.\nDefault: false, the move is refused. `null` is read as absent.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "features": {
      "$ref": "#/$defs/FeatureListNonEmpty",
      "description": "The features to move, by id or name: at least one."
    },
    "position": {
      "$ref": "#/$defs/SlotNumber",
      "description": "Where the block goes: the insertion slot among the timeline's features, counted before the\nblock is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a\nnumber past the end is the end."
    }
  },
  "required": [
    "features",
    "position"
  ],
  "title": "TimelineReorderManyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.reorder\_many\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` array ` of (` integer `) | Yes | The features moved, by id, in the order they now have. |  |
| ` position ` | ` integer ` | Yes | The slot asked for, at most the number of features the timeline holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` broken ` | ` array \| null ` | No | With \`allow\_errors\`: the features the move broke; empty when it broke none. Absent otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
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
  "description": "What `timeline.reorder_many` returns.",
  "properties": {
    "broken": {
      "description": "With `allow_errors`: the features the move broke; empty when it broke none. Absent\notherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "features": {
      "description": "The features moved, by id, in the order they now have.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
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
    "position": {
      "description": "The slot asked for, at most the number of features the timeline holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "features",
    "position"
  ],
  "title": "TimelineReorderedMany",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features: [id|name], position: insertion slot in the current history; selected features keep their relative order; active?: bool (as timeline.reorder's); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "timeline.reorder_many",
  "label": "Reorder Features",
  "panel": "",
  "params": "features: [id|name], position: insertion slot in the current history; selected features keep their relative order; active?: bool (as timeline.reorder's); refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke",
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
| [0.61.0](../../0.61.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.reorder_many.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/timeline.reorder_many.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.reorder_many.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
