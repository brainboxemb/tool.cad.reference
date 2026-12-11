{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "library.apply",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/library.apply.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/library.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/library.apply.json)

## Input JSON Schema

Copy one library entry, at an exact revision, into this design in one undo step: an appearance onto bodies, faces or components, or a physical material (assigned to bodies).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes | The entry's qualified id, as \`library.inspect\` lists it (at most 129 bytes). |  |
| ` path ` | ` string ` | Yes | The library file. |  |
| ` revision ` | ` string ` | Yes | The entry's revision, as \`library.inspect\` lists it: the SHA-256 of its content, 64 hex digits. An entry whose content has changed since is refused. |  |
| ` name ` | ` string \| null ` | No | For a physical material: the name to give it in this design (1 to 128 bytes). Default: the entry's name. A material of that name already in the design is reused if it is the same, and refused if it differs. An appearance entry refuses it. |  |
| ` targets ` | [` LibraryTargets `](#input-json-schema-type-librarytargets) | No | What to copy it onto. An appearance needs at least one target; a physical material takes bodies only, and with none it is only added to the design. | default: ` {"bodies": [], "components": [], "faces": []} ` |


### Referenced types

#### Input JSON Schema type LibraryFace

` object `

A face, by its body and a point on it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` point ` | ` array ` of (` number `) | Yes | A point on the face. | minItems: ` 3 `; maxItems: ` 3 ` |


#### Input JSON Schema type LibraryTargets

` object `

What a library entry is copied onto: at most 1024 targets in all.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | No | Bodies, by name. | default: ` [] ` |
| ` components ` | ` array ` of (` string `) | No | Components, by name. | default: ` [] ` |
| ` faces ` | ` array ` of ([` LibraryFace `](#input-json-schema-type-libraryface)) | No | Faces, each by its body and a point on it (each coordinate finite and under 1e9 in size). | default: ` [] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "LibraryFace": {
      "additionalProperties": false,
      "description": "A face, by its body and a point on it.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "point": {
          "description": "A point on the face.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "body",
        "point"
      ],
      "type": "object"
    },
    "LibraryTargets": {
      "additionalProperties": false,
      "description": "What a library entry is copied onto: at most 1024 targets in all.",
      "properties": {
        "bodies": {
          "default": [],
          "description": "Bodies, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "components": {
          "default": [],
          "description": "Components, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "faces": {
          "default": [],
          "description": "Faces, each by its body and a point on it (each coordinate finite and under 1e9 in size).",
          "items": {
            "$ref": "#/$defs/LibraryFace"
          },
          "type": "array"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy one library entry, at an exact revision, into this design in one undo step: an\nappearance onto bodies, faces or components, or a physical material (assigned to bodies).",
  "properties": {
    "entry": {
      "description": "The entry's qualified id, as `library.inspect` lists it (at most 129 bytes).",
      "type": "string"
    },
    "name": {
      "description": "For a physical material: the name to give it in this design (1 to 128 bytes). Default:\nthe entry's name. A material of that name already in the design is reused if it is the\nsame, and refused if it differs. An appearance entry refuses it.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "description": "The library file.",
      "type": "string"
    },
    "revision": {
      "description": "The entry's revision, as `library.inspect` lists it: the SHA-256 of its content, 64 hex\ndigits. An entry whose content has changed since is refused.",
      "type": "string"
    },
    "targets": {
      "$ref": "#/$defs/LibraryTargets",
      "default": {
        "bodies": [],
        "components": [],
        "faces": []
      },
      "description": "What to copy it onto. An appearance needs at least one target; a physical material takes\nbodies only, and with none it is only added to the design."
    }
  },
  "required": [
    "path",
    "entry",
    "revision"
  ],
  "title": "LibraryApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.apply\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` copied ` | ` boolean ` | Yes | Always true: the entry's values were copied into the design, which keeps no link to the file. |  |
| ` entry ` | ` string ` | Yes | The entry copied. |  |
| ` result ` | ` object ` \| ` object ` | Yes | What was done with it. |  |
| ` revision ` | ` string ` | Yes | Its revision. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` result `

- ` anyOf 1 ` — ` object `: An appearance: what appearance.assign assigned it to, and the look.
    - ` appearance ` — ` object \| null ` (required in this object): The look assigned: name, colour (\`#rrggbb\`), opacity and pbr when it has one.
    - ` bodies ` — ` array ` of (` string `) (required in this object): The bodies.
        - ` Array item ` — ` string `
    - ` components ` — ` array ` of (` integer `) (required in this object): The components, by id.
        - ` Array item ` — ` integer `: minimum: ` 0 `
    - ` faces ` — ` array ` of (` object `) (required in this object): The faces, each by its body and the point given.
        - ` Array item ` — ` object `
            - ` body ` — ` string `
            - ` point ` — ` array ` of (` number `)
                - Further nesting: see exact JSON Schema.
- ` anyOf 2 ` — ` object `: A physical material: its name in this design, whether one already there was reused, and the bodies it was assigned to.
    - ` bodies ` — ` array ` of (` string `) (required in this object): The bodies.
        - ` Array item ` — ` string `
    - ` material ` — ` string ` (required in this object)
    - ` reused ` — ` boolean ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.apply` returns.",
  "properties": {
    "copied": {
      "description": "Always true: the entry's values were copied into the design, which keeps no link to the\nfile.",
      "type": "boolean"
    },
    "entry": {
      "description": "The entry copied.",
      "type": "string"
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
    "result": {
      "anyOf": [
        {
          "description": "An appearance: what appearance.assign assigned it to, and the look.",
          "properties": {
            "appearance": {
              "description": "The look assigned: name, colour (`#rrggbb`), opacity and pbr when it has one.",
              "type": [
                "object",
                "null"
              ]
            },
            "bodies": {
              "description": "The bodies.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "components": {
              "description": "The components, by id.",
              "items": {
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "faces": {
              "description": "The faces, each by its body and the point given.",
              "items": {
                "properties": {
                  "body": {
                    "type": "string"
                  },
                  "point": {
                    "items": {
                      "type": "number"
                    },
                    "type": "array"
                  }
                },
                "type": "object"
              },
              "type": "array"
            }
          },
          "required": [
            "bodies",
            "faces",
            "components",
            "appearance"
          ],
          "type": "object"
        },
        {
          "description": "A physical material: its name in this design, whether one already there was reused, and the bodies it was assigned to.",
          "properties": {
            "bodies": {
              "description": "The bodies.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "material": {
              "type": "string"
            },
            "reused": {
              "type": "boolean"
            }
          },
          "required": [
            "material",
            "reused",
            "bodies"
          ],
          "type": "object"
        }
      ],
      "description": "What was done with it."
    },
    "revision": {
      "description": "Its revision.",
      "type": "string"
    }
  },
  "required": [
    "entry",
    "revision",
    "copied",
    "result"
  ],
  "title": "LibraryApplied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path, entry: qualified ID, revision: exact content SHA-256; targets?: {bodies?, faces?: [{body,point}], components?}; name?: physical material name on import. Copies values in one undo step; material conflicts are explicit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "library.apply",
  "label": "Apply Local Library Entry",
  "panel": "",
  "params": "path, entry: qualified ID, revision: exact content SHA-256; targets?: {bodies?, faces?: [{body,point}], components?}; name?: physical material name on import. Copies values in one undo step; material conflicts are explicit",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/library.apply.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/library.apply.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/library.apply.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/library.apply.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/library.apply.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/library.apply.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/library.apply.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/library.apply.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/library.apply.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/library.apply.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/library.apply.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
