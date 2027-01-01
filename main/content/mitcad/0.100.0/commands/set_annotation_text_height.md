{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_annotation_text_height",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_annotation_text_height.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_annotation_text_height.json)

Annotations' height, colour and placement \> \`set\_annotation\_text\_height\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_annotation_text_height.json)

## Native command JSON Schema

Sets the height of the annotations' texts in the design. Its reference: model\_reference \{"command": "set\_annotation\_text\_height"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_annotation_text_height" ` | Yes |  |  |
| ` text_height ` | ` number \| null ` | No | mm, or null (left out) for the automatic height by the size of what is annotated | minimum: ` 0.1 `; maximum: ` 1000 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_annotation_text_height",
    "text_height": 3.5
  },
  {
    "cmd": "set_annotation_text_height",
    "text_height": null
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the height of the annotations' texts in the design. Its reference: model_reference {\"command\": \"set_annotation_text_height\"}.",
  "examples": [
    {
      "cmd": "set_annotation_text_height",
      "text_height": 3.5
    },
    {
      "cmd": "set_annotation_text_height",
      "text_height": null
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_annotation_text_height"
    },
    "text_height": {
      "description": "mm, or null (left out) for the automatic height by the size of what is annotated",
      "maximum": 1000,
      "minimum": 0.1,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_annotation_text_height",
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

Annotations' height, colour and placement > `set_annotation_text_height`

| Command | Fields | Result |
|---|---|---|
| `set_annotation_text_height` | `text_height`: mm, 0.1 to 1000, or `null` for the automatic one | undo step `Annotation Text Height` (nothing to recompute), none when nothing changes; out of range refused (`an annotation text height is 0.1 to 1000 mm, got 0`) |

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

## Annotations' height, colour and placement

**Text height.** The annotations' texts are one height in model units
(mm), in their planes, so that they grow and shrink with the model like
their lines: the design's setting
([`set_annotation_text_height`](#set_annotation_text_height)), or, left
unset, the automatic one — of the ISO 3098 series 2.5, 3.5, 5, 7 and 10 mm
the largest at most a fiftieth of the size of what is annotated (the
diagonal of the box of the bodies the shown annotations' picks are on),
at least 2.5 mm; 3.5 mm when no body is known (datums only). Each
annotation's `drawing` has it as `text_height`. The application keeps a
text at least about 9 pixels high on screen when zoomed out.
