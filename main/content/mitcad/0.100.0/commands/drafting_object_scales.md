{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_object_scales",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_object_scales.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_object_scales.json)

2D drafting \> Annotation scaling \> \`drafting\_object\_scales\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_object_scales.json)

## Native command JSON Schema

Edits the annotation scales of entities of a drawing's space (mitcad#4901) in one undo step: makes them annotative at the current scale or not, adds scales of the list, takes scales (each keeps one), and puts moved representations back at the default one's place, in that order. Entities not annotative are passed over. Result: drawing, changed, skipped, entities (handle, annotative, scales). Its reference: model\_reference \{"command": "drafting\_object\_scales"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_object_scales" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | Entities' handles (hexadecimal digits) | minItems: ` 1 ` |
| ` add ` | ` array ` of (` string `) | No |  |  |
| ` annotative ` | ` boolean ` | No | Makes them annotative at the current scale, or not |  |
| ` remove ` | ` array ` of (` string `) | No |  |  |
| ` reset_positions ` | ` boolean ` | No | Every representation back at its default one's place |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; else the model space | minimum: ` 0 ` |


### Structure: ` add `

- ` Array item ` — ` string `

### Structure: ` handles `

- ` Array item ` — ` string `

### Structure: ` remove `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "add": [
      "1:5",
      "1:10"
    ],
    "cmd": "drafting_object_scales",
    "drawing": "D1",
    "handles": [
      "2A"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edits the annotation scales of entities of a drawing's space (mitcad#4901) in one undo step: makes them annotative at the current scale or not, adds scales of the list, takes scales (each keeps one), and puts moved representations back at the default one's place, in that order. Entities not annotative are passed over. Result: drawing, changed, skipped, entities (handle, annotative, scales). Its reference: model_reference {\"command\": \"drafting_object_scales\"}.",
  "examples": [
    {
      "add": [
        "1:5",
        "1:10"
      ],
      "cmd": "drafting_object_scales",
      "drawing": "D1",
      "handles": [
        "2A"
      ]
    }
  ],
  "properties": {
    "add": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "annotative": {
      "description": "Makes them annotative at the current scale, or not",
      "type": "boolean"
    },
    "cmd": {
      "const": "drafting_object_scales"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "Entities' handles (hexadecimal digits)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "remove": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reset_positions": {
      "description": "Every representation back at its default one's place",
      "type": "boolean"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; else the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handles"
  ],
  "title": "drafting_object_scales",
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

#### `drafting_object_scales`

```json
{"cmd": "drafting_object_scales", "drawing": "D1", "handles": ["2A"],
 "add": ["1:5", "1:10"], "remove": ["1:20"]}
```

- `sheet` (from 0): that sheet's paper space, else the model space.
  In order: `annotative` true makes the entities annotative at the
  current scale (kinds that cannot be are passed over), false makes
  them not (their default representation stays); `add` adds scales of
  the list; `remove` takes scales (each keeps at least one; when its
  default goes, the next is the default and the entity's fields become
  it); `reset_positions` puts every representation back at the
  default's place. Refused when it asks for no change or names an
  entity not in the space. One undo step. Answer: `drawing`, `changed`,
  `skipped`, `entities` (`handle`, `annotative`, `scales` by name).
