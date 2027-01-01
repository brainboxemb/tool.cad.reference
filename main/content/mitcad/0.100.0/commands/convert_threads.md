{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "convert_threads",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/convert_threads.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/convert_threads.json)

Recognize Threads

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/convert_threads.json)

## Native command JSON Schema

Converts threads modeled as grooves in a body, as the recognize\_threads query lists them, into cosmetic threads: per thread a Thread Conversion replaces its grooves by the plain hole or shaft face and a cosmetic Thread of its size goes on that face. A thread with problems, or an ambiguous one without a size, is refused; a replacement the geometry cannot make safely refuses the whole command and changes nothing. One undo step. Result: body, converted (each index, conversion and thread features, standard, designation, internal). Its reference: model\_reference \{"command": "convert\_threads"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body (F1.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` cmd ` | ` "convert_threads" ` | Yes |  |  |
| ` threads ` | ` array ` of (` object `) | Yes | The threads to convert | minItems: ` 1 ` |


### Structure: ` threads `

- ` Array item ` — ` object `
    - ` designation ` — ` string `: A size of the thread's sizes (M6x1, 1/4-20 UNC); needed when it matched several, else its match
    - ` index ` — ` integer ` (required in this object): The thread's index in the recognize\_threads query's list; minimum: ` 0 `
    - ` standard ` — ` string `: The standard of the size chosen from the thread's sizes; default: ` "iso_metric" `; enum: ` ["iso_metric", "unified", "whitworth", "npt", "tyre_valve", "forming_screw", "trapezoidal", "iso_taper", "iso_parallel", "custom"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F1.b0",
    "cmd": "convert_threads",
    "threads": [
      {
        "index": 0
      }
    ]
  },
  {
    "body": "F1.b0",
    "cmd": "convert_threads",
    "threads": [
      {
        "designation": "1/4-20 UNC",
        "index": 1,
        "standard": "unified"
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Converts threads modeled as grooves in a body, as the recognize_threads query lists them, into cosmetic threads: per thread a Thread Conversion replaces its grooves by the plain hole or shaft face and a cosmetic Thread of its size goes on that face. A thread with problems, or an ambiguous one without a size, is refused; a replacement the geometry cannot make safely refuses the whole command and changes nothing. One undo step. Result: body, converted (each index, conversion and thread features, standard, designation, internal). Its reference: model_reference {\"command\": \"convert_threads\"}.",
  "examples": [
    {
      "body": "F1.b0",
      "cmd": "convert_threads",
      "threads": [
        {
          "index": 0
        }
      ]
    },
    {
      "body": "F1.b0",
      "cmd": "convert_threads",
      "threads": [
        {
          "designation": "1/4-20 UNC",
          "index": 1,
          "standard": "unified"
        }
      ]
    }
  ],
  "properties": {
    "body": {
      "description": "The body (F1.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "convert_threads"
    },
    "threads": {
      "description": "The threads to convert",
      "items": {
        "additionalProperties": false,
        "properties": {
          "designation": {
            "description": "A size of the thread's sizes (M6x1, 1/4-20 UNC); needed when it matched several, else its match",
            "type": "string"
          },
          "index": {
            "description": "The thread's index in the recognize_threads query's list",
            "minimum": 0,
            "type": "integer"
          },
          "standard": {
            "default": "iso_metric",
            "description": "The standard of the size chosen from the thread's sizes",
            "enum": [
              "iso_metric",
              "unified",
              "whitworth",
              "npt",
              "tyre_valve",
              "forming_screw",
              "trapezoidal",
              "iso_taper",
              "iso_parallel",
              "custom"
            ],
            "type": "string"
          }
        },
        "required": [
          "index"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "body",
    "threads"
  ],
  "title": "convert_threads",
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

Recognize Threads

| Command | Fields | Result |
|---|---|---|
| `convert_threads` | `body` (uid), `threads`: each `index`, with `standard` (default `iso_metric`) and `designation` of one of its `sizes` when it is ambiguous or another of its sizes is wanted | `body`, `converted`: each `index`, `conversion` and `thread` (the features made), `standard`, `designation`, `internal`; one undo step `Convert Threads` |

## Recognize Threads

A thread modelled as real grooves in a body (a supplier's STEP part, a
tapped set screw hole) is plain geometry: a drawing view draws every
groove. `recognize_threads` finds such threads in a body and matches each
to a size of the thread table; `convert_threads` turns the picked ones
into cosmetic threads, so that Thread Symbols draws them by the
convention (`core/model-leaves/src/thread_recognition.rs`,
`core/model-commands/src/document/thread_conversion.rs`). In the application:
Recognize Threads… in the Browser's menu of an imported body.

```json
{"query": "recognize_threads", "body": "F1.b0"}
→ {"body": "F1.b0", "threads": [
    {"index": 0, "status": "matched", "convertible": true,
     "standard": "iso_metric", "designation": "M6x1",
     "sizes": [{"standard": "iso_metric", "designation": "M6x1", "major_diameter": 6.0,
                "minor_diameter": 4.917468, "pitch": 1.0}],
     "internal": true, "right_handed": true, "pitch": 1.0, "lead": 1.0, "starts": 1,
     "major_diameter": 6.0, "minor_diameter": 4.917468, "flank_angle": 60.0,
     "start": [6.0, 0, 0], "end": [15.0, 0, 0], "direction": [1, 0, 0],
     "length": 9.0, "turns": 9.0, "faces": ["F1:import(7)", "F1:import(8)"],
     "problems": []}]}
{"cmd": "convert_threads", "body": "F1.b0", "threads": [{"index": 0}]}
{"cmd": "convert_threads", "body": "F1.b0",
 "threads": [{"index": 1, "standard": "unified", "designation": "1/4-20 UNC"}]}
→ {"body": "F1.b0", "converted": [{"index": 0, "conversion": "F2", "thread": "F3",
    "standard": "iso_metric", "designation": "M6x1", "internal": true}]}
```

| Query | Fields | Result |
|---|---|---|
| `recognize_threads` | `body` (uid) | `body`; `threads`, each: `index` (what the command names it by), `status` (`matched`: one size fits clearly best; `ambiguous`: several fit about as well, one must be chosen; `unmatched`: none fits), `convertible` (matched and without problems), `standard` and `designation` (the matched size, else null), `sizes` (the sizes that fit, closest first: `standard`, `designation`, `major_diameter`, `minor_diameter`, `pitch`), `internal`, `right_handed`, `pitch`, `lead`, `starts`, `major_diameter` and `minor_diameter` (measured on its faces, mm), `flank_angle` (degrees, or null), `start`, `end` and `direction` (its span on the axis), `length`, `turns`, `faces` (its flanks, crests and roots and its grooves' ends: the pieces of a split face each), `problems` (why it cannot be converted as it is, in words, the geometry's refusal among them); changes nothing; takes about as long as converting the threads, and a cancel stops it; asked again while the body stays as it is, it does not try the conversions that can be made again, and `convert_threads` takes the first thread's from the try |
