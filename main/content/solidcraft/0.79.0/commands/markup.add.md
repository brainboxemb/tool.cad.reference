{
  "referenceBackend": "solidcraft",
  "referenceCategory": "markup",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "markup.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/markup.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/markup.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/markup.add.json)

## Input JSON Schema

Mark a place in the design with a note. Say what it is on with one of \`face\`, \`edge\`, \`feature\`, \`occurrence\`, \`body\` or \`at\`; with none, the \`view\`, else the one thing selected. Writes only the set beside the design: the design and its undo history stay as they are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes | The note (1 to 4,000 characters). |  |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) | No | A point (mm). Alone: the face of a body it lies on, found exactly, else the point in space. |  |
| ` body ` | ` string \| null ` | No | The body a \`face\` or \`edge\` is on; alone, the body itself; with \`at\`, the face of it the point lies on. | default: ` null ` |
| ` by ` | ` string \| null ` | No | Who marks it: the reviewer. Default: \`agent\`. | default: ` null ` |
| ` edge ` | ` string \| null ` | No | An edge by its name, as \`model.edges\` lists it. With several edges between the same faces, \`at\` says which. | default: ` null ` |
| ` face ` | ` string \| null ` | No | A face by its lasting name, as \`model.faces\` lists it. With \`at\`, the point marked on it, which must lie on the face. Without \`body\`, the one body with a face of that name. | default: ` null ` |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) \| ` null ` | No | A feature of the timeline, by id or name. |  |
| ` occurrence ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | A placed component, by its occurrence path. |  |
| ` set ` | ` string \| null ` | No | The set's file (\`…markups.json\`). Default: the one beside the design's file. | default: ` null ` |
| ` view ` | [` MarkupView `](#input-json-schema-type-markupview) \| ` null ` | No | The camera it was marked from, for Go there. | default: ` null ` |


### Structure: ` feature `

- ` anyOf 1 ` — [` FeatureRef `](#input-json-schema-type-featureref)
- ` anyOf 2 ` — ` null `

### Structure: ` occurrence `

- ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
- ` anyOf 2 ` — ` null `

### Structure: ` view `

- ` anyOf 1 ` — [` MarkupView `](#input-json-schema-type-markupview)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureRef

` integer ` \| ` string `

A feature of the timeline: its id, or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type MarkupView

` object `

The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees), distance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` pitch ` | ` number ` | Yes |  | format: ` "double" ` |
| ` target ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes |  | format: ` "double" ` |
| ` fov ` | ` number ` | No | Default: 0 (orthographic). | default: ` 0.0 `; format: ` "double" ` |


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

A component path: occurrence ids from the top of the assembly down, 1 to 64 of them.

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureRef": {
      "anyOf": [
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A feature of the timeline: its id, or its name."
    },
    "MarkupView": {
      "additionalProperties": false,
      "description": "The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees),\ndistance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).",
      "properties": {
        "distance": {
          "format": "double",
          "type": "number"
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
        "distance"
      ],
      "type": "object"
    },
    "OccurrencePath": {
      "description": "A component path: occurrence ids from the top of the assembly down, 1 to 64 of them.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Mark a place in the design with a note. Say what it is on with one of `face`, `edge`,\n`feature`, `occurrence`, `body` or `at`; with none, the `view`, else the one thing selected.\nWrites only the set beside the design: the design and its undo history stay as they are.",
  "properties": {
    "at": {
      "$ref": "#/$defs/Point3",
      "description": "A point (mm). Alone: the face of a body it lies on, found exactly, else the point in space."
    },
    "body": {
      "default": null,
      "description": "The body a `face` or `edge` is on; alone, the body itself; with `at`, the face of it the\npoint lies on.",
      "type": [
        "string",
        "null"
      ]
    },
    "by": {
      "default": null,
      "description": "Who marks it: the reviewer. Default: `agent`.",
      "type": [
        "string",
        "null"
      ]
    },
    "edge": {
      "default": null,
      "description": "An edge by its name, as `model.edges` lists it. With several edges between the same faces,\n`at` says which.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "default": null,
      "description": "A face by its lasting name, as `model.faces` lists it. With `at`, the point marked on it,\nwhich must lie on the face. Without `body`, the one body with a face of that name.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "A feature of the timeline, by id or name."
    },
    "occurrence": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePath"
        },
        {
          "type": "null"
        }
      ],
      "description": "A placed component, by its occurrence path."
    },
    "set": {
      "default": null,
      "description": "The set's file (`…markups.json`). Default: the one beside the design's file.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "description": "The note (1 to 4,000 characters).",
      "type": "string"
    },
    "view": {
      "anyOf": [
        {
          "$ref": "#/$defs/MarkupView"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The camera it was marked from, for Go there."
    }
  },
  "required": [
    "text"
  ],
  "title": "MarkupAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`markup.add\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | [` MarkupAnchor `](#output-json-schema-type-markupanchor) | Yes |  |  |
| ` found ` | [` MarkupFound `](#output-json-schema-type-markupfound) | Yes |  |  |
| ` guid ` | ` string ` | Yes |  |  |
| ` markup ` | ` integer ` | Yes | The new markup's number. | minimum: ` 0 `; format: ` "uint64" ` |
| ` set ` | ` string ` | Yes | The set's file. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `markup.add`.",
  "properties": {
    "anchor": {
      "$ref": "#/$defs/MarkupAnchor"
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
    "markup": {
      "description": "The new markup's number.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "set": {
      "description": "The set's file.",
      "type": "string"
    }
  },
  "required": [
    "markup",
    "guid",
    "set",
    "anchor",
    "found"
  ],
  "title": "MarkupMade",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
text; face?: name (+ body?); edge?: name (+ body?); body?; at?: [x,y,z] (a point on a face, or in space); feature?; occurrence?: [ids]; view?: {target, yaw, pitch, distance, fov}; by?; set? → markup, guid, anchor, found
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "text",
  "id": "markup.add",
  "label": "Add Markup",
  "panel": "",
  "params": "text; face?: name (+ body?); edge?: name (+ body?); body?; at?: [x,y,z] (a point on a face, or in space); feature?; occurrence?: [ids]; view?: {target, yaw, pitch, distance, fov}; by?; set? → markup, guid, anchor, found",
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
