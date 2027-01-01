{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_detach_image",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_detach_image.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_detach_image.json)

2D drafting \> Images and PDF underlays \> \`drafting\_underlay\_layer\`, \`drafting\_detach\_image\`, \`drafting\_image\_settings\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_detach_image.json)

## Native command JSON Schema

Detaches an image file or a PDF page from a drawing's 2D drafting (mitcad#5219), one undo step: its definition and every image or underlay of it in the spaces and blocks go. Result: drawing, definition, removed (how many images or underlays). Its reference: model\_reference \{"command": "drafting\_detach\_image"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_detach_image" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` image ` | ` string ` | Yes | The image file's or PDF page's name as drafting\_images gives it, or its definition's handle |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_detach_image",
    "drawing": "D1",
    "image": "site"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Detaches an image file or a PDF page from a drawing's 2D drafting (mitcad#5219), one undo step: its definition and every image or underlay of it in the spaces and blocks go. Result: drawing, definition, removed (how many images or underlays). Its reference: model_reference {\"command\": \"drafting_detach_image\"}.",
  "examples": [
    {
      "cmd": "drafting_detach_image",
      "drawing": "D1",
      "image": "site"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_detach_image"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "image": {
      "description": "The image file's or PDF page's name as drafting_images gives it, or its definition's handle",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "image"
  ],
  "title": "drafting_detach_image",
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
