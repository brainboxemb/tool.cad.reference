{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.view.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.view.open.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/tab.view.open.md)

[Current command](../commands/tab.view.open.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/TabViewKind/enum ` | ` ["model", "sketch", "sheet", "render", "animation"] ` | ` ["model", "sheet", "render", "animation"] ` |
| ` /properties/subject/description ` | ` "The sketch or sheet the view shows (its id, at most 256 bytes); none for the other kinds." ` | ` "Sheet subject: encoded drawing id / encoded sheet id (at most 256 bytes).\nA legacy bare sheet id is accepted when its drawing is unambiguous.\nNone selects the current drawing's first sheet; unused for other kinds." ` |
| ` /properties/window ` | **Not present** | ` {"default": null, "description": "The target window. Defaults to the last focused window.", "format": "uint32", "minimum": 0, "type": ["integer", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/TabViewEdge ` | **Not present** | ` {"description": "Which side of the active view another view is shown on.", "enum": ["left", "right", "top", "bottom"], "type": "string"} ` |
| ` /$defs/TabViewInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/TabViewInfo/properties/subject/description ` | ` "The sketch or sheet it shows, when it shows one." ` | ` "The sheet it shows, when it shows one." ` |
| ` /$defs/TabViewKind/enum ` | ` ["model", "sketch", "sheet", "render", "animation"] ` | ` ["model", "sheet", "render", "animation"] ` |
| ` /$defs/TabViewLayout ` | See value pair 5 | See value pair 5 |
| ` /$defs/TabViewPlacement ` | See value pair 6 | See value pair 6 |
| ` /properties/edge ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/TabViewEdge"}, {"type": "null"}], "description": "The side asked for (`tab.view.beside`)."} `` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/layout ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/TabViewLayout"}, {"type": "null"}], "description": "The layout asked for (`tab.view.layout`)."} `` |
| ` /properties/placement ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/TabViewPlacement"}, {"type": "null"}], "description": "An explicit cell and position asked for by `tab.view.beside`."} `` |
| ` /properties/shown ` | **Not present** | ` {"description": "How many views the window shows together after the call (from the window).", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /properties/window ` | **Not present** | ` {"description": "The window asked for.", "format": "uint32", "minimum": 0, "type": ["integer", "null"]} ` |

#### Value pair 5: ` /$defs/TabViewLayout `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "How the window lays its Model views out side by side.",
  "oneOf": [
    {
      "enum": [
        "side_by_side",
        "stacked"
      ],
      "type": "string"
    },
    {
      "const": "single",
      "description": "One view at a time.",
      "type": "string"
    },
    {
      "const": "large_and_two",
      "description": "One large view and two small ones.",
      "type": "string"
    },
    {
      "const": "grid",
      "description": "Two by two.",
      "type": "string"
    }
  ]
}
```

#### Value pair 6: ` /$defs/TabViewPlacement `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "The destination of a view within the window showing the design.",
  "oneOf": [
    {
      "additionalProperties": false,
      "description": "An empty cell, numbered from zero in reading order.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "kind": {
          "const": "empty",
          "type": "string"
        }
      },
      "required": [
        "kind",
        "index"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "Replace the view in this cell or swap positions if both views are shown.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "const": "replace",
          "type": "string"
        },
        "target": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "kind",
        "target"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "Split this cell and place the view on the given edge.",
      "properties": {
        "edge": {
          "$ref": "#/$defs/TabViewEdge"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "const": "split",
          "type": "string"
        },
        "target": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "kind",
        "target",
        "edge"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
