{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_image_settings",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_image_settings.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_image_settings.json)

2D drafting \> Images and PDF underlays \> \`drafting\_underlay\_layer\`, \`drafting\_detach\_image\`, \`drafting\_image\_settings\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_image_settings.json)

## Native command JSON Schema

Sets a drawing's image settings (mitcad#5219), one undo step: image\_frame (IMAGEFRAME) 0 draws no frames, 1 frames shown and plotted, 2 shown and not plotted; underlay\_snaps (PDFOSNAP) lets the object snaps find the PDF underlays' geometry. Result: drawing, image\_frame, underlay\_snaps. Its reference: model\_reference \{"command": "drafting\_image\_settings"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_image_settings" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` image_frame ` | ` integer ` | No | The images' frames | minimum: ` 0 `; maximum: ` 2 ` |
| ` underlay_snaps ` | ` boolean ` | No | The object snaps find the PDF underlays' geometry |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_image_settings",
    "drawing": "D1",
    "image_frame": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a drawing's image settings (mitcad#5219), one undo step: image_frame (IMAGEFRAME) 0 draws no frames, 1 frames shown and plotted, 2 shown and not plotted; underlay_snaps (PDFOSNAP) lets the object snaps find the PDF underlays' geometry. Result: drawing, image_frame, underlay_snaps. Its reference: model_reference {\"command\": \"drafting_image_settings\"}.",
  "examples": [
    {
      "cmd": "drafting_image_settings",
      "drawing": "D1",
      "image_frame": 2
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_image_settings"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "image_frame": {
      "description": "The images' frames",
      "maximum": 2,
      "minimum": 0,
      "type": "integer"
    },
    "underlay_snaps": {
      "description": "The object snaps find the PDF underlays' geometry",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_image_settings",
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
