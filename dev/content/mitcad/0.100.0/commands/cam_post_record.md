{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_post_record",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_post_record.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_post_record.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_post_record.json)

## Native command JSON Schema

Records the program a setup was posted to a file as: the next cam\_post compares with it before writing (model\_reference \{"section": "CAM: posts of your own"\}). Its reference: model\_reference \{"command": "cam\_post\_record"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_post_record" ` | Yes |  |  |
| ` record ` | ` object ` | Yes | cam\_post's record (dialect, units, program, choices, mitcad) with the text written and the date (2026-12-01) |  |
| ` setup ` | ` integer \| string ` | Yes | The setup: its id (a number) or its name |  |


### Structure: ` record `

- ` choices ` — ` string ` (required in this object): cam\_post's choices fingerprint
- ` date ` — ` string `: The day it was written
- ` dialect ` — ` string ` (required in this object): The dialect or post it was written in
- ` mitcad ` — ` string `: The MitCad that wrote it
- ` program ` — ` string ` (required in this object): cam\_post's program fingerprint
- ` text ` — ` string ` (required in this object): The program written
- ` units ` — ` string ` (required in this object): Its units; enum: ` ["millimetres", "inches"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_post_record",
    "record": {
      "choices": "77a0",
      "date": "2026-12-01",
      "dialect": "grbl",
      "program": "5d1c",
      "text": "G21\nM30\n",
      "units": "millimetres"
    },
    "setup": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Records the program a setup was posted to a file as: the next cam_post compares with it before writing (model_reference {\"section\": \"CAM: posts of your own\"}). Its reference: model_reference {\"command\": \"cam_post_record\"}.",
  "examples": [
    {
      "cmd": "cam_post_record",
      "record": {
        "choices": "77a0",
        "date": "2026-12-01",
        "dialect": "grbl",
        "program": "5d1c",
        "text": "G21\nM30\n",
        "units": "millimetres"
      },
      "setup": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_post_record"
    },
    "record": {
      "additionalProperties": false,
      "description": "cam_post's record (dialect, units, program, choices, mitcad) with the text written and the date (2026-12-01)",
      "properties": {
        "choices": {
          "description": "cam_post's choices fingerprint",
          "type": "string"
        },
        "date": {
          "description": "The day it was written",
          "type": "string"
        },
        "dialect": {
          "description": "The dialect or post it was written in",
          "type": "string"
        },
        "mitcad": {
          "description": "The MitCad that wrote it",
          "type": "string"
        },
        "program": {
          "description": "cam_post's program fingerprint",
          "type": "string"
        },
        "text": {
          "description": "The program written",
          "type": "string"
        },
        "units": {
          "description": "Its units",
          "enum": [
            "millimetres",
            "inches"
          ],
          "type": "string"
        }
      },
      "required": [
        "dialect",
        "units",
        "program",
        "choices",
        "text"
      ],
      "type": "object"
    },
    "setup": {
      "description": "The setup: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "setup",
    "record"
  ],
  "title": "cam_post_record",
  "type": "object",
  "x-mitcad-restrictions": [
    "It replaces the setup's earlier record; it does not write the file.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_post_record` | `setup` (id or name), `record` (`cam_post`'s `record`: `{dialect, units, program, choices, mitcad}`, with `text`, the program written, and `date`, `2026-12-01`) | `{}`: the program the setup's next `cam_post` compares with, replacing the earlier one (a text over 2 MB is kept by its fingerprint only); undo `Record Posted Program`. It writes no file and is no input of the toolpaths: they stay up to date |

### CAM: posts, machines and tool libraries > CAM: a repeat post's changed lines

Post Process keeps the program it last wrote to a file for each setup (the
file's `cam.posted`, through `cam_post_record`), and `cam_post` compares a
repeat post with it:

- `compare`: `{"state": "first"}` without a recorded program; else `state`
  (`same`: the same text; `post_changed`: the same program and choices,
  another text; `toolpaths_changed`; `choices_changed`), `posted` (its
  date), `mitcad`, `dialect`, `units`, `lines`, `toolpaths_changed`,
  `choices_changed`, and with `post_changed` the changed lines: `changed`
  (per run the longer side), `removed`, `added`, `changes: [{old_line,
  new_line, old, new}]` (lines 1-based; at most 2000 lines carried) and
  `complete`.

- `record` is what `cam_post_record` keeps once the text is written.
