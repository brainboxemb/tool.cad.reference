{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_constraint_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_constraint_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_constraint_set.json)

Assembly constraints \> Constraint set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_constraint_set.json)

## Native command JSON Schema

Adds a constraint set: rows that hold occurrences against each other. Result: uid, name, parameters, state, solved. Its reference: model\_reference \{"command": "add\_constraint\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_constraint_set" ` | Yes |  |  |
| ` rows ` | ` array ` of (` object `) | Yes |  | minItems: ` 1 ` |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` name ` | ` string ` | No | Its name |  |


### Structure: ` rows `

- ` Array item ` — ` object `: A row: type (align, angle, center, tangent, insert, insert\_axis), a and b (origins \{occurrence, geometry, frame\_override\}, occurrences also by names), optional a2, b2, offset, angle, flip, limits \{min, max, rest\}, lock\_rotation; model\_reference \{"section": "Assembly constraints"\}
    - ` type ` — ` string ` (required in this object): enum: ` ["align", "angle", "center", "tangent", "insert", "insert_axis"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_constraint_set",
    "rows": [
      {
        "a": {
          "geometry": "xy",
          "occurrence": "Bracket:1"
        },
        "b": {
          "geometry": "xy"
        },
        "offset": 5,
        "type": "align"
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
  "description": "Adds a constraint set: rows that hold occurrences against each other. Result: uid, name, parameters, state, solved. Its reference: model_reference {\"command\": \"add_constraint_set\"}.",
  "examples": [
    {
      "cmd": "add_constraint_set",
      "rows": [
        {
          "a": {
            "geometry": "xy",
            "occurrence": "Bracket:1"
          },
          "b": {
            "geometry": "xy"
          },
          "offset": 5,
          "type": "align"
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_constraint_set"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "rows": {
      "items": {
        "description": "A row: type (align, angle, center, tangent, insert, insert_axis), a and b (origins {occurrence, geometry, frame_override}, occurrences also by names), optional a2, b2, offset, angle, flip, limits {min, max, rest}, lock_rotation; model_reference {\"section\": \"Assembly constraints\"}",
        "properties": {
          "type": {
            "enum": [
              "align",
              "angle",
              "center",
              "tangent",
              "insert",
              "insert_axis"
            ],
            "type": "string"
          }
        },
        "required": [
          "type",
          "a",
          "b"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "rows"
  ],
  "title": "add_constraint_set",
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

Assembly constraints > Constraint set commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_constraint_set` | `rows` (as the definition's, [The constraint_set feature](#the-constraint_set-feature-constraint_set); occurrences also by names from the component, `Pin:1`), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters`, `state`, `solved`; a new warning of the set (a row a later feature moves off) with the result |
