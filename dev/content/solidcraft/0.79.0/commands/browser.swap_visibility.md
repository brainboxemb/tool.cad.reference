{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.swap_visibility",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.swap_visibility.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.swap_visibility.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.swap_visibility.json)

## Input JSON Schema

\`browser.swap\_visibility\`: the app's Origin preference, for a design that keeps no Origin choice of its own.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin_shown ` | ` boolean \| null ` | No | Whether the design's Origin folder shows while the design keeps no choice of its own (the app's Origin preference); default true. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`browser.swap_visibility`: the app's Origin preference, for a design that keeps no Origin\nchoice of its own.",
  "properties": {
    "origin_shown": {
      "default": null,
      "description": "Whether the design's Origin folder shows while the design keeps no choice of its own\n(the app's Origin preference); default true.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "BrowserSwapParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.visibility\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visibility ` | [` VisibilityState `](#output-json-schema-type-visibilitystate) | Yes | What is hidden and shown now. |  |
| ` visible ` | ` boolean ` | Yes | What was asked for. |  |
| ` changed ` | ` integer \| null ` | No | How many hide or show settings the call changed (bodies, placements, sketches, construction and origin items, joints, joint origins, canvases, browser folders and groups), each counted once: a target already hidden or shown as asked is not counted. Not given by an isolate, nor by an unisolate that puts back what isolates hid. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hidden_by_folder ` | ` array ` of ([` HiddenByFolder `](#output-json-schema-type-hiddenbyfolder)) | No | The bodies asked to show that stay out of the view because the Browser folder or group they are in is hidden. Show that folder (\`tree\_folders\`) to see them. |  |
| ` isolated ` | [` Isolated `](#output-json-schema-type-isolated) \| ` null ` | No | What an isolate kept. Only given by an isolate. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` hidden_by_folder `

- ` Array item ` — [` HiddenByFolder `](#output-json-schema-type-hiddenbyfolder)

### Structure: ` isolated `

- ` anyOf 1 ` — [` Isolated `](#output-json-schema-type-isolated)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type HiddenByFolder

` object `

A body a hidden Browser folder or group keeps out of the view.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` folder ` | ` string ` | Yes | The hidden folder's or group's key, as \`tree\_folders\` takes it (\`c0/bodies\`). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Isolated

` array ` of (` string `) \| ` array ` of (` integer `) \| ` array ` of (` array ` of (` integer `))

What an isolate kept.

- ` anyOf 1 ` — ` array ` of (` string `): The bodies or construction items kept, by name (\`items\`).
    - ` Array item ` — ` string `
- ` anyOf 2 ` — ` array ` of (` integer `): The sketches kept, by id (\`items\`).
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 3 ` — ` array ` of (` array ` of (` integer `)): The placements kept, by occurrence path (\`paths\`).
    - ` Array item ` — ` array ` of (` integer `)
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

#### Output JSON Schema type OpacityState

` object `

How opaque bodies and placements are drawn in the modelling view, where below 100%.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` object ` | No | Bodies by name: percent, 0 to 99. Present when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` placements ` | ` array ` of ([` PlacementOpacityState `](#output-json-schema-type-placementopacitystate)) | No | Placements, each with everything in it. Present when there are any. |  |


#### Output JSON Schema type PlacementOpacityState

` object `

One placement drawn below 100% opacity.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` array ` of (` integer `) | Yes | Its occurrence path. |  |
| ` percent ` | ` integer ` | Yes | Percent, 0 to 99. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type VisibilityState

` object `

What the browser hides and shows, as the design saves it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hidden_bodies ` | ` array ` of (` string `) | Yes | Bodies hidden, by name. |  |
| ` hidden_occurrences ` | ` array ` of (` array ` of (` integer `)) | Yes | Placements hidden with all their descendants, by occurrence path. |  |
| ` hidden_origin ` | ` array ` of (` string `) | Yes | Origin items and construction geometry hidden, by name. |  |
| ` hidden_sketches ` | ` array ` of (` integer `) | Yes | Sketches hidden, by feature id. |  |
| ` shown_sketches ` | ` array ` of (` integer `) | Yes | Finished sketches shown although a feature uses them, by feature id. |  |
| ` disabled_occurrences ` | ` array ` of (` array ` of (` integer `)) | No | Placements turned off with Enable/Disable, by occurrence path. Present when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hidden_folders ` | ` array ` of (` string `) | No | Browser folders and groups hidden themselves, by tree key. Present when there are any. |  |
| ` hidden_joint_origins ` | ` array ` of (` string `) | No | Joint origins whose triads are hidden, by name. Present when there are any. |  |
| ` hidden_joints ` | ` array ` of (` integer `) | No | Joints whose glyphs are hidden, by id. Present when there are any. |  |
| ` hidden_profiles ` | ` array ` of (` integer `) | No | Sketches whose closed profiles are not shaded, by feature id. Present when there are any. |  |
| ` hidden_routes ` | ` array ` of (` integer `) | No | Cable routes whose centrelines are hidden, by id. Present when there are any. |  |
| ` hidden_sketch_copies ` | ` object ` | No | Occurrence paths where a copy of an otherwise shown sketch is hidden, by feature id. |  |
| ` hidden_weld_symbols ` | ` array ` of (` integer `) | No | Welds whose symbols are hidden, by graphic id. Present when there are any. |  |
| ` locked_bodies ` | ` array ` of (` string `) | No | Bodies locked in the browser, by name. Present when there are any. |  |
| ` opacity ` | [` OpacityState `](#output-json-schema-type-opacitystate) | No | The bodies and placements drawn below 100% opacity (\`browser.opacity\`). Present when there are any. |  |
| ` origin_hidden ` | ` boolean \| null ` | No | Whether the Origin folder is hidden. Present when set. |  |
| ` shown_component_origins ` | ` array ` of (` array ` of (` integer `)) | No | Component Origin folders explicitly shown, by occurrence path. Present when there are any. |  |
| ` shown_dimensions ` | ` array ` of (` integer `) | No | Sketches whose dimensions are shown, by feature id. Present when there are any. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "HiddenByFolder": {
      "description": "A body a hidden Browser folder or group keeps out of the view.",
      "properties": {
        "body": {
          "description": "The body, by name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folder": {
          "description": "The hidden folder's or group's key, as `tree_folders` takes it (`c0/bodies`).",
          "type": "string"
        }
      },
      "required": [
        "body",
        "folder"
      ],
      "type": "object"
    },
    "Isolated": {
      "anyOf": [
        {
          "description": "The bodies or construction items kept, by name (`items`).",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "description": "The sketches kept, by id (`items`).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        {
          "description": "The placements kept, by occurrence path (`paths`).",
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
      ],
      "description": "What an isolate kept."
    },
    "OpacityState": {
      "description": "How opaque bodies and placements are drawn in the modelling view, where below 100%.",
      "properties": {
        "bodies": {
          "additionalProperties": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "description": "Bodies by name: percent, 0 to 99. Present when there are any.",
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "placements": {
          "description": "Placements, each with everything in it. Present when there are any.",
          "items": {
            "$ref": "#/$defs/PlacementOpacityState"
          },
          "type": "array"
        }
      },
      "type": "object"
    },
    "PlacementOpacityState": {
      "description": "One placement drawn below 100% opacity.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "Its occurrence path.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "percent": {
          "description": "Percent, 0 to 99.",
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "path",
        "percent"
      ],
      "type": "object"
    },
    "VisibilityState": {
      "description": "What the browser hides and shows, as the design saves it.",
      "properties": {
        "disabled_occurrences": {
          "description": "Placements turned off with Enable/Disable, by occurrence path. Present when there are any.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hidden_bodies": {
          "description": "Bodies hidden, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "hidden_folders": {
          "description": "Browser folders and groups hidden themselves, by tree key. Present when there are any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "hidden_joint_origins": {
          "description": "Joint origins whose triads are hidden, by name. Present when there are any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "hidden_joints": {
          "description": "Joints whose glyphs are hidden, by id. Present when there are any.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "hidden_occurrences": {
          "description": "Placements hidden with all their descendants, by occurrence path.",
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
        "hidden_origin": {
          "description": "Origin items and construction geometry hidden, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "hidden_profiles": {
          "description": "Sketches whose closed profiles are not shaded, by feature id. Present when there are any.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "hidden_routes": {
          "description": "Cable routes whose centrelines are hidden, by id. Present when there are any.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "hidden_sketch_copies": {
          "additionalProperties": false,
          "description": "Occurrence paths where a copy of an otherwise shown sketch is hidden, by feature id.",
          "patternProperties": {
            "^\\d+$": {
              "items": {
                "items": {
                  "format": "uint64",
                  "minimum": 0,
                  "type": "integer"
                },
                "type": "array"
              },
              "type": "array",
              "uniqueItems": true
            }
          },
          "type": "object"
        },
        "hidden_sketches": {
          "description": "Sketches hidden, by feature id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "hidden_weld_symbols": {
          "description": "Welds whose symbols are hidden, by graphic id. Present when there are any.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "locked_bodies": {
          "description": "Bodies locked in the browser, by name. Present when there are any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "opacity": {
          "$ref": "#/$defs/OpacityState",
          "description": "The bodies and placements drawn below 100% opacity (`browser.opacity`). Present when there\nare any."
        },
        "origin_hidden": {
          "description": "Whether the Origin folder is hidden. Present when set.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "shown_component_origins": {
          "description": "Component Origin folders explicitly shown, by occurrence path. Present when there are any.",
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
        "shown_dimensions": {
          "description": "Sketches whose dimensions are shown, by feature id. Present when there are any.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "shown_sketches": {
          "description": "Finished sketches shown although a feature uses them, by feature id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "hidden_bodies",
        "hidden_occurrences",
        "hidden_origin",
        "hidden_sketches",
        "shown_sketches"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.visibility` returns.",
  "properties": {
    "changed": {
      "description": "How many hide or show settings the call changed (bodies, placements, sketches,\nconstruction and origin items, joints, joint origins, canvases, browser folders and groups), each counted\nonce: a target already hidden or shown as asked is not counted. Not given by an isolate, nor by an\nunisolate that puts back what isolates hid.",
      "format": "uint",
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
    "hidden_by_folder": {
      "description": "The bodies asked to show that stay out of the view because the Browser folder or group they\nare in is hidden. Show that folder (`tree_folders`) to see them.",
      "items": {
        "$ref": "#/$defs/HiddenByFolder"
      },
      "type": "array"
    },
    "isolated": {
      "anyOf": [
        {
          "$ref": "#/$defs/Isolated"
        },
        {
          "type": "null"
        }
      ],
      "description": "What an isolate kept. Only given by an isolate."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "visibility": {
      "$ref": "#/$defs/VisibilityState",
      "description": "What is hidden and shown now."
    },
    "visible": {
      "description": "What was asked for.",
      "type": "boolean"
    }
  },
  "required": [
    "visible",
    "visibility"
  ],
  "title": "BrowserVisibilityResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
origin_shown?: bool (whether the design's Origin folder shows while the design keeps no choice of its own: the app's Origin preference; default true). Everything Show All would show (bodies, placements, sketches and their copies on other placements, construction geometry, origin items, joints, cable routes) is hidden if it shows now and shown if it is hidden, in one undo step; what shows is judged with its folders and placements. Ends any Isolate. Run again with nothing changed in between, it puts back the view exactly as it was
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "browser.swap_visibility",
  "label": "Swap Shown and Hidden",
  "panel": "",
  "params": "origin_shown?: bool (whether the design's Origin folder shows while the design keeps no choice of its own: the app's Origin preference; default true). Everything Show All would show (bodies, placements, sketches and their copies on other placements, construction geometry, origin items, joints, cable routes) is hidden if it shows now and shown if it is hidden, in one undo step; what shows is judged with its folders and placements. Ends any Isolate. Run again with nothing changed in between, it puts back the view exactly as it was",
  "ribbon": [],
  "shortcut": "Ctrl+Shift+B",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
