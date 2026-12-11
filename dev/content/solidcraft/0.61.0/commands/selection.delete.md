{
  "referenceBackend": "solidcraft",
  "referenceCategory": "selection",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "selection.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/selection.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/selection.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/selection.delete.json)

## Input JSON Schema

Delete what is selected, in one undo step: sketch entities (while sketching), timeline features and sketches (with the features that depend on them), construction planes and axes, bodies (a Remove feature from here on in the timeline), occurrences and components, canvases, point clouds and joints. \`dry\_run\` reports what would go and what would fail without changing anything. Give something to delete in \`items\` or one of the lists; otherwise the call is refused. With a drawing open, \`items\` may instead name its views, dimensions, balloons, notes and placed symbols (\`\{"type": "drawing", "drawing": id, "object": id\}\`), deleted apart from the model.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all_bodies ` | ` boolean \| null ` | No | Delete every shown body as well, by scope rather than by name: what Select All selected (\`selection.get\` reports it as \`all\_bodies\`). Locked bodies stay. Default: false. | default: ` null ` |
| ` canvases ` | [` IdList `](#input-json-schema-type-idlist) \| ` null ` | No | Canvases and decals to delete, by id or name. Only the first 10000 are read. |  |
| ` components ` | [` IdList `](#input-json-schema-type-idlist) \| ` null ` | No | Components to delete, by id or name (not the design itself). Only the first 10000 are read. |  |
| ` contents ` | ` string ` | No | \`delete\`: a view in \`items\` also takes the views projected or cut from it, which are otherwise refused, naming them. Read only for a drawing's objects. | enum: ` ["delete"] ` |
| ` dry_run ` | ` boolean \| null ` | No | Only report what would be deleted and what would fail, and change nothing. Default: false. | default: ` null ` |
| ` items ` | [` SelectionItems `](#input-json-schema-type-selectionitems) \| ` null ` | No | What to delete, as selection items: \`\{"type": "feature", "id": 3\}\`, \`\{"type": "body", "name": "Body1"\}\`, \`\{"type": "sketch\_curve", "id": "c1"\}\` and so on. At most 10000. Items that can't be deleted (an origin plane, an edge or vertex, a profile outside the sketch being edited) are named in \`skipped\`. |  |
| ` joints ` | [` JointList `](#input-json-schema-type-jointlist) \| ` null ` | No | Joints to delete, by id or name (at most 10000). |  |
| ` occurrences ` | [` IdList `](#input-json-schema-type-idlist) \| ` null ` | No | Occurrences to delete, by id or name. One goes alone while its component has others; the last one takes the component. Only the first 10000 are read. |  |
| ` point_clouds ` | [` IdList `](#input-json-schema-type-idlist) \| ` null ` | No | Point clouds to delete, by id or name. Only the first 10000 are read. |  |
| ` preserve_projection_link ` | ` boolean ` | No | Keep identifiable surviving projection edges linked when deleting sketch geometry. Default: false, break the remaining link. | default: ` false ` |


### Structure: ` canvases `

- ` anyOf 1 ` — [` IdList `](#input-json-schema-type-idlist)
- ` anyOf 2 ` — ` null `

### Structure: ` components `

- ` anyOf 1 ` — [` IdList `](#input-json-schema-type-idlist)
- ` anyOf 2 ` — ` null `

### Structure: ` items `

- ` anyOf 1 ` — [` SelectionItems `](#input-json-schema-type-selectionitems)
- ` anyOf 2 ` — ` null `

### Structure: ` joints `

- ` anyOf 1 ` — [` JointList `](#input-json-schema-type-jointlist)
- ` anyOf 2 ` — ` null `

### Structure: ` occurrences `

- ` anyOf 1 ` — [` IdList `](#input-json-schema-type-idlist)
- ` anyOf 2 ` — ` null `

### Structure: ` point_clouds `

- ` anyOf 1 ` — [` IdList `](#input-json-schema-type-idlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type IdList

` array ` of (` string ` \| ` integer `)

Ids (numbers) or names. Anything else is ignored.

- ` Array item ` — ` string ` \| ` integer `
    - ` anyOf 1 ` — ` string `
    - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type JointList

` array ` of (` string ` \| ` integer `)

Joint ids (numbers) or names. maxItems: ` 10000 `

- ` Array item ` — ` string ` \| ` integer `
    - ` anyOf 1 ` — ` string `
    - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type SelectionItems

` array ` of (` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `)

Selection items: objects with a \`type\` and the keys that type needs. maxItems: ` 10000 `

- ` Array item ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `
    - ` anyOf 1 ` — ` object `
        - ` path ` — ` array ` of (` integer `) (required in this object)
            - ` Array item ` — ` integer `: minimum: ` 0 `
        - ` type ` — ` string ` (required in this object): enum: ` ["occurrence"] `
    - ` anyOf 2 ` — ` object `
        - ` name ` — ` string ` (required in this object)
        - ` type ` — ` string ` (required in this object): enum: ` ["body"] `
    - ` anyOf 3 ` — ` object `
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` point ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` type ` — ` string ` (required in this object): enum: ` ["edge"] `
    - ` anyOf 4 ` — ` object `
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` point ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` type ` — ` string ` (required in this object): enum: ` ["face"] `
    - ` anyOf 5 ` — ` object `
        - ` id ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` type ` — ` string ` (required in this object): enum: ` ["feature"] `
    - ` anyOf 6 ` — ` object `
        - ` drawing ` — ` string ` (required in this object): pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `
        - ` object ` — ` string ` (required in this object): pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `
        - ` type ` — ` string ` (required in this object): enum: ` ["drawing"] `
    - ` anyOf 7 ` — ` object `
        - ` id ` — ` string ` (required in this object)
        - ` sketch ` — ` integer `: minimum: ` 0 `
        - ` type ` — ` string ` (required in this object): enum: ` ["sketch_curve"] `
    - ` anyOf 8 ` — ` object `
        - ` id ` — ` string ` (required in this object)
        - ` type ` — ` string ` (required in this object): enum: ` ["sketch_point"] `
    - ` anyOf 9 ` — ` object `
        - ` id ` — ` string ` (required in this object)
        - ` type ` — ` string ` (required in this object): enum: ` ["sketch_midpoint"] `
    - ` anyOf 10 ` — ` object `
        - ` id ` — ` string ` (required in this object)
        - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` type ` — ` string ` (required in this object): enum: ` ["external_sketch_curve"] `
    - ` anyOf 11 ` — ` object `
        - ` id ` — ` string ` (required in this object)
        - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` type ` — ` string ` (required in this object): enum: ` ["external_sketch_point"] `
    - ` anyOf 12 ` — ` object `
        - ` id ` — ` string ` (required in this object)
        - ` type ` — ` string ` (required in this object): enum: ` ["sketch_constraint"] `
    - ` anyOf 13 ` — ` object `
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` sketch ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` type ` — ` string ` (required in this object): enum: ` ["profile"] `
    - ` anyOf 14 ` — ` object `
        - ` name ` — ` string ` (required in this object)
        - ` type ` — ` string ` (required in this object): enum: ` ["plane"] `
    - ` anyOf 15 ` — ` object `
        - ` name ` — ` string ` (required in this object)
        - ` type ` — ` string ` (required in this object): enum: ` ["construction_point"] `
    - ` anyOf 16 ` — ` object `
        - ` name ` — ` string ` (required in this object)
        - ` type ` — ` string ` (required in this object): enum: ` ["axis"] `
    - ` anyOf 17 ` — ` object `
        - ` body ` — ` string ` (required in this object)
        - ` point ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` type ` — ` string ` (required in this object): enum: ` ["vertex"] `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdList": {
      "description": "Ids (numbers) or names. Anything else is ignored.",
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "type": "array"
    },
    "JointList": {
      "description": "Joint ids (numbers) or names.",
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "SelectionItems": {
      "description": "Selection items: objects with a `type` and the keys that type needs.",
      "items": {
        "anyOf": [
          {
            "properties": {
              "path": {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "type": "array"
              },
              "type": {
                "enum": [
                  "occurrence"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "path"
            ],
            "type": "object"
          },
          {
            "properties": {
              "name": {
                "type": "string"
              },
              "type": {
                "enum": [
                  "body"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "name"
            ],
            "type": "object"
          },
          {
            "properties": {
              "body": {
                "type": "string"
              },
              "index": {
                "minimum": 0,
                "type": "integer"
              },
              "point": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "type": {
                "enum": [
                  "edge"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "body",
              "index",
              "point"
            ],
            "type": "object"
          },
          {
            "properties": {
              "body": {
                "type": "string"
              },
              "index": {
                "minimum": 0,
                "type": "integer"
              },
              "point": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "type": {
                "enum": [
                  "face"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "body",
              "index",
              "point"
            ],
            "type": "object"
          },
          {
            "properties": {
              "id": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "feature"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "id"
            ],
            "type": "object"
          },
          {
            "properties": {
              "drawing": {
                "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
                "type": "string"
              },
              "object": {
                "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
                "type": "string"
              },
              "type": {
                "enum": [
                  "drawing"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "drawing",
              "object"
            ],
            "type": "object"
          },
          {
            "properties": {
              "id": {
                "type": "string"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "sketch_curve"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "id"
            ],
            "type": "object"
          },
          {
            "properties": {
              "id": {
                "type": "string"
              },
              "type": {
                "enum": [
                  "sketch_point"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "id"
            ],
            "type": "object"
          },
          {
            "properties": {
              "id": {
                "type": "string"
              },
              "type": {
                "enum": [
                  "sketch_midpoint"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "id"
            ],
            "type": "object"
          },
          {
            "properties": {
              "id": {
                "type": "string"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "external_sketch_curve"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "sketch",
              "id"
            ],
            "type": "object"
          },
          {
            "properties": {
              "id": {
                "type": "string"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "external_sketch_point"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "sketch",
              "id"
            ],
            "type": "object"
          },
          {
            "properties": {
              "id": {
                "type": "string"
              },
              "type": {
                "enum": [
                  "sketch_constraint"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "id"
            ],
            "type": "object"
          },
          {
            "properties": {
              "index": {
                "minimum": 0,
                "type": "integer"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "profile"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "sketch",
              "index"
            ],
            "type": "object"
          },
          {
            "properties": {
              "name": {
                "type": "string"
              },
              "type": {
                "enum": [
                  "plane"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "name"
            ],
            "type": "object"
          },
          {
            "properties": {
              "name": {
                "type": "string"
              },
              "type": {
                "enum": [
                  "construction_point"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "name"
            ],
            "type": "object"
          },
          {
            "properties": {
              "name": {
                "type": "string"
              },
              "type": {
                "enum": [
                  "axis"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "name"
            ],
            "type": "object"
          },
          {
            "properties": {
              "body": {
                "type": "string"
              },
              "point": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "type": {
                "enum": [
                  "vertex"
                ],
                "type": "string"
              }
            },
            "required": [
              "type",
              "body",
              "point"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete what is selected, in one undo step: sketch entities (while sketching), timeline features\nand sketches (with the features that depend on them), construction planes and axes, bodies (a\nRemove feature from here on in the timeline), occurrences and components, canvases, point\nclouds and joints. `dry_run` reports what would go and what would fail without changing\nanything. Give something to delete in `items` or one of the lists; otherwise the call is\nrefused. With a drawing open, `items` may instead name its views, dimensions, balloons, notes\nand placed symbols (`{\"type\": \"drawing\", \"drawing\": id, \"object\": id}`), deleted apart from the model.",
  "properties": {
    "all_bodies": {
      "default": null,
      "description": "Delete every shown body as well, by scope rather than by name: what Select All selected\n(`selection.get` reports it as `all_bodies`). Locked bodies stay. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "canvases": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Canvases and decals to delete, by id or name. Only the first 10000 are read."
    },
    "components": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Components to delete, by id or name (not the design itself). Only the first 10000 are\nread."
    },
    "contents": {
      "description": "`delete`: a view in `items` also takes the views projected or cut from it, which are\notherwise refused, naming them. Read only for a drawing's objects.",
      "enum": [
        "delete"
      ],
      "type": "string"
    },
    "dry_run": {
      "default": null,
      "description": "Only report what would be deleted and what would fail, and change nothing. Default:\nfalse.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "items": {
      "anyOf": [
        {
          "$ref": "#/$defs/SelectionItems"
        },
        {
          "type": "null"
        }
      ],
      "description": "What to delete, as selection items: `{\"type\": \"feature\", \"id\": 3}`, `{\"type\": \"body\",\n\"name\": \"Body1\"}`, `{\"type\": \"sketch_curve\", \"id\": \"c1\"}` and so on. At most 10000. Items\nthat can't be deleted (an origin plane, an edge or vertex, a profile outside the sketch\nbeing edited) are named in `skipped`."
    },
    "joints": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Joints to delete, by id or name (at most 10000)."
    },
    "occurrences": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Occurrences to delete, by id or name. One goes alone while its component has others; the\nlast one takes the component. Only the first 10000 are read."
    },
    "point_clouds": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Point clouds to delete, by id or name. Only the first 10000 are read."
    },
    "preserve_projection_link": {
      "default": false,
      "description": "Keep identifiable surviving projection edges linked when deleting sketch geometry. Default: false, break the remaining link.",
      "type": "boolean"
    }
  },
  "title": "SelectionDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`selection.delete\` returns. With \`dry\_run\` it says what would happen.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies still there that got a Remove feature, by name. |  |
| ` deleted ` | ` array ` of (` string `) | Yes | The names of the timeline features that went (or would go), the selected ones and those that depended on them. |  |
| ` deleted_joints ` | ` array ` of (` integer `) | Yes | The ids of the joints that went (or would go): the ones asked for, and those on an occurrence deleted. |  |
| ` skipped ` | ` array ` of (` string `) | Yes | Why some items were not deleted (an origin plane, an edge or vertex, …), each reason once. |  |
| ` would_fail ` | ` array ` of (` string `) | Yes | The names of the features that would fail (or now fail) to rebuild without what went, also those after a rolled-back marker. |  |
| ` balloons ` | ` array \| null ` | No | A drawing's delete: the ids of the balloons that went, with their views or on their own. |  |
| ` centre_lines ` | ` array \| null ` | No | A drawing's delete: the ids of the manual centre lines that went, with their views or on their own. |  |
| ` centre_marks ` | ` array \| null ` | No | A drawing's delete: the ids of the manual centre marks that went, with their views or on their own. |  |
| ` datum_features ` | ` array \| null ` | No | A drawing's delete: the ids of the datum features that went. Frames naming their letters stay and need attention. |  |
| ` dimensions ` | ` array \| null ` | No | A drawing's delete: the ids of the dimensions that went, with their views or on their own. |  |
| ` emptied_ink_sketches ` | ` array ` of (` integer `) | No | The ids of sketches removed as they became empty when their ink strokes were deleted. These sketches are also included by name in \`deleted\`. |  |
| ` feature_frames ` | ` array \| null ` | No | A drawing's delete: the ids of the feature control frames that went, with their views or dimensions or on their own. |  |
| ` fills ` | ` array \| null ` | No | A drawing's delete: the ids of the fills that went with their views. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` images ` | ` array \| null ` | No | A drawing's delete: ids of placed images that went, when any were selected. |  |
| ` notes ` | ` array \| null ` | No | A drawing's delete: the ids of the notes that went, with their views or on their own. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` placed_symbols ` | ` array \| null ` | No | A drawing's delete: the ids of the placed symbols that went, with their views or on their own. |  |
| ` sketches ` | ` array \| null ` | No | A drawing's delete: the ids of the sketches that went with their views. |  |
| ` views ` | ` array \| null ` | No | A drawing's delete: the ids of the views that went, asked for or with them. |  |
| ` warnings ` | ` array ` of (` string `) | No | For each Delete Face it made that deleted faces beyond its pick, which (\`GrownFaces::notice\`). |  |


### Structure: ` balloons `

- ` Array item ` — ` string `

### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` centre_lines `

- ` Array item ` — ` string `

### Structure: ` centre_marks `

- ` Array item ` — ` string `

### Structure: ` datum_features `

- ` Array item ` — ` string `

### Structure: ` deleted `

- ` Array item ` — ` string `

### Structure: ` deleted_joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` dimensions `

- ` Array item ` — ` string `

### Structure: ` emptied_ink_sketches `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` feature_frames `

- ` Array item ` — ` string `

### Structure: ` fills `

- ` Array item ` — ` string `

### Structure: ` images `

- ` Array item ` — ` string `

### Structure: ` notes `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` placed_symbols `

- ` Array item ` — ` string `

### Structure: ` sketches `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — ` string `

### Structure: ` views `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Structure: ` would_fail `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `selection.delete` returns. With `dry_run` it says what would happen.",
  "properties": {
    "balloons": {
      "description": "A drawing's delete: the ids of the balloons that went, with their views or on their own.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "bodies": {
      "description": "The bodies still there that got a Remove feature, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "centre_lines": {
      "description": "A drawing's delete: the ids of the manual centre lines that went, with their views or on their own.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "centre_marks": {
      "description": "A drawing's delete: the ids of the manual centre marks that went, with their views or on their own.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "datum_features": {
      "description": "A drawing's delete: the ids of the datum features that went. Frames naming their letters stay\nand need attention.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "deleted": {
      "description": "The names of the timeline features that went (or would go), the selected ones and those\nthat depended on them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "deleted_joints": {
      "description": "The ids of the joints that went (or would go): the ones asked for, and those on an\noccurrence deleted.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "dimensions": {
      "description": "A drawing's delete: the ids of the dimensions that went, with their views or on their own.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "emptied_ink_sketches": {
      "description": "The ids of sketches removed as they became empty when their ink strokes were deleted.\nThese sketches are also included by name in `deleted`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "feature_frames": {
      "description": "A drawing's delete: the ids of the feature control frames that went, with their views or\ndimensions or on their own.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "fills": {
      "description": "A drawing's delete: the ids of the fills that went with their views.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "images": {
      "description": "A drawing's delete: ids of placed images that went, when any were selected.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "notes": {
      "description": "A drawing's delete: the ids of the notes that went, with their views or on their own.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "placed_symbols": {
      "description": "A drawing's delete: the ids of the placed symbols that went, with their views or on their own.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "sketches": {
      "description": "A drawing's delete: the ids of the sketches that went with their views.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "skipped": {
      "description": "Why some items were not deleted (an origin plane, an edge or vertex, …), each reason once.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "views": {
      "description": "A drawing's delete: the ids of the views that went, asked for or with them.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "warnings": {
      "description": "For each Delete Face it made that deleted faces beyond its pick, which (`GrownFaces::notice`).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "would_fail": {
      "description": "The names of the features that would fail (or now fail) to rebuild without what went,\nalso those after a rolled-back marker.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "deleted",
    "deleted_joints",
    "bodies",
    "would_fail",
    "skipped"
  ],
  "title": "SelectionDeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
items?: [selection items]; components?, occurrences?, canvases?, point_clouds?, joints?: [ids or names]; preserve_projection_link?: bool (default false, passed to sketch.delete including dry_run); dry_run?: bool → deleted, emptied_ink_sketches (if any), deleted_joints, would_fail, skipped (one undo step). With a drawing open, items are its views, annotations (feature control frames and datum features too), placed symbols and placed images ({type: drawing, drawing, object}); each view takes its annotations and placed symbols with it; a view with views projected or cut from it is refused, naming them, unless they are in items or contents: delete takes them too → views, dimensions, balloons, notes, centre_marks, centre_lines, placed_symbols, sketches, fills, images?, feature_frames?, datum_features?: [the ids that went], deleted: the names of the views that went with those asked for
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "selection.delete",
  "label": "Delete",
  "panel": "",
  "params": "items?: [selection items]; components?, occurrences?, canvases?, point_clouds?, joints?: [ids or names]; preserve_projection_link?: bool (default false, passed to sketch.delete including dry_run); dry_run?: bool → deleted, emptied_ink_sketches (if any), deleted_joints, would_fail, skipped (one undo step). With a drawing open, items are its views, annotations (feature control frames and datum features too), placed symbols and placed images ({type: drawing, drawing, object}); each view takes its annotations and placed symbols with it; a view with views projected or cut from it is refused, naming them, unless they are in items or contents: delete takes them too → views, dimensions, balloons, notes, centre_marks, centre_lines, placed_symbols, sketches, fills, images?, feature_frames?, datum_features?: [the ids that went], deleted: the names of the views that went with those asked for",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/selection.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/selection.delete.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/selection.delete.md) | metadata changed | output: modified |
| [0.53.0](../../0.53.0/commands/selection.delete.md) | metadata changed | output: modified |
| [0.52.0](../../0.52.0/commands/selection.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/selection.delete.md) | metadata changed | input: modified, output: modified |
| [0.49.0](../../0.49.0/commands/selection.delete.md) | unchanged | input: modified |
| [0.48.1](../../0.48.1/commands/selection.delete.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/selection.delete.md) | metadata changed | unchanged |
| [0.43.0](../../0.43.0/commands/selection.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/selection.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
