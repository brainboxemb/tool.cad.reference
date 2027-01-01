{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/appearance.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/appearance.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/appearance.list.json)

## Input JSON Schema

\`appearance.list\` takes two optional parameters: \`body\` and \`active\_only\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active_only ` | ` boolean \| null ` | No | When \`true\`, include only overrides whose body or component exists in the active model (excluding removed, suppressed, rolled-back or orphaned targets). Default: \`false\`. | default: ` null ` |
| ` body ` | ` string \| null ` | No | A body (or a placed copy's name, \`KB (K:2)\`, for the body it shows): the reply adds \`body\`, its resolved look and its faces' looks. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`appearance.list` takes two optional parameters: `body` and `active_only`.",
  "properties": {
    "active_only": {
      "default": null,
      "description": "When `true`, include only overrides whose body or component exists in the active model\n(excluding removed, suppressed, rolled-back or orphaned targets). Default: `false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "A body (or a placed copy's name, `KB (K:2)`, for the body it shows): the reply adds\n`body`, its resolved look and its faces' looks.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "AppearanceListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`appearance.list\` returns: the looks the design assigns, by look and by target.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` object ` | Yes | The bodies with a look of their own, by name. |  |
| ` components ` | ` array ` of ([` ComponentLookReply `](#output-json-schema-type-componentlookreply)) | Yes | The components with a look of their own. |  |
| ` faces ` | ` array ` of ([` FaceLookReply `](#output-json-schema-type-facelookreply)) | Yes | The faces with a look of their own. |  |
| ` in_design ` | ` array ` of ([` LookInDesign `](#output-json-schema-type-lookindesign)) | Yes | Each look the design uses, with where it is used. |  |
| ` body ` | [` BodyLooks `](#output-json-schema-type-bodylooks) \| ` null ` | No | With \`body\`: that body's resolved look and its faces'. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inactive_bodies ` | ` array ` of (` string `) | No | Body names with saved overrides that are not in the active model (removed, suppressed, rolled back or orphaned); \`appearance.chain\` cannot target them while inactive. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` body `

- ` anyOf 1 ` — [` BodyLooks `](#output-json-schema-type-bodylooks)
- ` anyOf 2 ` — ` null `

### Structure: ` components `

- ` Array item ` — [` ComponentLookReply `](#output-json-schema-type-componentlookreply)

### Structure: ` faces `

- ` Array item ` — [` FaceLookReply `](#output-json-schema-type-facelookreply)

### Structure: ` in_design `

- ` Array item ` — [` LookInDesign `](#output-json-schema-type-lookindesign)

### Structure: ` inactive_bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BodyLooks

` object `

A body's resolved look and its faces' looks.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | Yes | The look it shows (its own, else its component's, else its material's), or \`null\`. |  |
| ` color ` | ` array \| null ` | Yes | The colour it is drawn in, \`\[r, g, b\]\` from 0 to 1, or \`null\` for the default. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` faces ` | ` array ` of ([` FaceIndexLook `](#output-json-schema-type-faceindexlook)) | Yes | Its faces with a look (their own or imported), by face index. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ComponentLookReply

` object `

A component's own look.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) | Yes |  |  |
| ` component ` | ` integer ` | Yes | The component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EmissiveReply

` object `

A look's glow, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` strength ` | ` number ` | Yes | Above 0; 1 gives off exactly that colour. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceIndexLook

` object `

A face's look, by the face's index in \`model.faces\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) | Yes |  |  |
| ` face ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceLookReply

` object `

A face's own look.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) | Yes |  |  |
| ` body ` | ` string ` | Yes |  |  |
| ` point ` | ` array ` of (` number `) | Yes | \`\[x, y, z\]\` in mm: the point the look was given at. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FaceSpot

` object `

A face with a look of its own: its body and the point on it the look was given at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` point ` | ` array ` of (` number `) | Yes | \`\[x, y, z\]\` in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ImportedFace

` object `

A face that shows the colour its file gave it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` face ` | ` integer ` | Yes | The face's zero-based index, as \`model.faces\` counts them. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LookInDesign

` object `

A look the design shows: the bodies, faces and components it is given to, and the bodies and faces that show it without being given it (a physical material's look, an imported colour).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Bodies the look is given to. |  |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` components ` | ` array ` of (` integer `) | Yes | Components the look is given to, by id. |  |
| ` faces ` | ` array ` of ([` FaceSpot `](#output-json-schema-type-facespot)) | Yes | Faces the look is given to. |  |
| ` imported_bodies ` | ` array ` of (` string `) | Yes | Bodies with no look in this design that show the colour they were imported with. |  |
| ` imported_faces ` | ` array ` of ([` ImportedFace `](#output-json-schema-type-importedface)) | Yes | Faces that show the colour the file gave them. |  |
| ` material_bodies ` | ` array ` of (` string `) | Yes | Bodies with no look of their own, nor their component's, that show their physical material's look. |  |
| ` name ` | ` string ` | Yes | The library appearance's or recipe's name, or the look's label (\`Custom\` for a plain colour). |  |
| ` opacity ` | ` number ` | Yes | 0 (clear) to 1 (opaque). | format: ` "double" ` |
| ` sources ` | ` array ` of ([` LookSourceReply `](#output-json-schema-type-looksourcereply)) | Yes | Where the look comes from, each source once, in this order: \`assigned\` (given in this design: \`bodies\`, \`faces\`, \`components\`), \`material\`, \`imported\`. |  |
| ` emissive ` | [` EmissiveReply `](#output-json-schema-type-emissivereply) \| ` null ` | No | Its glow, when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` pbr ` | [` PbrReply `](#output-json-schema-type-pbrreply) \| ` null ` | No | Its opaque PBR response, when it has one. |  |


#### Output JSON Schema type LookReply

` object `

A look, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` name ` | ` string ` | Yes | The library appearance's or recipe's name, or the look's label (\`Custom\` for a plain colour). |  |
| ` opacity ` | ` number ` | Yes | 0 (clear) to 1 (opaque). | format: ` "double" ` |
| ` emissive ` | [` EmissiveReply `](#output-json-schema-type-emissivereply) \| ` null ` | No | Its glow, when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` pbr ` | [` PbrReply `](#output-json-schema-type-pbrreply) \| ` null ` | No | Its opaque PBR response, when it has one. |  |


#### Output JSON Schema type LookSourceReply

` "assigned" ` \| ` "material" ` \| ` "imported" `

Where a look in the design comes from.

- ` oneOf 1 ` — ` "assigned" `: Given to bodies, faces or components in this design.
- ` oneOf 2 ` — ` "material" `: A body's physical material.
- ` oneOf 3 ` — ` "imported" `: The file a body was imported from.

#### Output JSON Schema type PbrReply

` object `

A look's PBR response, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dielectric_ior ` | ` number ` | Yes |  | format: ` "double" ` |
| ` metallic ` | ` number ` | Yes |  | format: ` "double" ` |
| ` roughness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyLooks": {
      "description": "A body's resolved look and its faces' looks.",
      "properties": {
        "appearance": {
          "anyOf": [
            {
              "$ref": "#/$defs/LookReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "The look it shows (its own, else its component's, else its material's), or `null`."
        },
        "color": {
          "description": "The colour it is drawn in, `[r, g, b]` from 0 to 1, or `null` for the default.",
          "items": {
            "format": "float",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "faces": {
          "description": "Its faces with a look (their own or imported), by face index.",
          "items": {
            "$ref": "#/$defs/FaceIndexLook"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "name",
        "appearance",
        "color",
        "faces"
      ],
      "type": "object"
    },
    "ComponentLookReply": {
      "description": "A component's own look.",
      "properties": {
        "appearance": {
          "$ref": "#/$defs/LookReply"
        },
        "component": {
          "description": "The component's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "component",
        "appearance"
      ],
      "type": "object"
    },
    "EmissiveReply": {
      "description": "A look's glow, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "strength": {
          "description": "Above 0; 1 gives off exactly that colour.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "color",
        "strength"
      ],
      "type": "object"
    },
    "FaceIndexLook": {
      "description": "A face's look, by the face's index in `model.faces`.",
      "properties": {
        "appearance": {
          "$ref": "#/$defs/LookReply"
        },
        "face": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "face",
        "appearance"
      ],
      "type": "object"
    },
    "FaceLookReply": {
      "description": "A face's own look.",
      "properties": {
        "appearance": {
          "$ref": "#/$defs/LookReply"
        },
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "`[x, y, z]` in mm: the point the look was given at.",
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
        "point",
        "appearance"
      ],
      "type": "object"
    },
    "FaceSpot": {
      "description": "A face with a look of its own: its body and the point on it the look was given at.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "`[x, y, z]` in mm.",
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
    "ImportedFace": {
      "description": "A face that shows the colour its file gave it.",
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "description": "The face's zero-based index, as `model.faces` counts them.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "face"
      ],
      "type": "object"
    },
    "LookInDesign": {
      "description": "A look the design shows: the bodies, faces and components it is given to, and the bodies and\nfaces that show it without being given it (a physical material's look, an imported colour).",
      "properties": {
        "bodies": {
          "description": "Bodies the look is given to.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "components": {
          "description": "Components the look is given to, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "emissive": {
          "anyOf": [
            {
              "$ref": "#/$defs/EmissiveReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its glow, when it has one."
        },
        "faces": {
          "description": "Faces the look is given to.",
          "items": {
            "$ref": "#/$defs/FaceSpot"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "imported_bodies": {
          "description": "Bodies with no look in this design that show the colour they were imported with.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "imported_faces": {
          "description": "Faces that show the colour the file gave them.",
          "items": {
            "$ref": "#/$defs/ImportedFace"
          },
          "type": "array"
        },
        "material_bodies": {
          "description": "Bodies with no look of their own, nor their component's, that show their physical\nmaterial's look.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "name": {
          "description": "The library appearance's or recipe's name, or the look's label (`Custom` for a plain\ncolour).",
          "type": "string"
        },
        "opacity": {
          "description": "0 (clear) to 1 (opaque).",
          "format": "double",
          "type": "number"
        },
        "pbr": {
          "anyOf": [
            {
              "$ref": "#/$defs/PbrReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its opaque PBR response, when it has one."
        },
        "sources": {
          "description": "Where the look comes from, each source once, in this order: `assigned` (given in this\ndesign: `bodies`, `faces`, `components`), `material`, `imported`.",
          "items": {
            "$ref": "#/$defs/LookSourceReply"
          },
          "type": "array"
        }
      },
      "required": [
        "name",
        "color",
        "opacity",
        "sources",
        "bodies",
        "faces",
        "components",
        "material_bodies",
        "imported_bodies",
        "imported_faces"
      ],
      "type": "object"
    },
    "LookReply": {
      "description": "A look, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "emissive": {
          "anyOf": [
            {
              "$ref": "#/$defs/EmissiveReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its glow, when it has one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The library appearance's or recipe's name, or the look's label (`Custom` for a plain\ncolour).",
          "type": "string"
        },
        "opacity": {
          "description": "0 (clear) to 1 (opaque).",
          "format": "double",
          "type": "number"
        },
        "pbr": {
          "anyOf": [
            {
              "$ref": "#/$defs/PbrReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its opaque PBR response, when it has one."
        }
      },
      "required": [
        "name",
        "color",
        "opacity"
      ],
      "type": "object"
    },
    "LookSourceReply": {
      "description": "Where a look in the design comes from.",
      "oneOf": [
        {
          "const": "assigned",
          "description": "Given to bodies, faces or components in this design.",
          "type": "string"
        },
        {
          "const": "material",
          "description": "A body's physical material.",
          "type": "string"
        },
        {
          "const": "imported",
          "description": "The file a body was imported from.",
          "type": "string"
        }
      ]
    },
    "PbrReply": {
      "description": "A look's PBR response, as the appearance commands report it.",
      "properties": {
        "dielectric_ior": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "metallic": {
          "format": "double",
          "type": "number"
        },
        "roughness": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "metallic",
        "roughness",
        "dielectric_ior"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `appearance.list` returns: the looks the design assigns, by look and by target.",
  "properties": {
    "bodies": {
      "additionalProperties": {
        "$ref": "#/$defs/LookReply"
      },
      "description": "The bodies with a look of their own, by name.",
      "type": "object"
    },
    "body": {
      "anyOf": [
        {
          "$ref": "#/$defs/BodyLooks"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `body`: that body's resolved look and its faces'."
    },
    "components": {
      "description": "The components with a look of their own.",
      "items": {
        "$ref": "#/$defs/ComponentLookReply"
      },
      "type": "array"
    },
    "faces": {
      "description": "The faces with a look of their own.",
      "items": {
        "$ref": "#/$defs/FaceLookReply"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "in_design": {
      "description": "Each look the design uses, with where it is used.",
      "items": {
        "$ref": "#/$defs/LookInDesign"
      },
      "type": "array"
    },
    "inactive_bodies": {
      "description": "Body names with saved overrides that are not in the active model (removed, suppressed,\nrolled back or orphaned); `appearance.chain` cannot target them while inactive.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "in_design",
    "bodies",
    "faces",
    "components"
  ],
  "title": "AppearanceListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: name (or a placed copy's, `KB (K:2)`: the body it shows); active_only?: bool (default false; true omits overrides whose body or component is not in the active model) → assigned appearances (inactive_bodies lists body overrides absent from the active model); in_design: every look the design shows, with sources (assigned|material|imported), the bodies, faces and components it is given to, material_bodies, imported_bodies and imported_faces [{body, face}]; with body, its resolved look and its faces' (face index, look)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "appearance.list",
  "label": "List Appearances",
  "panel": "",
  "params": "body?: name (or a placed copy's, `KB (K:2)`: the body it shows); active_only?: bool (default false; true omits overrides whose body or component is not in the active model) → assigned appearances (inactive_bodies lists body overrides absent from the active model); in_design: every look the design shows, with sources (assigned|material|imported), the bodies, faces and components it is given to, material_bodies, imported_bodies and imported_faces [{body, face}]; with body, its resolved look and its faces' (face index, look)",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
