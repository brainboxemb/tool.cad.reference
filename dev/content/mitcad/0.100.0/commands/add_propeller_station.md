{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_propeller_station",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_propeller_station.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_propeller_station.json)

Propeller: a hub and equal blades \> Station commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_propeller_station.json)

## Native command JSON Schema

Puts a station into a Propeller's blade, in its place from the hub outward, as one undo step; the other stations keep their ids and parameters. What the station leaves out of section and blade\_angle is what the blade has at its radius (the chord there, with the kind and the profile of the nearest station, and with the section its sweep and lean), or with like what that station has, as values of its own. Result: station (its id), index, parameters. Its reference: model\_reference \{"command": "add\_propeller\_station"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_propeller_station" ` | Yes |  |  |
| ` station ` | ` object ` | Yes | The station as the definition lists it: radius (mm from the axis) or radius\_ratio (of the outer radius), and optionally id, name, section, blade\_angle, sweep and lean |  |
| ` uid ` | ` string ` | Yes | The Propeller feature (F1) | pattern: ` "^F[0-9]+$" ` |
| ` like ` | ` string ` | No | The id of a station to copy: a duplicate at the new radius |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_propeller_station",
    "station": {
      "name": "Outer",
      "radius_ratio": "75 %"
    },
    "uid": "F1"
  },
  {
    "cmd": "add_propeller_station",
    "like": "s3",
    "station": {
      "radius": "100 mm"
    },
    "uid": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a station into a Propeller's blade, in its place from the hub outward, as one undo step; the other stations keep their ids and parameters. What the station leaves out of section and blade_angle is what the blade has at its radius (the chord there, with the kind and the profile of the nearest station, and with the section its sweep and lean), or with like what that station has, as values of its own. Result: station (its id), index, parameters. Its reference: model_reference {\"command\": \"add_propeller_station\"}.",
  "examples": [
    {
      "cmd": "add_propeller_station",
      "station": {
        "name": "Outer",
        "radius_ratio": "75 %"
      },
      "uid": "F1"
    },
    {
      "cmd": "add_propeller_station",
      "like": "s3",
      "station": {
        "radius": "100 mm"
      },
      "uid": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_propeller_station"
    },
    "like": {
      "description": "The id of a station to copy: a duplicate at the new radius",
      "type": "string"
    },
    "station": {
      "additionalProperties": true,
      "description": "The station as the definition lists it: radius (mm from the axis) or radius_ratio (of the outer radius), and optionally id, name, section, blade_angle, sweep and lean",
      "type": "object"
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
    "station"
  ],
  "title": "add_propeller_station",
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
| `add_propeller_station` | `station` as in the definition; what it leaves out of `section` (with its `sweep` and `lean`) and `blade_angle` is what the blade has at its radius, or what the station `like` has, as values of its own | `station` (its id), `index`, `parameters` |

### Propeller: a hub and equal blades > Station commands

```json
{"cmd": "add_propeller_station", "uid": "F1", "station": {"radius_ratio": "70 %", "name": "Outer"}}
{"cmd": "add_propeller_station", "uid": "F1", "station": {"radius": "90 mm"}, "like": "s4"}
{"cmd": "edit_propeller_station", "uid": "F1", "station": "s4", "changes": {"section": {"chord": "36 mm"}}}
{"cmd": "remove_propeller_stations", "uid": "F1", "stations": ["s7"]}
```
