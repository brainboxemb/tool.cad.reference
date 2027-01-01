{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_hatch_patterns",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_hatch_patterns.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_hatch_patterns.json)

2D drafting \> The user's hatch pattern file \> \`drafting\_hatch\_patterns\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_hatch_patterns.json)

## Native command JSON Schema

Reads the user's hatch pattern file (mitcad#4746), a .pat definition file (\*NAME, description; then angle, x, y, dx, dy\[, dashes\] lines in millimeters; ; starts a comment): its patterns are found before MitCad's own of the same name, replacing the file read before. Result: problems (each line it could not read, in words), user (the file's patterns) and patterns (every pattern name there is now). Its reference: model\_reference \{"command": "drafting\_hatch\_patterns"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_hatch_patterns" ` | Yes |  |  |
| ` text ` | ` string ` | Yes | The pattern file's text |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_hatch_patterns",
    "text": "*BRICKS, my bricks\n0, 0,0, 0,6\n90, 0,0, 6,6, 6,-6\n"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Reads the user's hatch pattern file (mitcad#4746), a .pat definition file (*NAME, description; then angle, x, y, dx, dy[, dashes] lines in millimeters; ; starts a comment): its patterns are found before MitCad's own of the same name, replacing the file read before. Result: problems (each line it could not read, in words), user (the file's patterns) and patterns (every pattern name there is now). Its reference: model_reference {\"command\": \"drafting_hatch_patterns\"}.",
  "examples": [
    {
      "cmd": "drafting_hatch_patterns",
      "text": "*BRICKS, my bricks\n0, 0,0, 0,6\n90, 0,0, 6,6, 6,-6\n"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_hatch_patterns"
    },
    "text": {
      "description": "The pattern file's text",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "text"
  ],
  "title": "drafting_hatch_patterns",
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

#### `drafting_hatch_patterns`

```json
{"cmd": "drafting_hatch_patterns", "text": "*BRICKS, my bricks\n0, 0,0, 0,6\n90, 0,0, 6,6, 6,-6\n"}
```

- `text`: the file's text. A pattern starts with a line `*NAME,
  description`; each of its lines is `angle, x, y, dx, dy` and then its
  dashes (a positive length drawn, a negative one a gap, 0 a dot), in
  millimeters and degrees; `;` starts a comment. On a drawing in another
  unit the lengths are scaled to it, as MitCad's own patterns are.
- The file replaces the one read before (an empty text drops the user's
  patterns). The patterns are the application's, for every design;
  nothing in the design changes (no undo step).
- A line that cannot be read is left out and said in `problems`, in
  words: `Line 3 of the pattern file is no “angle, x, y, dx, dy” line.`,
  a line before the first pattern's name, a pattern without a name or
  without lines, lines no distance apart. The rest of the file is read.
- Answer: `problems`, `user` (the names of the file's patterns) and
  `patterns` (every pattern name there is now: `SOLID`, `_USER`, MitCad's
  own, then the user's that are not MitCad's).

Code: `core/drafting/src/hatch/library.rs` (`set_user_patterns`),
`core/drafting/src/hatch/pat.rs`, `core/model-api/src/drafting_line.rs`,
`app/drawings/DrawingWorkspaceDraft.cpp` (the file read with the alias
file). Tests: `core/drafting/src/hatch/tests.rs` (the user's file read),
`core/model-tests/api/src/drafting_hatch_patterns_4746_tests.rs`.
