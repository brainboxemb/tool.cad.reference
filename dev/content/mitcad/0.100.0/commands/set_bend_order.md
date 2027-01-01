{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_bend_order",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_bend_order.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_bend_order.json)

Commands \> set\_bend\_order

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_bend_order.json)

## Native command JSON Schema

Sets the order a sheet-metal body's bends are made in, kept with its Flat Pattern (made with a new one's settings when the body has none): the bends given take the numbers from first on in the order given, the other bends keep their order around them; automatic gives the bends their automatic order again (from the outside of the blank in, then the shorter bend line first). Only bends with a line on the Flat Pattern are numbered; bends removed later are passed over and bends added later follow with the next numbers. The bend table, the flat\_pattern query and the Flat Pattern views of drawings list and label the bends with these numbers. Result: bend\_order (number and bend, first first). Its reference: model\_reference \{"command": "set\_bend\_order"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The sheet-metal body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` cmd ` | ` "set_bend_order" ` | Yes |  |  |
| ` automatic ` | ` boolean ` | No | The automatic order again; no bends or first with it |  |
| ` bends ` | ` array ` of (` object `) | No | The bends to number, in their new order (as the flat\_pattern query names bends) |  |
| ` first ` | ` integer ` | No | The number the first bend given takes | default: ` 1 `; minimum: ` 1 ` |


### Structure: ` bends `

- ` Array item ` — ` object `
    - ` feature ` — ` string ` (required in this object): The sheet feature that made the bend (F5)
    - ` slot ` — ` integer ` (required in this object): The bend's number in it; minimum: ` 0 `

### Upstream examples (not replay-verified)

```json
[
  {
    "bends": [
      {
        "feature": "F6",
        "slot": 0
      },
      {
        "feature": "F4",
        "slot": 0
      }
    ],
    "body": "F3.b0",
    "cmd": "set_bend_order"
  },
  {
    "bends": [
      {
        "feature": "F7",
        "slot": 0
      }
    ],
    "body": "F3.b0",
    "cmd": "set_bend_order",
    "first": 2
  },
  {
    "automatic": true,
    "body": "F3.b0",
    "cmd": "set_bend_order"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the order a sheet-metal body's bends are made in, kept with its Flat Pattern (made with a new one's settings when the body has none): the bends given take the numbers from first on in the order given, the other bends keep their order around them; automatic gives the bends their automatic order again (from the outside of the blank in, then the shorter bend line first). Only bends with a line on the Flat Pattern are numbered; bends removed later are passed over and bends added later follow with the next numbers. The bend table, the flat_pattern query and the Flat Pattern views of drawings list and label the bends with these numbers. Result: bend_order (number and bend, first first). Its reference: model_reference {\"command\": \"set_bend_order\"}.",
  "examples": [
    {
      "bends": [
        {
          "feature": "F6",
          "slot": 0
        },
        {
          "feature": "F4",
          "slot": 0
        }
      ],
      "body": "F3.b0",
      "cmd": "set_bend_order"
    },
    {
      "bends": [
        {
          "feature": "F7",
          "slot": 0
        }
      ],
      "body": "F3.b0",
      "cmd": "set_bend_order",
      "first": 2
    },
    {
      "automatic": true,
      "body": "F3.b0",
      "cmd": "set_bend_order"
    }
  ],
  "properties": {
    "automatic": {
      "description": "The automatic order again; no bends or first with it",
      "type": "boolean"
    },
    "bends": {
      "description": "The bends to number, in their new order (as the flat_pattern query names bends)",
      "items": {
        "properties": {
          "feature": {
            "description": "The sheet feature that made the bend (F5)",
            "type": "string"
          },
          "slot": {
            "description": "The bend's number in it",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "feature",
          "slot"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "body": {
      "description": "The sheet-metal body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "set_bend_order"
    },
    "first": {
      "default": 1,
      "description": "The number the first bend given takes",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "body"
  ],
  "title": "set_bend_order",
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

### set_bend_order

Sets the order a press brake makes a sheet's bends in, or makes it automatic
again ([Bend Order](#bend-order)). An MCP model command.

```json
{"cmd": "set_bend_order", "body": "F3.b0", "bends": [{"feature": "F6", "slot": 0}, {"feature": "F4", "slot": 0}], "first": 1}
{"cmd": "set_bend_order", "body": "F3.b0", "automatic": true}
```

The bends given take the numbers from `first` (1 when left out) on, in the
order given; the other bends keep their order around them (one bend with
`first` moves it to that number). The whole order in force is kept, with a
new Flat Pattern item's settings when the body has none. `automatic: true`
takes the order away (nothing to do when the body has no item). One undo step
(`Bend Order`, `Automatic Bend Order`); the same order again is none. The
answer is `bend_order`: `[{"number": 1, "bend": {...}}, …]`, the order in
force.

Refused in words: a pick that is no bend with a line on the Flat Pattern, a
bend picked twice, a `first` that leaves the picks no room (`the first number
of the picked bends is from 1 to 3: the sheet's bends are numbered up to 4`),
no bends without `automatic`, `automatic` with bends or `first`, and a body
that is no sheet or whose Flat Pattern cannot be made (the Flat Pattern's
refusal).

Code: `core/model/src/sheet/bend_order.rs`,
`core/model/src/document/flat_patterns.rs`; tests under
[Bend Order](#bend-order).
