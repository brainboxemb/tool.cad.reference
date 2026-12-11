{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "library.export",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/library.export.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/library.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/library.export.json)

## Input JSON Schema

Write the looks assigned in this design and its own physical materials to a library file. The design is never changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | Where to write it: a \`.json\` file. |  |
| ` format ` | ` string ` | No | The file format. \`solidcraft-library/1\` refuses a design whose looks or materials have PBR or physical cards, before writing anything. | default: ` "solidcraft-library/2" `; enum: ` ["solidcraft-library/2", "solidcraft-library/1"] ` |
| ` id ` | ` string ` | No | The library's id, which qualifies each entry's id: lowercase letters, digits, \`.\`, \`\_\` and \`-\`, starting with a letter, at most 64. | default: ` "user.local" ` |
| ` name ` | ` string ` | No | The library's name: 1 to 128 bytes, without surrounding spaces or control characters. | default: ` "My library" ` |
| ` overwrite ` | ` boolean ` | No | Replace the file if it exists. Without it, an existing file is refused and left as it is. | default: ` false ` |
| ` provenance ` | ` object ` | No | Where the entries come from, saved with each entry. | default: ` {"license": "LicenseRef-User-Provided"} ` |


### Structure: ` provenance `

- ` author ` — ` string `: Who made it: 1 to 256 bytes, without surrounding spaces or control characters.
- ` license ` — ` string ` (required in this object): Its licence, such as an SPDX expression: 1 to 128 bytes, without surrounding spaces or control characters.
- ` source_url ` — ` string `: Where it was published: 1 to 2048 bytes, without surrounding spaces or control characters.

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Write the looks assigned in this design and its own physical materials to a library file.\nThe design is never changed.",
  "properties": {
    "format": {
      "default": "solidcraft-library/2",
      "description": "The file format. `solidcraft-library/1` refuses a design whose looks or materials have\nPBR or physical cards, before writing anything.",
      "enum": [
        "solidcraft-library/2",
        "solidcraft-library/1"
      ],
      "type": "string"
    },
    "id": {
      "default": "user.local",
      "description": "The library's id, which qualifies each entry's id: lowercase letters, digits, `.`, `_`\nand `-`, starting with a letter, at most 64.",
      "type": "string"
    },
    "name": {
      "default": "My library",
      "description": "The library's name: 1 to 128 bytes, without surrounding spaces or control characters.",
      "type": "string"
    },
    "overwrite": {
      "default": false,
      "description": "Replace the file if it exists. Without it, an existing file is refused and left as it is.",
      "type": "boolean"
    },
    "path": {
      "description": "Where to write it: a `.json` file.",
      "type": "string"
    },
    "provenance": {
      "additionalProperties": false,
      "default": {
        "license": "LicenseRef-User-Provided"
      },
      "description": "Where the entries come from, saved with each entry.",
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
    }
  },
  "required": [
    "path"
  ],
  "title": "LibraryExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.export\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` catalog ` | ` object ` | Yes | The library as written. |  |
| ` entries ` | ` integer ` | Yes | How many entries it holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The file written. |  |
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
  "description": "What `library.export` returns.",
  "properties": {
    "bytes": {
      "description": "Its size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "catalog": {
      "description": "The library as written.",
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
    "entries": {
      "description": "How many entries it holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    },
    "path": {
      "description": "The file written.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "entries",
    "bytes",
    "catalog"
  ],
  "title": "LibraryExported",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: .json; id? (default user.local), name?, provenance?, overwrite? false, format? solidcraft-library/2 (default) | solidcraft-library/1 (refuses PBR/cards). Copies assigned looks and design-local physical definitions; never changes the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "library.export",
  "label": "Export Design Library",
  "panel": "",
  "params": "path: .json; id? (default user.local), name?, provenance?, overwrite? false, format? solidcraft-library/2 (default) | solidcraft-library/1 (refuses PBR/cards). Copies assigned looks and design-local physical definitions; never changes the design",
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
| [0.61.0](../../0.61.0/commands/library.export.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/library.export.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/library.export.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/library.export.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/library.export.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/library.export.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/library.export.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/library.export.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/library.export.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/library.export.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/library.export.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
