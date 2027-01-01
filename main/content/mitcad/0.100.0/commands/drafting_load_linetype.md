{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_load_linetype",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_load_linetype.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_load_linetype.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_load\_linetype\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_load_linetype.json)

## Native command JSON Schema

Loads line types from the drawing's line type library (mitcad#4743; the ISO set for a metric drawing, the imperial one for inches and feet) by name, in one undo step; one the drawing has already stays. Result: drawing, linetypes (their handles). Its reference: model\_reference \{"command": "drafting\_load\_linetype"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_load_linetype" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` names ` | ` array ` of (` string `) | Yes | Line type names of the library (drafting\_layers lists them) | minItems: ` 1 ` |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_load_linetype",
    "drawing": "D1",
    "names": [
      "HIDDEN"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Loads line types from the drawing's line type library (mitcad#4743; the ISO set for a metric drawing, the imperial one for inches and feet) by name, in one undo step; one the drawing has already stays. Result: drawing, linetypes (their handles). Its reference: model_reference {\"command\": \"drafting_load_linetype\"}.",
  "examples": [
    {
      "cmd": "drafting_load_linetype",
      "drawing": "D1",
      "names": [
        "HIDDEN"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_load_linetype"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "names": {
      "description": "Line type names of the library (drafting_layers lists them)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "names"
  ],
  "title": "drafting_load_linetype",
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

#### `drafting_load_linetype`

```json
{"cmd": "drafting_load_linetype", "drawing": "D1", "names": ["HIDDEN"]}
```

- Loads line types of the drawing's library by name (the ISO set for a
  metric drawing, the imperial set for inches and feet; `drafting_layers`
  lists those not loaded); one already loaded stays. Answer: `drawing`,
  `linetypes` (handles).


### 2D drafting > Command line history, Undo and variables

**Line Type** (`linetype`, `LT`; transparent): *Line type option* with
*?* (*Line types to list* <*>: the drawing's line types matching
comma-separated wildcards, as a report of name and description), *Load*
(*Line types to load*: names or wildcards of MitCad's line type library
for the drawing's measurement; one the library has not is refused) and
*Set* (*Line type to make current* <the current one>: `ByLayer`,
`ByBlock`, a line type of the drawing or of the library, which is loaded;
kept as `$CELTYPE`, which a new entity takes, by layer when the drawing
has no line type of that name); Enter ends. The command line's `load`
does what `drafting_load_linetype` does.
