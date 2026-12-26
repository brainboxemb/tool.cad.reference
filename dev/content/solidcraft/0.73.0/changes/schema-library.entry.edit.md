{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.entry.edit.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.edit.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Change an entry, when its file still holds the revision the caller read.",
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
        "description": "What the entry holds now; its kind can't change."
      },
      "entry": {
        "description": "The entry's id, as `library.entry.list` gives it.",
        "type": "string"
      },
      "provenance": {
        "anyOf": [
          {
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
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "Where it comes from now. Default: as it was."
      },
      "revision": {
        "description": "The revision read with it: 64 hex digits. A file that holds another is refused.",
        "type": "string"
      }
    },
    "required": [
      "entry",
      "revision",
      "definition"
    ],
    "title": "LibraryEntryEditParams",
    "type": "object"
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
