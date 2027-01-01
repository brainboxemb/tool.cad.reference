{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_propeller_station",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_propeller_station.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_propeller_station.json)

Propeller: a hub and equal blades \> Station commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_propeller_station.json)

## Native command JSON Schema

Changes fields of one station of a Propeller's blade as one undo step. changes takes the station's fields: name, radius or radius\_ratio (one takes the other's place), section (its own fields that change, or a whole one of another type), blade\_angle, sweep and lean; null takes a field away. The id stays. Result: parameters. Its reference: model\_reference \{"command": "edit\_propeller\_station"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` object ` | Yes | The fields that change |  |
| ` cmd ` | ` "edit_propeller_station" ` | Yes |  |  |
| ` station ` | ` string ` | Yes | The station's id (s2) |  |
| ` uid ` | ` string ` | Yes | The Propeller feature (F1) | pattern: ` "^F[0-9]+$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "changes": {
      "section": {
        "chord": "38 mm"
      }
    },
    "cmd": "edit_propeller_station",
    "station": "s3",
    "uid": "F1"
  },
  {
    "changes": {
      "name": null,
      "radius_ratio": "30 %"
    },
    "cmd": "edit_propeller_station",
    "station": "s2",
    "uid": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes fields of one station of a Propeller's blade as one undo step. changes takes the station's fields: name, radius or radius_ratio (one takes the other's place), section (its own fields that change, or a whole one of another type), blade_angle, sweep and lean; null takes a field away. The id stays. Result: parameters. Its reference: model_reference {\"command\": \"edit_propeller_station\"}.",
  "examples": [
    {
      "changes": {
        "section": {
          "chord": "38 mm"
        }
      },
      "cmd": "edit_propeller_station",
      "station": "s3",
      "uid": "F1"
    },
    {
      "changes": {
        "name": null,
        "radius_ratio": "30 %"
      },
      "cmd": "edit_propeller_station",
      "station": "s2",
      "uid": "F1"
    }
  ],
  "properties": {
    "changes": {
      "additionalProperties": true,
      "description": "The fields that change",
      "minProperties": 1,
      "type": "object"
    },
    "cmd": {
      "const": "edit_propeller_station"
    },
    "station": {
      "description": "The station's id (s2)",
      "type": "string"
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
    "station",
    "changes"
  ],
  "title": "edit_propeller_station",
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
| `edit_propeller_station` | `station` (an id), `changes`: `name`, `radius` or `radius_ratio` (one takes the other's place), `section` (its fields that change, or a whole one of another type), `blade_angle`, `sweep`, `lean`; null takes a field away | `parameters` |

### Propeller: a hub and equal blades > Station commands

```json
{"cmd": "add_propeller_station", "uid": "F1", "station": {"radius_ratio": "70 %", "name": "Outer"}}
{"cmd": "add_propeller_station", "uid": "F1", "station": {"radius": "90 mm"}, "like": "s4"}
{"cmd": "edit_propeller_station", "uid": "F1", "station": "s4", "changes": {"section": {"chord": "36 mm"}}}
{"cmd": "remove_propeller_stations", "uid": "F1", "stations": ["s7"]}
```
