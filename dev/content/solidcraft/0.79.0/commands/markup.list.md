{
  "referenceBackend": "solidcraft",
  "referenceCategory": "markup",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "markup.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/markup.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/markup.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/markup.list.json)

## Input JSON Schema

List a design's review markups, with where each one's face, edge, body, feature or component stands in the model now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` set ` | ` string \| null ` | No | The set's file (\`…markups.json\`). Default: the one beside the design's file. | default: ` null ` |
| ` status ` | ` string \| null ` | No | Only the markups with this status: \`open\`, \`resolved\` or \`rejected\`. Default: all. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List a design's review markups, with where each one's face, edge, body, feature or\ncomponent stands in the model now.",
  "properties": {
    "set": {
      "default": null,
      "description": "The set's file (`…markups.json`). Default: the one beside the design's file.",
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "default": null,
      "description": "Only the markups with this status: `open`, `resolved` or `rejected`. Default: all.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "MarkupListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`markup.list\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` counts ` | [` MarkupCounts `](#output-json-schema-type-markupcounts) | Yes | Over the whole set, whatever \`status\` asked for. |  |
| ` format ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` markups ` | ` array ` of ([` MarkupRow `](#output-json-schema-type-markuprow)) | Yes | In the set's order (oldest first), only those of \`status\` when it was given. |  |
| ` set ` | ` string ` | Yes | The set's file. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` markups `

- ` Array item ` — [` MarkupRow `](#output-json-schema-type-markuprow)

### Referenced types

#### Output JSON Schema type MarkupAnchor

` object `

What a markup is on, as the set keeps it. \`kind\` says which: \`face\` (\`body\`, \`maker\`: the feature that made the body, \`face\`: its lasting name, \`at\`, \`config\`?), \`edge\` (\`body\`, \`maker\`, \`edge\`, \`at\`, \`config\`?), \`body\` (\`body\`, \`maker\`, \`at\`?, \`config\`?), \`feature\` (\`feature\`: its id, \`name\`, \`at\`?), \`occurrence\` (\`path\`, \`name\`, \`at\`?), \`point\` (\`at\`), \`view\` (nothing: the markup's view) or \`unanchored\` (\`why\`, \`given\`?).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes |  |  |
| ` at ` | ` array \| null ` | No | The point marked (mm), where it was then. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string \| null ` | No |  |  |
| ` config ` | ` string \| null ` | No | The configuration active when it was marked. |  |
| ` edge ` | ` string \| null ` | No |  |  |
| ` face ` | ` string \| null ` | No |  |  |
| ` feature ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` given ` | ` string \| null ` | No |  |  |
| ` maker ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | No |  |  |
| ` path ` | ` array \| null ` | No |  |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type MarkupCounts

` object `

How many markups have each status.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` open ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` rejected ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` resolved ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MarkupFound

` object `

Where a markup's anchor stands in the model now. \`state\`: \`anchored\` (there, at \`at\`), \`moved\` (there, now at \`at\`, \`moved\_by\` mm from \`was\`), \`hidden\` (the history marker, a suppression or another configuration leaves it out of the model; still in the design), \`gone\` (deleted or replaced: \`why\` says what it was, in words) or \`unchecked\` (it could not be measured: \`why\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` state ` | ` string ` | Yes |  |  |
| ` at ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` moved_by ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` was ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type MarkupImage

` object `

A picture on a markup.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` by ` | ` string ` | Yes |  |  |
| ` bytes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` file ` | ` string ` | Yes | \`\<guid\>.png\` or \`.jpg\`: the picture's entry in the design. |  |
| ` in_design ` | ` boolean ` | Yes | Whether the design holds the picture's bytes (not after an undo past \`markup.image\`). |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MarkupMessage

` object `

One message of a markup's thread.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` integer ` | Yes | Unix seconds. | minimum: ` 0 `; format: ` "uint64" ` |
| ` by ` | ` string ` | Yes |  |  |
| ` reviewer ` | ` boolean ` | Yes | Written by the markup's maker. |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MarkupOutcome

` object `

Who closed a markup, why and when (Unix seconds).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` by ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MarkupRow

` object `

One markup as \`markup.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | [` MarkupAnchor `](#output-json-schema-type-markupanchor) | Yes |  |  |
| ` by ` | ` string ` | Yes | Who made it: the reviewer. |  |
| ` changed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` found ` | [` MarkupFound `](#output-json-schema-type-markupfound) | Yes |  |  |
| ` guid ` | ` string ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` images ` | ` array ` of ([` MarkupImage `](#output-json-schema-type-markupimage)) | Yes |  |  |
| ` made ` | ` integer ` | Yes | Unix seconds. | minimum: ` 0 `; format: ` "uint64" ` |
| ` note ` | ` string ` | Yes | The thread's first message. |  |
| ` status ` | ` string ` | Yes | \`open\`, \`resolved\` or \`rejected\`. |  |
| ` thread ` | ` array ` of ([` MarkupMessage `](#output-json-schema-type-markupmessage)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` outcome ` | [` MarkupOutcome `](#output-json-schema-type-markupoutcome) \| ` null ` | No |  |  |
| ` view ` | [` MarkupView `](#output-json-schema-type-markupview) \| ` null ` | No |  |  |


#### Output JSON Schema type MarkupView

` object `

The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees), distance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` fov ` | ` number ` | Yes | Default: 0 (orthographic). | default: ` 0.0 `; format: ` "double" ` |
| ` pitch ` | ` number ` | Yes |  | format: ` "double" ` |
| ` target ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "MarkupAnchor": {
      "description": "What a markup is on, as the set keeps it. `kind` says which: `face` (`body`, `maker`: the\nfeature that made the body, `face`: its lasting name, `at`, `config`?), `edge` (`body`,\n`maker`, `edge`, `at`, `config`?), `body` (`body`, `maker`, `at`?, `config`?), `feature`\n(`feature`: its id, `name`, `at`?), `occurrence` (`path`, `name`, `at`?), `point` (`at`),\n`view` (nothing: the markup's view) or `unanchored` (`why`, `given`?).",
      "properties": {
        "at": {
          "description": "The point marked (mm), where it was then.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "body": {
          "type": [
            "string",
            "null"
          ]
        },
        "config": {
          "description": "The configuration active when it was marked.",
          "type": [
            "string",
            "null"
          ]
        },
        "edge": {
          "type": [
            "string",
            "null"
          ]
        },
        "face": {
          "type": [
            "string",
            "null"
          ]
        },
        "feature": {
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
        "given": {
          "type": [
            "string",
            "null"
          ]
        },
        "kind": {
          "type": "string"
        },
        "maker": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        },
        "path": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    "MarkupCounts": {
      "description": "How many markups have each status.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "open": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "rejected": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "resolved": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "open",
        "resolved",
        "rejected"
      ],
      "type": "object"
    },
    "MarkupFound": {
      "description": "Where a markup's anchor stands in the model now. `state`: `anchored` (there, at `at`),\n`moved` (there, now at `at`, `moved_by` mm from `was`), `hidden` (the history marker, a\nsuppression or another configuration leaves it out of the model; still in the design),\n`gone` (deleted or replaced: `why` says what it was, in words) or `unchecked` (it could not be\nmeasured: `why`).",
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "moved_by": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "state": {
          "type": "string"
        },
        "was": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "state"
      ],
      "type": "object"
    },
    "MarkupImage": {
      "description": "A picture on a markup.",
      "properties": {
        "at": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "by": {
          "type": "string"
        },
        "bytes": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "file": {
          "description": "`<guid>.png` or `.jpg`: the picture's entry in the design.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "in_design": {
          "description": "Whether the design holds the picture's bytes (not after an undo past `markup.image`).",
          "type": "boolean"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "file",
        "name",
        "by",
        "at",
        "bytes",
        "in_design"
      ],
      "type": "object"
    },
    "MarkupMessage": {
      "description": "One message of a markup's thread.",
      "properties": {
        "at": {
          "description": "Unix seconds.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "by": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reviewer": {
          "description": "Written by the markup's maker.",
          "type": "boolean"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "by",
        "at",
        "text",
        "reviewer"
      ],
      "type": "object"
    },
    "MarkupOutcome": {
      "description": "Who closed a markup, why and when (Unix seconds).",
      "properties": {
        "at": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "by": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "by",
        "reason",
        "at"
      ],
      "type": "object"
    },
    "MarkupRow": {
      "description": "One markup as `markup.list` gives it.",
      "properties": {
        "anchor": {
          "$ref": "#/$defs/MarkupAnchor"
        },
        "by": {
          "description": "Who made it: the reviewer.",
          "type": "string"
        },
        "changed": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "found": {
          "$ref": "#/$defs/MarkupFound"
        },
        "guid": {
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "images": {
          "items": {
            "$ref": "#/$defs/MarkupImage"
          },
          "type": "array"
        },
        "made": {
          "description": "Unix seconds.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "note": {
          "description": "The thread's first message.",
          "type": "string"
        },
        "outcome": {
          "anyOf": [
            {
              "$ref": "#/$defs/MarkupOutcome"
            },
            {
              "type": "null"
            }
          ]
        },
        "status": {
          "description": "`open`, `resolved` or `rejected`.",
          "type": "string"
        },
        "thread": {
          "items": {
            "$ref": "#/$defs/MarkupMessage"
          },
          "type": "array"
        },
        "view": {
          "anyOf": [
            {
              "$ref": "#/$defs/MarkupView"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "id",
        "guid",
        "status",
        "note",
        "thread",
        "anchor",
        "found",
        "images",
        "by",
        "made",
        "changed"
      ],
      "type": "object"
    },
    "MarkupView": {
      "additionalProperties": false,
      "description": "The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees),\ndistance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).",
      "properties": {
        "distance": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fov": {
          "default": 0.0,
          "description": "Default: 0 (orthographic).",
          "format": "double",
          "type": "number"
        },
        "pitch": {
          "format": "double",
          "type": "number"
        },
        "target": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "yaw": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance",
        "fov"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `markup.list`.",
  "properties": {
    "counts": {
      "$ref": "#/$defs/MarkupCounts",
      "description": "Over the whole set, whatever `status` asked for."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "markups": {
      "description": "In the set's order (oldest first), only those of `status` when it was given.",
      "items": {
        "$ref": "#/$defs/MarkupRow"
      },
      "type": "array"
    },
    "set": {
      "description": "The set's file.",
      "type": "string"
    }
  },
  "required": [
    "set",
    "format",
    "counts",
    "markups"
  ],
  "title": "MarkupList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
set?: path (default: beside the design); status?: open|resolved|rejected → set, counts, markups: [{id, guid, status, note, thread, anchor, found: {state: anchored|moved|gone|hidden|unchecked, at?, was?, moved_by?, why?}, view?, images, by, made, changed, outcome?}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "markup.list",
  "label": "List Markups",
  "panel": "",
  "params": "set?: path (default: beside the design); status?: open|resolved|rejected → set, counts, markups: [{id, guid, status, note, thread, anchor, found: {state: anchored|moved|gone|hidden|unchecked, at?, was?, moved_by?, why?}, view?, images, by, made, changed, outcome?}]",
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
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
