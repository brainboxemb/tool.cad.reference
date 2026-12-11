{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "library.inspect",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/library.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/library.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/library.inspect.json)

## Input JSON Schema

Read a local library file and check it, without changing the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The library file (\`solidcraft-library/1\` or \`/2\` JSON, at most 4 MiB). |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a local library file and check it, without changing the design.",
  "properties": {
    "path": {
      "description": "The library file (`solidcraft-library/1` or `/2` JSON, at most 4 MiB).",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "LibraryInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.inspect\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` catalog ` | ` object ` | Yes | The library as read and checked. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` catalog `

- ` entries ` — ` array ` of (` object `) (required in this object): maxItems: ` 1024 `
    - ` Array item ` — ` object `
        - ` definition ` — ` object ` \| ` object ` (required in this object)
            - ` anyOf 1 ` — ` object `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 2 ` — ` object `
                - Further nesting: see exact JSON Schema.
        - ` id ` — ` string ` (required in this object): \`\<library id\>/\<kind\>-\<the revision's first 16 hex digits\>\`, as library.apply takes it.
        - ` provenance ` — ` object ` (required in this object): Where a library entry comes from. Information only: the source URL is never fetched.
            - ` author ` — ` string `: Who made it: 1 to 256 bytes, without surrounding spaces or control characters.
            - ` license ` — ` string ` (required in this object): Its licence, such as an SPDX expression: 1 to 128 bytes, without surrounding spaces or control characters.
            - ` source_url ` — ` string `: Where it was published: 1 to 2048 bytes, without surrounding spaces or control characters.
        - ` revision ` — ` string ` (required in this object): The SHA-256 of the entry's content, 64 hex digits, as library.apply takes it.
- ` format ` — ` string ` (required in this object): enum: ` ["solidcraft-library/2", "solidcraft-library/1"] `
- ` id ` — ` string ` (required in this object): The library's id.
- ` name ` — ` string ` (required in this object): The library's name.

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.inspect` returns.",
  "properties": {
    "catalog": {
      "description": "The library as read and checked.",
      "properties": {
        "entries": {
          "items": {
            "properties": {
              "definition": {
                "anyOf": [
                  {
                    "properties": {
                      "kind": {
                        "enum": [
                          "appearance"
                        ],
                        "type": "string"
                      },
                      "value": {
                        "description": "A look: its name, colour and opacity, and a physically based response when it has one.",
                        "properties": {
                          "color": {
                            "description": "Red, green and blue, 0 to 255.",
                            "items": {
                              "maximum": 255,
                              "minimum": 0,
                              "type": "integer"
                            },
                            "maxItems": 3,
                            "minItems": 3,
                            "type": "array"
                          },
                          "name": {
                            "type": "string"
                          },
                          "opacity": {
                            "maximum": 1,
                            "minimum": 0,
                            "type": "number"
                          },
                          "pbr": {
                            "description": "metallic (0 to 1), roughness (0.045 to 1) and dielectric_ior (1 to 3).",
                            "type": "object"
                          }
                        },
                        "required": [
                          "name",
                          "color",
                          "opacity"
                        ],
                        "type": "object"
                      }
                    },
                    "required": [
                      "kind",
                      "value"
                    ],
                    "type": "object"
                  },
                  {
                    "properties": {
                      "kind": {
                        "enum": [
                          "material"
                        ],
                        "type": "string"
                      },
                      "value": {
                        "description": "A physical material: its name and density, with its default look and a physical card when it has them.",
                        "properties": {
                          "appearance": {
                            "description": "A look: its name, colour and opacity, and a physically based response when it has one.",
                            "properties": {
                              "color": {
                                "description": "Red, green and blue, 0 to 255.",
                                "items": {
                                  "maximum": 255,
                                  "minimum": 0,
                                  "type": "integer"
                                },
                                "maxItems": 3,
                                "minItems": 3,
                                "type": "array"
                              },
                              "name": {
                                "type": "string"
                              },
                              "opacity": {
                                "maximum": 1,
                                "minimum": 0,
                                "type": "number"
                              },
                              "pbr": {
                                "description": "metallic (0 to 1), roughness (0.045 to 1) and dielectric_ior (1 to 3).",
                                "type": "object"
                              }
                            },
                            "required": [
                              "name",
                              "color",
                              "opacity"
                            ],
                            "type": "object"
                          },
                          "density_g_cm3": {
                            "exclusiveMinimum": 0,
                            "type": "number"
                          },
                          "name": {
                            "type": "string"
                          },
                          "physical_card": {
                            "description": "Its validated engineering data, as material.inspect shows it.",
                            "type": "object"
                          }
                        },
                        "required": [
                          "name",
                          "density_g_cm3"
                        ],
                        "type": "object"
                      }
                    },
                    "required": [
                      "kind",
                      "value"
                    ],
                    "type": "object"
                  }
                ]
              },
              "id": {
                "description": "`<library id>/<kind>-<the revision's first 16 hex digits>`, as library.apply takes it.",
                "type": "string"
              },
              "provenance": {
                "additionalProperties": false,
                "description": "Where a library entry comes from. Information only: the source URL is never fetched.",
                "properties": {
                  "author": {
                    "description": "Who made it: 1 to 256 bytes, without surrounding spaces or control characters.",
                    "type": "string"
                  },
                  "license": {
                    "description": "Its licence, such as an SPDX expression: 1 to 128 bytes, without surrounding spaces or control characters.",
                    "type": "string"
                  },
                  "source_url": {
                    "description": "Where it was published: 1 to 2048 bytes, without surrounding spaces or control characters.",
                    "type": "string"
                  }
                },
                "required": [
                  "license"
                ],
                "type": "object"
              },
              "revision": {
                "description": "The SHA-256 of the entry's content, 64 hex digits, as library.apply takes it.",
                "type": "string"
              }
            },
            "required": [
              "id",
              "revision",
              "provenance",
              "definition"
            ],
            "type": "object"
          },
          "maxItems": 1024,
          "type": "array"
        },
        "format": {
          "enum": [
            "solidcraft-library/2",
            "solidcraft-library/1"
          ],
          "type": "string"
        },
        "id": {
          "description": "The library's id.",
          "type": "string"
        },
        "name": {
          "description": "The library's name.",
          "type": "string"
        }
      },
      "required": [
        "format",
        "id",
        "name",
        "entries"
      ],
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "catalog"
  ],
  "title": "LibraryInspected",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: v1/v2 library JSON; returns validated catalog and exact entry revisions, without changing the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "library.inspect",
  "label": "Inspect Local Library",
  "panel": "",
  "params": "path: v1/v2 library JSON; returns validated catalog and exact entry revisions, without changing the design",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/library.inspect.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/library.inspect.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/library.inspect.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/library.inspect.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/library.inspect.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/library.inspect.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/library.inspect.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/library.inspect.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/library.inspect.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/library.inspect.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/library.inspect.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
