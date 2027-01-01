{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_set_clip_frame",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_set_clip_frame.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_set_clip_frame.json)

2D drafting \> References clipped, opened and edited \> \`drafting\_set\_clip\_frame\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_set_clip_frame.json)

## Native command JSON Schema

Sets a drawing's clip frame (mitcad#5215), one undo step: whether the boundaries of clipped references are drawn, on the reference's layer: hidden (not shown), plotted (shown and plotted) or shown (shown, not plotted: a new drawing's). Written to and read from DXF and DWG files. Result: drawing, frame. Its reference: model\_reference \{"command": "drafting\_set\_clip\_frame"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_set_clip_frame" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` frame ` | ` string ` | Yes | The clip frame | enum: ` ["hidden", "plotted", "shown"] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_set_clip_frame",
    "drawing": "D1",
    "frame": "plotted"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a drawing's clip frame (mitcad#5215), one undo step: whether the boundaries of clipped references are drawn, on the reference's layer: hidden (not shown), plotted (shown and plotted) or shown (shown, not plotted: a new drawing's). Written to and read from DXF and DWG files. Result: drawing, frame. Its reference: model_reference {\"command\": \"drafting_set_clip_frame\"}.",
  "examples": [
    {
      "cmd": "drafting_set_clip_frame",
      "drawing": "D1",
      "frame": "plotted"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_set_clip_frame"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "frame": {
      "description": "The clip frame",
      "enum": [
        "hidden",
        "plotted",
        "shown"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "frame"
  ],
  "title": "drafting_set_clip_frame",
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

#### `drafting_set_clip_frame`

```json
{"cmd": "drafting_set_clip_frame", "drawing": "D1", "frame": "plotted"}
```

The drawing's clip frame (`hidden`, `plotted` or `shown`), one undo
step. The command line's Clip Frame (`XCLIPFRAME`) sets it by its number.

**Open Reference.** The command line's Open Reference (`XOPEN`, and
External References › Open by name) answers `open`: the absolute path of
the reference's file (a nested reference's own file, picked as Edit
Reference picks one), which the app opens in a tab of its own as File ›
Open opens a `.dxf` or `.dwg` file (a tab opened from it already comes
forward). Refused in words when the file is not found (`The drawing
file of site, plans/site.dxf, is not found.`) or is no drawing file.
