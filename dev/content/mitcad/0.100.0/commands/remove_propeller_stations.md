{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_propeller_stations",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_propeller_stations.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_propeller_stations.json)

Propeller: a hub and equal blades \> Station commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_propeller_stations.json)

## Native command JSON Schema

Takes stations out of a Propeller's blade as one undo step; two or more must stay, the last one an airfoil or a curved plate. The others keep their ids and parameters. Result: parameters. Its reference: model\_reference \{"command": "remove\_propeller\_stations"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_propeller_stations" ` | Yes |  |  |
| ` stations ` | ` array ` of (` string `) | Yes | The stations' ids | minItems: ` 1 ` |
| ` uid ` | ` string ` | Yes | The Propeller feature (F1) | pattern: ` "^F[0-9]+$" ` |


### Structure: ` stations `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_propeller_stations",
    "stations": [
      "s4"
    ],
    "uid": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes stations out of a Propeller's blade as one undo step; two or more must stay, the last one an airfoil or a curved plate. The others keep their ids and parameters. Result: parameters. Its reference: model_reference {\"command\": \"remove_propeller_stations\"}.",
  "examples": [
    {
      "cmd": "remove_propeller_stations",
      "stations": [
        "s4"
      ],
      "uid": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_propeller_stations"
    },
    "stations": {
      "description": "The stations' ids",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "uid": {
      "description": "The Propeller feature (F1)",
      "pattern": "^F[0-9]+$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "stations"
  ],
  "title": "remove_propeller_stations",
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

Propeller: a hub and equal blades > Station commands

| Command | Fields | Result |
|---|---|---|
| `remove_propeller_stations` | `stations`, ids | `parameters` |

### Propeller: a hub and equal blades > Station commands

```json
{"cmd": "add_propeller_station", "uid": "F1", "station": {"radius_ratio": "70 %", "name": "Outer"}}
{"cmd": "add_propeller_station", "uid": "F1", "station": {"radius": "90 mm"}, "like": "s4"}
{"cmd": "edit_propeller_station", "uid": "F1", "station": "s4", "changes": {"section": {"chord": "36 mm"}}}
{"cmd": "remove_propeller_stations", "uid": "F1", "stations": ["s7"]}
```
