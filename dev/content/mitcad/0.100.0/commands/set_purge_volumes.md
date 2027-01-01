{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_purge_volumes",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_purge_volumes.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_purge_volumes.json)

Purge volumes

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_purge_volumes.json)

## Native command JSON Schema

Sets the purge volumes of pairs of materials by hand, or resets pairs to their computed volumes. Its reference: model\_reference \{"command": "set\_purge\_volumes"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_purge_volumes" ` | Yes |  |  |
| ` volumes ` | ` array ` of (` object `) | Yes | One entry per pair | minItems: ` 1 ` |


### Structure: ` volumes `

- ` Array item ` — ` object `
    - ` from ` — ` string ` (required in this object): The material printed before (a built-in or design material's id)
    - ` to ` — ` string ` (required in this object): The material printed after
    - ` volume ` — ` number \| null `: The volume, mm³; null or left out resets the pair to its computed volume; minimum: ` 0 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_purge_volumes",
    "volumes": [
      {
        "from": "pla",
        "to": "abs",
        "volume": 120
      },
      {
        "from": "abs",
        "to": "pla"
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
  "description": "Sets the purge volumes of pairs of materials by hand, or resets pairs to their computed volumes. Its reference: model_reference {\"command\": \"set_purge_volumes\"}.",
  "examples": [
    {
      "cmd": "set_purge_volumes",
      "volumes": [
        {
          "from": "pla",
          "to": "abs",
          "volume": 120
        },
        {
          "from": "abs",
          "to": "pla"
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_purge_volumes"
    },
    "volumes": {
      "description": "One entry per pair",
      "items": {
        "additionalProperties": false,
        "properties": {
          "from": {
            "description": "The material printed before (a built-in or design material's id)",
            "type": "string"
          },
          "to": {
            "description": "The material printed after",
            "type": "string"
          },
          "volume": {
            "description": "The volume, mm³; null or left out resets the pair to its computed volume",
            "minimum": 0,
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "from",
          "to"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "volumes"
  ],
  "title": "set_purge_volumes",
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

Purge volumes

| Command | Fields | Result |
|---|---|---|
| `set_purge_volumes` | `volumes`: `[{from, to, volume}]`, material ids (built-in or the design's) and mm³ (zero or more); a `volume` of null or left out resets the pair | undo step `Set Purge Volume PLA Plastic to ABS Plastic`, `Reset Purge Volume …`, or for several `Set Purge Volumes` (`Reset Purge Volumes` when all reset), which recomputes nothing; none when nothing changes. Refused: an unknown material, a material to itself, a negative volume, no pairs |
