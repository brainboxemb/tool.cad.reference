{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.check",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.check.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.check.json)

Sketch repair for imported outlines

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.check.json)

## Native command JSON Schema

Check Sketch: the places that keep the sketch's own profile curves from being closed regions: loose\_end, crossing (two outlines), self\_intersection, duplicate, zero\_length, each with a message in words, at (sketch coordinates) and place (a notice place in the design). With v\_carve, crossings of closed outlines that do not cross themselves are tolerated (V-Carve takes them). Nothing changes unless repair, which removes exact duplicates and pieces of no length only (one undo step). Result: changed, repair \{problems \[\{kind, message, at, place, curves, point, tolerated\}\], kinds (count of each), unresolved, tolerated, counts \{open, closed, loose\_ends\}, repaired, v\_carve\}. Its reference: model\_reference \{"command": "sketch.check"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.check" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | No | Only these curves (c\<n\>); all the sketch's own profile curves when left out |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` repair ` | ` boolean ` | No | Remove exact duplicates and pieces of no length first | default: ` false ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` v_carve ` | ` boolean ` | No | Tolerate crossings of closed outlines, as V-Carve takes them | default: ` false ` |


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
    "cmd": "sketch.check",
    "sketch": "F1"
  },
  {
    "cmd": "sketch.check",
    "repair": true,
    "sketch": "F1",
    "v_carve": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check Sketch: the places that keep the sketch's own profile curves from being closed regions: loose_end, crossing (two outlines), self_intersection, duplicate, zero_length, each with a message in words, at (sketch coordinates) and place (a notice place in the design). With v_carve, crossings of closed outlines that do not cross themselves are tolerated (V-Carve takes them). Nothing changes unless repair, which removes exact duplicates and pieces of no length only (one undo step). Result: changed, repair {problems [{kind, message, at, place, curves, point, tolerated}], kinds (count of each), unresolved, tolerated, counts {open, closed, loose_ends}, repaired, v_carve}. Its reference: model_reference {\"command\": \"sketch.check\"}.",
  "examples": [
    {
      "cmd": "sketch.check",
      "sketch": "F1"
    },
    {
      "cmd": "sketch.check",
      "repair": true,
      "sketch": "F1",
      "v_carve": true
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
      "const": "sketch.check"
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
    "repair": {
      "default": false,
      "description": "Remove exact duplicates and pieces of no length first",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "v_carve": {
      "default": false,
      "description": "Tolerate crossings of closed outlines, as V-Carve takes them",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.check",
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
| `sketch.check` | `curves`, `v_carve` (default false), `repair` (default false) | lists the places that keep the outlines from being closed regions (below); changes nothing unless `repair` |

## Sketch repair for imported outlines

**Answers.** Every repair is worked out on a copy first: when it would
change nothing the design stays as it is, with no undo step, and the
answer has `changed` false and `made` `[]`. Otherwise it is one undo step
(`Join Open Ends in Sketch1`, `Close with a Line in …`, `Remove
Duplicates in …`, `Merge Regions in …`, `Fit to Lines and Arcs in …`,
`Check Sketch in …`, `Clean Up in …`) with the editing commands' fields
and `changed` true. `repair` holds what it did:

- `sketch.check`: `problems` (`[{"kind", "message", "at", "place",
  "curves", "point", "tolerated"}]`, by kind and then along x), `kinds`
  (how many of each are left), `unresolved`, `tolerated`, `counts`,
  `repaired` (as `removed`), `v_carve`;
