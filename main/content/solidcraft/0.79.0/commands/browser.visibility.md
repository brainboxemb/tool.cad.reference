{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.visibility",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.visibility.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.visibility.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.visibility.json)

## Input JSON Schema

Show or hide what is in the Browser: name one kind of target (\`items\`, \`joints\`, \`routes\`, \`features\`, \`folder\`, \`tree\_folders\` or \`paths\`). Saved with the design and undone like any other change; the camera is not. With \`isolate\`, everything else is hidden; \`unisolate\` undoes that.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visible ` | [` Visible `](#input-json-schema-type-visible) | Yes |  |  |
| ` contents ` | ` boolean \| null ` | No | With \`tree\_folders\` of groups, Bodies folders, Sketches folders or the Canvases folder only: also the groups inside them and every item in them, in one step. Default: false. | default: ` null ` |
| ` features ` | [` ShownFeatures `](#input-json-schema-type-shownfeatures) | No | Features, by id or name: the bodies they made. Sketches go in \`items\`. |  |
| ` folder ` | [` VisibilityFolder `](#input-json-schema-type-visibilityfolder) \| ` null ` | No | All of a kind: bodies, sketches, construction, origin, joints, routes or all. Showing also shows the browser folders and groups that hold it, and \`all\` takes in the occurrence hides. With \`paths\` and \`visible: true\`, \`bodies\` shows every body in those placements and leaves the rest as it is. |  |
| ` isolate ` | ` boolean \| null ` | No | With \`visible: true\`. With \`paths\`, or \`items\` of bodies: show only those and hide everything else, other placements as placements. With \`items\` that are all sketches or all construction items: hide the others in that Browser folder of their component, and nothing else. Default: false. | default: ` null ` |
| ` items ` | [` ShownItems `](#input-json-schema-type-shownitems) | No | Sketches, bodies, construction items, joints, joint origins or origin items, by key. With \`isolate\` and \`visible: true\`: the bodies, sketches or construction items to keep, all of one kind. |  |
| ` joints ` | [` ShownJoints `](#input-json-schema-type-shownjoints) | No | Joint glyphs by id or name, and joint origin triads by name. Use \`\{origin: name\}\` to select an origin explicitly. |  |
| ` path ` | [` PlacementPath `](#input-json-schema-type-placementpath) \| ` null ` | No | With \`features\`: only the bodies of this placement, which must be one of the features' component. |  |
| ` paths ` | [` PlacementPaths `](#input-json-schema-type-placementpaths) | No | Exact placements and their descendants, each by its occurrence ids. Hiding one and showing it again leaves the bodies hidden one by one below it hidden. Showing one that is not hidden itself, or whose bodies are all hidden, shows them too. |  |
| ` routes ` | [` ShownRoutes `](#input-json-schema-type-shownroutes) | No | Saved cable routes, by id or name: their centrelines (their Cable bodies stay). |  |
| ` tree_folders ` | [` TreeFolderKeys `](#input-json-schema-type-treefolderkeys) | No | The folders or groups themselves, by tree key; their items keep their own state. |  |
| ` unisolate ` | ` boolean \| null ` | No | With \`visible: true\` and no target: put back what the Isolates since the last Unisolate hid, leaving changes made since alone; with none in effect, show every body and placement (as \`folder: bodies\`), leaving sketches, construction items and joints as they are. Default: false. | default: ` null ` |


### Structure: ` folder `

- ` anyOf 1 ` — [` VisibilityFolder `](#input-json-schema-type-visibilityfolder)
- ` anyOf 2 ` — ` null `

### Structure: ` path `

- ` anyOf 1 ` — [` PlacementPath `](#input-json-schema-type-placementpath)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FoldPath

` array ` of (` integer `)

A placement, by the occurrence ids from the design down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type PlacementPath

` array ` of (` integer `)

A placement, by the occurrence ids from the design down. minItems: ` 0 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type PlacementPaths

` array ` of ([` FoldPath `](#input-json-schema-type-foldpath))

Placements, each by the occurrence ids from the design down; each with its descendants. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` FoldPath `](#input-json-schema-type-foldpath)

#### Input JSON Schema type ShownFeatures

` array ` of (` string ` \| ` integer `)

Feature ids or names. maxItems: ` 10000 `

- ` Array item ` — ` string ` \| ` integer `
    - ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 256 `
    - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type ShownItems

` array ` of (` string ` \| ` integer `)

Sketches (id as a number, or name), bodies, construction items, joints, named joint origins or origin items (O, X, Y, Z, XY, XZ, YZ), by name. Text is a name first: a body named 1 is that body; text that names nothing is read as an id. maxItems: ` 10000 `

- ` Array item ` — ` string ` \| ` integer `
    - ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 10000 `
    - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type ShownJoints

` array ` of (` number \| string ` \| ` object `)

Joint ids or names, or named joint origins. A joint takes precedence over an origin of the same name. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — ` number \| string ` \| ` object `
    - ` oneOf 1 ` — ` number \| string `
    - ` oneOf 2 ` — ` object `
        - ` origin ` — ` string ` (required in this object): minLength: ` 1 `

#### Input JSON Schema type ShownRoutes

` array ` of (` number \| string `)

Cable route ids (numbers) or names. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — ` number \| string `

#### Input JSON Schema type TreeFolderKeys

` array ` of (` string `)

Browser folder or group keys: \`c0\` (the design) or \`o:\` and the placement's occurrence ids joined by \`/\`, then \`/bodies\`, \`/sketches\`, \`/construction\`, \`/joints\`, \`/routes\`, \`/canvases\`, \`/point\_clouds\` or \`/g\` and a group id. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — ` string `: maxLength: ` 2048 `

#### Input JSON Schema type VisibilityFolder

` string `

A folder, whole: bodies, sketches, construction, origin, joints, routes (cable routes) or all. enum: ` ["bodies", "sketches", "construction", "origin", "joints", "routes", "all"] `


#### Input JSON Schema type Visible

` boolean `

true to show, false to hide.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FoldPath": {
      "description": "A placement, by the occurrence ids from the design down.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "PlacementPath": {
      "description": "A placement, by the occurrence ids from the design down.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 0,
      "type": "array"
    },
    "PlacementPaths": {
      "description": "Placements, each by the occurrence ids from the design down; each with its descendants.",
      "items": {
        "$ref": "#/$defs/FoldPath"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "ShownFeatures": {
      "description": "Feature ids or names.",
      "items": {
        "anyOf": [
          {
            "maxLength": 256,
            "minLength": 1,
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "ShownItems": {
      "description": "Sketches (id as a number, or name), bodies, construction items, joints, named joint origins or origin items (O, X, Y, Z, XY, XZ, YZ), by name. Text is a name first: a body named 1 is that body; text that names nothing is read as an id.",
      "items": {
        "anyOf": [
          {
            "maxLength": 10000,
            "minLength": 1,
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "ShownJoints": {
      "description": "Joint ids or names, or named joint origins. A joint takes precedence over an origin of the same name.",
      "items": {
        "oneOf": [
          {
            "type": [
              "number",
              "string"
            ]
          },
          {
            "additionalProperties": false,
            "properties": {
              "origin": {
                "minLength": 1,
                "type": "string"
              }
            },
            "required": [
              "origin"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "ShownRoutes": {
      "description": "Cable route ids (numbers) or names.",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "TreeFolderKeys": {
      "description": "Browser folder or group keys: `c0` (the design) or `o:` and the placement's occurrence ids joined by `/`, then `/bodies`, `/sketches`, `/construction`, `/joints`, `/routes`, `/canvases`, `/point_clouds` or `/g` and a group id.",
      "items": {
        "maxLength": 2048,
        "type": "string"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "VisibilityFolder": {
      "description": "A folder, whole: bodies, sketches, construction, origin, joints, routes (cable routes) or all.",
      "enum": [
        "bodies",
        "sketches",
        "construction",
        "origin",
        "joints",
        "routes",
        "all"
      ],
      "type": "string"
    },
    "Visible": {
      "description": "true to show, false to hide.",
      "type": "boolean"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide what is in the Browser: name one kind of target (`items`, `joints`, `routes`,\n`features`, `folder`, `tree_folders` or `paths`). Saved with the design and undone like any other\nchange; the camera is not. With `isolate`, everything else is hidden; `unisolate` undoes that.",
  "properties": {
    "contents": {
      "default": null,
      "description": "With `tree_folders` of groups, Bodies folders, Sketches folders or the Canvases folder only:\nalso the groups inside them and every item in them, in one step. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "features": {
      "$ref": "#/$defs/ShownFeatures",
      "description": "Features, by id or name: the bodies they made. Sketches go in `items`."
    },
    "folder": {
      "anyOf": [
        {
          "$ref": "#/$defs/VisibilityFolder"
        },
        {
          "type": "null"
        }
      ],
      "description": "All of a kind: bodies, sketches, construction, origin, joints, routes or all. Showing also shows\nthe browser folders and groups that hold it, and `all` takes in the occurrence hides. With `paths` and\n`visible: true`, `bodies` shows every body in those placements and leaves the rest as it is."
    },
    "isolate": {
      "default": null,
      "description": "With `visible: true`. With `paths`, or `items` of bodies: show only those and hide\neverything else, other placements as placements. With `items` that are all sketches or all\nconstruction items: hide the others in that Browser folder of their component, and nothing\nelse. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "items": {
      "$ref": "#/$defs/ShownItems",
      "description": "Sketches, bodies, construction items, joints, joint origins or origin items, by key. With `isolate` and\n`visible: true`: the bodies, sketches or construction items to keep, all of one kind."
    },
    "joints": {
      "$ref": "#/$defs/ShownJoints",
      "description": "Joint glyphs by id or name, and joint origin triads by name. Use `{origin: name}` to select an origin explicitly."
    },
    "path": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlacementPath"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `features`: only the bodies of this placement, which must be one of the features'\ncomponent."
    },
    "paths": {
      "$ref": "#/$defs/PlacementPaths",
      "description": "Exact placements and their descendants, each by its occurrence ids. Hiding one and showing\nit again leaves the bodies hidden one by one below it hidden. Showing one that is not\nhidden itself, or whose bodies are all hidden, shows them too."
    },
    "routes": {
      "$ref": "#/$defs/ShownRoutes",
      "description": "Saved cable routes, by id or name: their centrelines (their Cable bodies stay)."
    },
    "tree_folders": {
      "$ref": "#/$defs/TreeFolderKeys",
      "description": "The folders or groups themselves, by tree key; their items keep their own state."
    },
    "unisolate": {
      "default": null,
      "description": "With `visible: true` and no target: put back what the Isolates since the last Unisolate\nhid, leaving changes made since alone; with none in effect, show every body and placement\n(as `folder: bodies`), leaving sketches, construction items and joints as they are.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "visible": {
      "$ref": "#/$defs/Visible"
    }
  },
  "required": [
    "visible"
  ],
  "title": "BrowserVisibilityParams",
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
visible: bool; items?: [sketch id (a number) or name | body name | construction name | joint name | joint origin name | O|X|Y|Z|XY|XZ|YZ] (text is a name first, so a body named 1 is that body; text that names nothing is read as an id); or joints?: [joint id or name | joint origin name | {origin: name}] (glyphs only. A joint takes precedence over a joint origin of the same name); or routes?: [cable route id or name] (their centrelines; their Cable bodies stay as they are); or features?: [feature id or name] (the bodies they made; path?: [occurrence ids] for only that placement's); or folder?: bodies|sketches|construction|origin|joints|routes|all (all of it; showing also shows its browser folders and groups, and `all` takes in the occurrence hides too); or tree_folders?: [browser folder or group key: c0/bodies, o:4/sketches, o:4/origin, c0/g7, c0/joints, o:4/joints (the joints a subassembly owns), c0/routes, c0/canvases, c0/point_clouds, c0/annotations, or one kind in it: c0/annotations/dimensions|frames|datums|notes|welds, or one weld's symbol: c0/annotations/welds/<weld id>] (the folder or group itself: its items keep their own state; component origin items use o:4/origin/XY etc. in items), contents?: bool (with tree_folders of groups, Bodies folders, Sketches folders or the Canvases folder only, such as c0/g7, c0/bodies, o:4/sketches or c0/canvases: also the groups inside them and every item in them, in one step); or paths?: [[occurrence ids]] (exact placements and descendants: hiding and then showing one leaves the bodies hidden one by one below it hidden; showing one that is not hidden itself, or whose bodies are all hidden one by one, shows them), isolate?: bool (with visible:true. With paths or items of bodies: everything else is hidden, other placements as placements. With items that are all sketches, or all construction items: the others in that Browser folder of the component are hidden and nothing else changes); or unisolate?: bool (with visible:true and no target: put back what the isolates since the last unisolate hid, or with none in effect show every body and placement, as folder:bodies does; sketches, construction items and joints stay as they are). A sketch a feature uses is not drawn: the sketch of solid.extrude, solid.revolve, solid.cell_grid, solid.living_hinge, sheet.tab or sheet.bead, of solid.hole at sketch points (not single:true), of sheet.flange as a base or contour flange or as its profile, or of sheet.perforate's outline. A hidden component, Sketches folder or group hides every sketch in it, used or not. Otherwise the sketch just before the history marker is drawn anyway, unless it was hidden with items. Showing a used sketch with items keeps it drawn until it is hidden. Saved with the design and undone like any other change (the camera is not). → changed: how many hide or show settings really changed (a body, placement, sketch, construction or origin item, joint, joint origin, cable route, canvas, folder or group already as asked is not counted; not given by an isolate); hidden_by_folder?: [{body, folder}] (bodies asked to show that a hidden browser folder or group still hides; show it with tree_folders)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "browser.visibility",
  "label": "Show/Hide",
  "panel": "",
  "params": "visible: bool; items?: [sketch id (a number) or name | body name | construction name | joint name | joint origin name | O|X|Y|Z|XY|XZ|YZ] (text is a name first, so a body named 1 is that body; text that names nothing is read as an id); or joints?: [joint id or name | joint origin name | {origin: name}] (glyphs only. A joint takes precedence over a joint origin of the same name); or routes?: [cable route id or name] (their centrelines; their Cable bodies stay as they are); or features?: [feature id or name] (the bodies they made; path?: [occurrence ids] for only that placement's); or folder?: bodies|sketches|construction|origin|joints|routes|all (all of it; showing also shows its browser folders and groups, and `all` takes in the occurrence hides too); or tree_folders?: [browser folder or group key: c0/bodies, o:4/sketches, o:4/origin, c0/g7, c0/joints, o:4/joints (the joints a subassembly owns), c0/routes, c0/canvases, c0/point_clouds, c0/annotations, or one kind in it: c0/annotations/dimensions|frames|datums|notes|welds, or one weld's symbol: c0/annotations/welds/<weld id>] (the folder or group itself: its items keep their own state; component origin items use o:4/origin/XY etc. in items), contents?: bool (with tree_folders of groups, Bodies folders, Sketches folders or the Canvases folder only, such as c0/g7, c0/bodies, o:4/sketches or c0/canvases: also the groups inside them and every item in them, in one step); or paths?: [[occurrence ids]] (exact placements and descendants: hiding and then showing one leaves the bodies hidden one by one below it hidden; showing one that is not hidden itself, or whose bodies are all hidden one by one, shows them), isolate?: bool (with visible:true. With paths or items of bodies: everything else is hidden, other placements as placements. With items that are all sketches, or all construction items: the others in that Browser folder of the component are hidden and nothing else changes); or unisolate?: bool (with visible:true and no target: put back what the isolates since the last unisolate hid, or with none in effect show every body and placement, as folder:bodies does; sketches, construction items and joints stay as they are). A sketch a feature uses is not drawn: the sketch of solid.extrude, solid.revolve, solid.cell_grid, solid.living_hinge, sheet.tab or sheet.bead, of solid.hole at sketch points (not single:true), of sheet.flange as a base or contour flange or as its profile, or of sheet.perforate's outline. A hidden component, Sketches folder or group hides every sketch in it, used or not. Otherwise the sketch just before the history marker is drawn anyway, unless it was hidden with items. Showing a used sketch with items keeps it drawn until it is hidden. Saved with the design and undone like any other change (the camera is not). → changed: how many hide or show settings really changed (a body, placement, sketch, construction or origin item, joint, joint origin, cable route, canvas, folder or group already as asked is not counted; not given by an isolate); hidden_by_folder?: [{body, folder}] (bodies asked to show that a hidden browser folder or group still hides; show it with tree_folders)",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
