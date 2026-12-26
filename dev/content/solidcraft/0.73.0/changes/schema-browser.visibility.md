{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.visibility.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.visibility.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ShownItems/description ` | ` "Sketches (id as a number, or name), bodies, construction items, joints or origin items (O, X, Y, Z, XY, XZ, YZ), by name. Text is a name first: a body named 1 is that body; text that names nothing is read as an id." ` | ` "Sketches (id as a number, or name), bodies, construction items, joints, named joint origins or origin items (O, X, Y, Z, XY, XZ, YZ), by name. Text is a name first: a body named 1 is that body; text that names nothing is read as an id." ` |
| ` /$defs/ShownItems/items/anyOf ` | ` [{"maxLength": 256, "minLength": 1, "type": "string"}, {"minimum": 0, "type": "integer"}] ` | ` [{"maxLength": 10000, "minLength": 1, "type": "string"}, {"minimum": 0, "type": "integer"}] ` |
| ` /$defs/ShownJoints/description ` | ` "Joint ids (numbers) or names." ` | ` "Joint ids or names, or named joint origins. A joint takes precedence over an origin of the same name." ` |
| ` /$defs/ShownJoints/items/oneOf ` | **Not present** | ` [{"type": ["number", "string"]}, {"additionalProperties": false, "properties": {"origin": {"minLength": 1, "type": "string"}}, "required": ["origin"], "type": "object"}] ` |
| ` /$defs/ShownJoints/items/type ` | ` ["number", "string"] ` | **Not present** |
| ` /$defs/ShownRoutes ` | **Not present** | ` {"description": "Cable route ids (numbers) or names.", "items": {"type": ["number", "string"]}, "maxItems": 10000, "minItems": 1, "type": "array"} ` |
| ` /$defs/TreeFolderKeys/description ` | `` "Browser folder or group keys: `c0` (the design) or `o:` and the placement's occurrence ids joined by `/`, then `/bodies`, `/sketches`, `/construction`, `/joints`, `/canvases`, `/point_clouds` or `/g` and a group id." `` | `` "Browser folder or group keys: `c0` (the design) or `o:` and the placement's occurrence ids joined by `/`, then `/bodies`, `/sketches`, `/construction`, `/joints`, `/routes`, `/canvases`, `/point_clouds` or `/g` and a group id." `` |
| ` /$defs/VisibilityFolder/description ` | ` "A folder, whole: bodies, sketches, construction, origin, joints or all." ` | ` "A folder, whole: bodies, sketches, construction, origin, joints, routes (cable routes) or all." ` |
| ` /$defs/VisibilityFolder/enum ` | ` ["bodies", "sketches", "construction", "origin", "joints", "all"] ` | ` ["bodies", "sketches", "construction", "origin", "joints", "routes", "all"] ` |
| ` /description ` | See value pair 10 | See value pair 10 |
| ` /properties/contents/description ` | `` "With `tree_folders` of groups or Sketches folders only: also the groups inside them and\nevery item in them, in one step. Default: false." `` | `` "With `tree_folders` of groups, Bodies folders, Sketches folders or the Canvases folder only:\nalso the groups inside them and every item in them, in one step. Default: false." `` |
| ` /properties/folder/description ` | `` "All of a kind: bodies, sketches, construction, origin, joints or all. Showing also shows\nthe browser folders and groups that hold it, and `all` takes in the occurrence hides." `` | `` "All of a kind: bodies, sketches, construction, origin, joints, routes or all. Showing also shows\nthe browser folders and groups that hold it, and `all` takes in the occurrence hides." `` |
| ` /properties/items/description ` | `` "Sketches, bodies, construction items, joints or origin items, by key. With `isolate` and\n`visible: true`: the bodies to keep." `` | `` "Sketches, bodies, construction items, joints, joint origins or origin items, by key. With `isolate` and\n`visible: true`: the bodies to keep." `` |
| ` /properties/joints/description ` | ` "Joints, by id or name: their glyphs (they still constrain and move parts)." ` | `` "Joint glyphs by id or name, and joint origin triads by name. Use `{origin: name}` to select an origin explicitly." `` |
| ` /properties/routes ` | **Not present** | ` {"$ref": "#/$defs/ShownRoutes", "description": "Saved cable routes, by id or name: their centrelines (their Cable bodies stay)."} ` |

#### Value pair 10: ` /description `

**0.61.0**

```json
"Show or hide what is in the Browser: name one kind of target (`items`, `joints`, `features`,\n`folder`, `tree_folders` or `paths`). Saved with the design and undone like any other\nchange; the camera is not. With `isolate`, everything else is hidden; `unisolate` undoes that."
```

**0.73.0**

```json
"Show or hide what is in the Browser: name one kind of target (`items`, `joints`, `routes`,\n`features`, `folder`, `tree_folders` or `paths`). Saved with the design and undone like any other\nchange; the camera is not. With `isolate`, everything else is hidden; `unisolate` undoes that."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/HiddenByFolder ` | See value pair 1 | See value pair 1 |
| ` /$defs/VisibilityState/properties/hidden_joint_origins ` | **Not present** | ` {"description": "Joint origins whose triads are hidden, by name. Present when there are any.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/VisibilityState/properties/hidden_routes ` | **Not present** | ` {"description": "Cable routes whose centrelines are hidden, by id. Present when there are any.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} ` |
| ` /$defs/VisibilityState/properties/hidden_sketch_copies ` | See value pair 4 | See value pair 4 |
| ` /$defs/VisibilityState/properties/hidden_weld_symbols ` | **Not present** | ` {"description": "Welds whose symbols are hidden, by graphic id. Present when there are any.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} ` |
| ` /properties/changed/description ` | See value pair 6 | See value pair 6 |
| ` /properties/hidden_by_folder ` | **Not present** | `` {"description": "The bodies asked to show that stay out of the view because the Browser folder or group they\nare in is hidden. Show that folder (`tree_folders`) to see them.", "items": {"$ref": "#/$defs/HiddenByFolder"}, "type": "array"} `` |

#### Value pair 1: ` /$defs/HiddenByFolder `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 4: ` /$defs/VisibilityState/properties/hidden_sketch_copies `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
}
```

#### Value pair 6: ` /properties/changed/description `

**0.61.0**

```json
"How many targets were changed. Not given by an isolate."
```

**0.73.0**

```json
"How many hide or show settings the call changed (bodies, placements, sketches,\nconstruction and origin items, joints, joint origins, canvases, browser folders and groups), each counted\nonce: a target already hidden or shown as asked is not counted. Not given by an isolate, nor by an\nunisolate that puts back what isolates hid."
```

Native metadata comparison only; runtime compatibility is not verified.
