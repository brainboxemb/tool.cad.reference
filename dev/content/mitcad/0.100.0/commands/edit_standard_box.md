{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_standard_box",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_standard_box.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_standard_box.json)

Commands \> edit\_standard\_box

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_standard_box.json)

## Native command JSON Schema

Changes a standard box's options: its rules, blank and creases are made again and its Face and Folds follow, in one undo step; null takes an option away (mitcad#1939). Result: rules, outline, creases, face, folds. Its reference: model\_reference \{"command": "edit\_standard\_box"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_standard_box" ` | Yes |  |  |
| ` rules ` | ` string ` | Yes | The box's sheet rules | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` board ` | ` string \| null ` | No | A board of the board profile (the sheet\_process query's boards) |  |
| ` deduction ` | ` number \| null ` | No | The measured deduction of a 90 degree crease, mm |  |
| ` flute ` | ` string \| null ` | No | The board's flute |  |
| ` glue_flap ` | ` number \| null ` | No | The glue flap's width, mm |  |
| ` height ` | ` number \| null ` | No | Inside height, mm |  |
| ` length ` | ` number \| null ` | No | Inside length, mm |  |
| ` radius ` | ` number \| null ` | No | The creases' inside radius, mm |  |
| ` style ` | ` string ` | No | Its style; another style is refused | enum: ` ["fefco_0201", "ecma_a20", "fefco_0203", "fefco_0206", "fefco_0421", "fefco_0426", "fefco_0427", "fefco_0470", "fefco_0471"] ` |
| ` tabs ` | ` integer \| null ` | No | A folder's locking tabs on each turned over wall: the blank and creases are made again with them and the Face and Folds follow (mitcad#2285) | minimum: ` 0 `; maximum: ` 12 ` |
| ` thickness ` | ` number \| null ` | No | The board's thickness, mm |  |
| ` tuck ` | ` number \| null ` | No | A tuck end's tuck depth, or a folder lid's tuck or front flap depth, mm |  |
| ` width ` | ` number \| null ` | No | Inside width, mm |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_standard_box",
    "height": 200,
    "rules": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a standard box's options: its rules, blank and creases are made again and its Face and Folds follow, in one undo step; null takes an option away (mitcad#1939). Result: rules, outline, creases, face, folds. Its reference: model_reference {\"command\": \"edit_standard_box\"}.",
  "examples": [
    {
      "cmd": "edit_standard_box",
      "height": 200,
      "rules": "F1"
    }
  ],
  "properties": {
    "board": {
      "description": "A board of the board profile (the sheet_process query's boards)",
      "type": [
        "string",
        "null"
      ]
    },
    "cmd": {
      "const": "edit_standard_box"
    },
    "deduction": {
      "description": "The measured deduction of a 90 degree crease, mm",
      "type": [
        "number",
        "null"
      ]
    },
    "flute": {
      "description": "The board's flute",
      "type": [
        "string",
        "null"
      ]
    },
    "glue_flap": {
      "description": "The glue flap's width, mm",
      "type": [
        "number",
        "null"
      ]
    },
    "height": {
      "description": "Inside height, mm",
      "type": [
        "number",
        "null"
      ]
    },
    "length": {
      "description": "Inside length, mm",
      "type": [
        "number",
        "null"
      ]
    },
    "radius": {
      "description": "The creases' inside radius, mm",
      "type": [
        "number",
        "null"
      ]
    },
    "rules": {
      "description": "The box's sheet rules",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "style": {
      "description": "Its style; another style is refused",
      "enum": [
        "fefco_0201",
        "ecma_a20",
        "fefco_0203",
        "fefco_0206",
        "fefco_0421",
        "fefco_0426",
        "fefco_0427",
        "fefco_0470",
        "fefco_0471"
      ],
      "type": "string"
    },
    "tabs": {
      "description": "A folder's locking tabs on each turned over wall: the blank and creases are made again with them and the Face and Folds follow (mitcad#2285)",
      "maximum": 12,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "thickness": {
      "description": "The board's thickness, mm",
      "type": [
        "number",
        "null"
      ]
    },
    "tuck": {
      "description": "A tuck end's tuck depth, or a folder lid's tuck or front flap depth, mm",
      "type": [
        "number",
        "null"
      ]
    },
    "width": {
      "description": "Inside width, mm",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "cmd",
    "rules"
  ],
  "title": "edit_standard_box",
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

### edit_standard_box

```json
{"cmd": "edit_standard_box","rules":"F1","height":200}
```

Makes a standard box's rules (`rules`, needed), blank outline and creases
again from its options ([add_standard_box](#add_standard_box)) with those
given changed (null takes an option away), one undo step "Edit Standard
Box". The box's Face and Folds name the same curves and follow. The rules,
the sketches, the Face and the Folds it keeps are edited together and the
box is built again once.

- Options that give the blank other lines within the style (another number
  of a folder's `tabs`) are taken too: the outline and creases sketches are
  made again with the new lines; the Face is edited to name the new
  outline's region, keeping its panel slot 0 and body `.b0` through its
  `panel_slots` (its key changes with the number of lines); a Fold whose
  crease the new blank does not have is deleted (refused in words when a
  later feature uses it); a new crease gets a Fold after the box's last;
  the box's later features stay where their references survive.
- A flat box (made with `"folded": false`, no Folds) is edited the same
  way: its creases sketch, the one `add_standard_box` made after the
  outline, is made again with the new creases, so the flat blank and its
  drawing show the new box's crease lines, and it stays flat (no Folds are
  added).
- Another `style` is refused: "another style changes the shape of the box's
  blank: make the box again". A refused edit changes nothing and leaves no
  Redo step: the undo and redo steps stay as they were.

The answer has the box's `rules`, `outline`, `creases`, `face` and
`folds`.
