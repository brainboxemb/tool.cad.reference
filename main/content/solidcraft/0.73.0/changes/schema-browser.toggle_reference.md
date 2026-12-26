{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.toggle_reference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-browser.toggle_reference.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.toggle_reference.md)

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
