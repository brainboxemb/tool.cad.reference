{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_adjust_image",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_adjust_image.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_adjust_image.json)

2D drafting \> Images and PDF underlays \> \`drafting\_adjust\_image\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_adjust_image.json)

## Native command JSON Schema

Adjusts images and PDF underlays of a drawing's 2D drafting (mitcad#5219), one undo step; what is left out is kept. An image's brightness, contrast and fade are 0 to 100 (50, 50 and 0 as attached) and transparent leaves its background pixels out; an underlay's contrast is 20 to 100, its fade 0 to 80, monochrome draws it in its pen's color. Other entities among the handles are left as they are. Result: drawing, adjusted (how many). Its reference: model\_reference \{"command": "drafting\_adjust\_image"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_adjust_image" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | The images and PDF underlays, by their handles |  |
| ` brightness ` | ` integer ` | No | An image's brightness | minimum: ` 0 `; maximum: ` 100 ` |
| ` contrast ` | ` integer ` | No | An image's contrast, 0 to 100; an underlay's, 20 to 100 | minimum: ` 0 `; maximum: ` 100 ` |
| ` fade ` | ` integer ` | No | An image's fade, 0 to 100; an underlay's, 0 to 80 | minimum: ` 0 `; maximum: ` 100 ` |
| ` monochrome ` | ` boolean ` | No | An underlay drawn in one color |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the entities are in its paper space; left out, in the model space | minimum: ` 0 ` |
| ` transparent ` | ` boolean ` | No | An image's background pixels left out |  |


### Structure: ` handles `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_adjust_image",
    "drawing": "D1",
    "fade": 40,
    "handles": [
      "2A0"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adjusts images and PDF underlays of a drawing's 2D drafting (mitcad#5219), one undo step; what is left out is kept. An image's brightness, contrast and fade are 0 to 100 (50, 50 and 0 as attached) and transparent leaves its background pixels out; an underlay's contrast is 20 to 100, its fade 0 to 80, monochrome draws it in its pen's color. Other entities among the handles are left as they are. Result: drawing, adjusted (how many). Its reference: model_reference {\"command\": \"drafting_adjust_image\"}.",
  "examples": [
    {
      "cmd": "drafting_adjust_image",
      "drawing": "D1",
      "fade": 40,
      "handles": [
        "2A0"
      ]
    }
  ],
  "properties": {
    "brightness": {
      "description": "An image's brightness",
      "maximum": 100,
      "minimum": 0,
      "type": "integer"
    },
    "cmd": {
      "const": "drafting_adjust_image"
    },
    "contrast": {
      "description": "An image's contrast, 0 to 100; an underlay's, 20 to 100",
      "maximum": 100,
      "minimum": 0,
      "type": "integer"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "fade": {
      "description": "An image's fade, 0 to 100; an underlay's, 0 to 80",
      "maximum": 100,
      "minimum": 0,
      "type": "integer"
    },
    "handles": {
      "description": "The images and PDF underlays, by their handles",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "monochrome": {
      "description": "An underlay drawn in one color",
      "type": "boolean"
    },
    "sheet": {
      "description": "A sheet (from 0): the entities are in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    },
    "transparent": {
      "description": "An image's background pixels left out",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handles"
  ],
  "title": "drafting_adjust_image",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

#### `drafting_adjust_image`

```json
{"cmd": "drafting_adjust_image", "drawing": "D1", "handles": ["2A"], "brightness": 60, "contrast": 50, "fade": 30, "transparent": true}
```

- An image's `brightness`, `contrast` and `fade` are 0 to 100 (50, 50
  and 0 as attached); `transparent` leaves its background pixels out
  (`TRANSPARENCY`). An underlay's `contrast` is 20 to 100, its `fade` 0
  to 80, `monochrome` draws it in its pen's color. What is left out is
  kept; other entities among `handles` are left as they are. Result:
  `adjusted` (how many).


## 2D drafting: Quick Select and Image Adjust

The Drawing workspace offers Quick Select and Image Adjust as dialogs
too (app/COMMANDS.md "2D drafting: Quick Select and Image
Adjust"); they run the same commands as the command line's `qselect`,
`imageadjust` and `pdfadjust`:

- **Image Adjust** changes the selected images or PDF underlays with
  `drafting_adjust_image` while its values change (the view shows them at
  once), then merges those steps into one with `merge_undo`; Cancel takes
  them back with `undo` (`keep_redo` false).
