{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.remove_duplicates",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.remove_duplicates.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.remove_duplicates.json)

Sketch repair for imported outlines

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.remove_duplicates.json)

## Native command JSON Schema

Remove Duplicates: pieces of no length (their ends joined), curves of any kind the same as another, lines lying on or overlapping a collinear one (joined into one); what referred to a removed curve refers to the kept one. Result: changed, repair \{removed \[\{curve, kept, how (zero\_length, same, on, joined), at, place\}\]\}. Its reference: model\_reference \{"command": "sketch.remove\_duplicates"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.remove_duplicates" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | No | Only these curves (c\<n\>); all the sketch's own profile curves when left out |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.remove_duplicates",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove Duplicates: pieces of no length (their ends joined), curves of any kind the same as another, lines lying on or overlapping a collinear one (joined into one); what referred to a removed curve refers to the kept one. Result: changed, repair {removed [{curve, kept, how (zero_length, same, on, joined), at, place}]}. Its reference: model_reference {\"command\": \"sketch.remove_duplicates\"}.",
  "examples": [
    {
      "cmd": "sketch.remove_duplicates",
      "sketch": "F1"
    }
  ],
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.remove_duplicates"
    },
    "curves": {
      "description": "Only these curves (c<n>); all the sketch's own profile curves when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.remove_duplicates",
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

Sketch repair for imported outlines

| Command | Fields | What it does |
|---|---|---|
| `sketch.remove_duplicates` | `curves` | pieces of no length (at most 1e-7 of the sketch's size) go, their two ends joined into one; curves of any kind the same as another (fit point splines and conics too) go into the older; lines lying on a longer collinear one go, and two collinear lines that overlap become one, as Clean Up Projections does. Constraints, dimensions, other curves' ends, text frames and pattern centres on a removed curve move to the kept one |

## Sketch repair for imported outlines

**Answers.** Every repair is worked out on a copy first: when it would
change nothing the design stays as it is, with no undo step, and the
answer has `changed` false and `made` `[]`. Otherwise it is one undo step
(`Join Open Ends in Sketch1`, `Close with a Line in …`, `Remove
Duplicates in …`, `Merge Regions in …`, `Fit to Lines and Arcs in …`,
`Check Sketch in …`, `Clean Up in …`) with the editing commands' fields
and `changed` true. `repair` holds what it did:

- `sketch.remove_duplicates`: `removed` (`[{"curve", "kept", "how", "at",
  "place"}]`, `how` `zero_length`, `same`, `on` or `joined`);
