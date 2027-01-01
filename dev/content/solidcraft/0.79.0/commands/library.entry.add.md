{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.entry.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.entry.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.entry.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.entry.add.json)

## Input JSON Schema

Add an entry to a library, under a new id made from its name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` definition ` | ` object ` \| ` object ` | Yes | What the entry holds. |  |
| ` library ` | ` string ` | Yes | The library's id. |  |
| ` provenance ` | ` object ` | No | Where it comes from. Default: user-provided. | default: ` {"license": "LicenseRef-User-Provided"} ` |


### Structure: ` definition `

- ` anyOf 1 ` — ` object `
    - ` kind ` — ` string ` (required in this object): enum: ` ["appearance"] `
    - ` value ` — ` object ` (required in this object): A look: its name, colour and opacity, and a physically based response when it has one.
        - ` color ` — ` array ` of (` integer `) (required in this object): Red, green and blue, 0 to 255. minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `
        - ` name ` — ` string ` (required in this object)
        - ` opacity ` — ` number ` (required in this object): minimum: ` 0 `; maximum: ` 1 `
        - ` pbr ` — ` object `: metallic (0 to 1), roughness (0.045 to 1) and dielectric\_ior (1 to 3).
- ` anyOf 2 ` — ` object `
    - ` kind ` — ` string ` (required in this object): enum: ` ["material"] `
    - ` value ` — ` object ` (required in this object): A physical material: its name and density, with its default look and a physical card when it has them.
        - ` appearance ` — ` object `: A look: its name, colour and opacity, and a physically based response when it has one.
            - ` color ` — ` array ` of (` integer `) (required in this object): Red, green and blue, 0 to 255. minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` name ` — ` string ` (required in this object)
            - ` opacity ` — ` number ` (required in this object): minimum: ` 0 `; maximum: ` 1 `
            - ` pbr ` — ` object `: metallic (0 to 1), roughness (0.045 to 1) and dielectric\_ior (1 to 3).
        - ` density_g_cm3 ` — ` number ` (required in this object): exclusiveMinimum: ` 0 `
        - ` name ` — ` string ` (required in this object)
        - ` physical_card ` — ` object `: Its validated engineering data, as material.inspect shows it.

### Structure: ` provenance `

- ` author ` — ` string `: Who made it: 1 to 256 bytes, without surrounding spaces or control characters.
- ` license ` — ` string ` (required in this object): Its licence, such as an SPDX expression: 1 to 128 bytes, without surrounding spaces or control characters.
- ` source_url ` — ` string `: Where it was published: 1 to 2048 bytes, without surrounding spaces or control characters.

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add an entry to a library, under a new id made from its name.",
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
      ],
      "description": "What the entry holds."
    },
    "library": {
      "description": "The library's id.",
      "type": "string"
    },
    "provenance": {
      "additionalProperties": false,
      "default": {
        "license": "LicenseRef-User-Provided"
      },
      "description": "Where it comes from. Default: user-provided.",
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
    "library",
    "definition"
  ],
  "title": "LibraryEntryAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.create\` and the \`library.entry.\*\` writes return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file ` | ` string ` | Yes | The file written, from the library's folder, with \`/\` between names (for a removal: where it moved). |  |
| ` library ` | ` string ` | Yes | The library's id. |  |
| ` entry ` | ` string \| null ` | No | The entry's id, for an entry's write. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` revision ` | ` string \| null ` | No | The entry's revision after the write (for a removal: the one removed). |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.create` and the `library.entry.*` writes return.",
  "properties": {
    "entry": {
      "description": "The entry's id, for an entry's write.",
      "type": [
        "string",
        "null"
      ]
    },
    "file": {
      "description": "The file written, from the library's folder, with `/` between names (for a removal: where\nit moved).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "library": {
      "description": "The library's id.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "revision": {
      "description": "The entry's revision after the write (for a removal: the one removed).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "library",
    "file"
  ],
  "title": "LibraryWritten",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
library: id, definition: {kind: material | appearance, value}, provenance?; a new file under a new id; never in a read-only place or the built-in library
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plus",
  "id": "library.entry.add",
  "label": "Add Library Entry",
  "panel": "",
  "params": "library: id, definition: {kind: material | appearance, value}, provenance?; a new file under a new id; never in a read-only place or the built-in library",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
