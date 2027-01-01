{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.entry.favorite",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.entry.favorite.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.entry.favorite.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.entry.favorite.json)

## Input JSON Schema

Star a library entry, or take its star away. A material entry's star is kept in the user's library favourites; an appearance entry's in the Render library's favourites, by its look, as \`appearance.favorite\` keeps one. The app keeps both; nothing in the design changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes | The entry's id, \`\<library id\>/\<entry id\>\`. Only an entry the session's libraries can use is starred. Any material's star can be taken away; an appearance's only while its entry can be read, since it is kept by the look. |  |
| ` favorite ` | ` boolean ` | Yes | true to star it, false to take the star away. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Star a library entry, or take its star away. A material entry's star is kept in the user's\nlibrary favourites; an appearance entry's in the Render library's favourites, by its look, as\n`appearance.favorite` keeps one. The app keeps both; nothing in the design changes.",
  "properties": {
    "entry": {
      "description": "The entry's id, `<library id>/<entry id>`. Only an entry the session's libraries can use is\nstarred. Any material's star can be taken away; an appearance's only while its entry can be\nread, since it is kept by the look.",
      "type": "string"
    },
    "favorite": {
      "description": "true to star it, false to take the star away.",
      "type": "boolean"
    }
  },
  "required": [
    "entry",
    "favorite"
  ],
  "title": "LibraryEntryFavoriteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.entry.favorite\` echoes, for the app to keep.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |  |
| ` favorite ` | ` boolean ` | Yes |  |  |
| ` kind ` | ` string \| null ` | Yes | \`material\` or \`appearance\`; none when the entry can't be read (only a material's star is kept by its id). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` look ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | No | An appearance entry's look, as \`appearance.favorite\` gives it. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` look `

- ` anyOf 1 ` — [` LookReply `](#output-json-schema-type-lookreply)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type EmissiveReply

` object `

A look's glow, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` strength ` | ` number ` | Yes | Above 0; 1 gives off exactly that colour. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
  "description": "What `library.entry.favorite` echoes, for the app to keep.",
  "properties": {
    "entry": {
      "type": "string"
    },
    "favorite": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "description": "`material` or `appearance`; none when the entry can't be read (only a material's star is\nkept by its id).",
      "type": [
        "string",
        "null"
      ]
    },
    "look": {
      "anyOf": [
        {
          "$ref": "#/$defs/LookReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "An appearance entry's look, as `appearance.favorite` gives it."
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
    "entry",
    "kind",
    "favorite"
  ],
  "title": "LibraryEntryFavorited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entry: id, favorite: bool → entry, kind, favorite, look? (an appearance's, as appearance.favorite gives it); only a usable entry is starred; any material's star can go, an appearance's while its entry can be read; at most 256 material stars and 256 Render library favorites; the app keeps them (a material's in library_favorites, an appearance's in render_library_favorites); no document change
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "star",
  "id": "library.entry.favorite",
  "label": "Star Library Entry",
  "panel": "",
  "params": "entry: id, favorite: bool → entry, kind, favorite, look? (an appearance's, as appearance.favorite gives it); only a usable entry is starred; any material's star can go, an appearance's while its entry can be read; at most 256 material stars and 256 Render library favorites; the app keeps them (a material's in library_favorites, an appearance's in render_library_favorites); no document change",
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
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
