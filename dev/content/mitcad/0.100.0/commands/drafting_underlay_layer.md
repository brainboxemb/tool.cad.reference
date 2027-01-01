{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_underlay_layer",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_underlay_layer.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_underlay_layer.json)

2D drafting \> Images and PDF underlays \> \`drafting\_underlay\_layer\`, \`drafting\_detach\_image\`, \`drafting\_image\_settings\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_underlay_layer.json)

## Native command JSON Schema

Turns a layer of a PDF underlay's page on or off (mitcad#5219), one undo step; the page's layers: drafting\_images. Result: drawing, handle, layer, on. Its reference: model\_reference \{"command": "drafting\_underlay\_layer"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_underlay_layer" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handle ` | ` string ` | Yes | The PDF underlay, by its handle |  |
| ` layer ` | ` string ` | Yes | A layer of its page, by its name (any case) |  |
| ` on ` | ` boolean ` | Yes | Shown or not |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the underlay is in its paper space; left out, in the model space | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_underlay_layer",
    "drawing": "D1",
    "handle": "2A0",
    "layer": "Text",
    "on": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turns a layer of a PDF underlay's page on or off (mitcad#5219), one undo step; the page's layers: drafting_images. Result: drawing, handle, layer, on. Its reference: model_reference {\"command\": \"drafting_underlay_layer\"}.",
  "examples": [
    {
      "cmd": "drafting_underlay_layer",
      "drawing": "D1",
      "handle": "2A0",
      "layer": "Text",
      "on": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_underlay_layer"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handle": {
      "description": "The PDF underlay, by its handle",
      "type": "string"
    },
    "layer": {
      "description": "A layer of its page, by its name (any case)",
      "type": "string"
    },
    "on": {
      "description": "Shown or not",
      "type": "boolean"
    },
    "sheet": {
      "description": "A sheet (from 0): the underlay is in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handle",
    "layer",
    "on"
  ],
  "title": "drafting_underlay_layer",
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

#### `drafting_underlay_layer`, `drafting_detach_image`, `drafting_image_settings`

```json
{"cmd": "drafting_underlay_layer", "drawing": "D1", "handle": "2B", "layer": "Notes", "on": false}
{"cmd": "drafting_detach_image", "drawing": "D1", "image": "site"}
{"cmd": "drafting_image_settings", "drawing": "D1", "image_frame": 2, "underlay_snaps": true}
```

- `drafting_underlay_layer` turns a layer of an underlay's page off or
  on for that underlay (`ULAYERS`; kept in the underlay's `MITCAD`
  extended data, 1000 `ULAYERS` then the layers changed).
- `drafting_detach_image` takes an image file or PDF page out, by its
  name or its definition's handle, with every image or underlay of it.
- `drafting_image_settings`: `image_frame` (`IMAGEFRAME`: 0 no frames,
  1 shown and plotted, 2 shown and not plotted), `underlay_snaps`
  (`PDFOSNAP`: the object snaps find the underlays' end points, mid
  points, centers and nearest points).
