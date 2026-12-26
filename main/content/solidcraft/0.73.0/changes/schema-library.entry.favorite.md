{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.favorite — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-library.entry.favorite.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.favorite.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Star a library entry, or take its star away. A material entry's star is kept in the user's\nlibrary favourites; an appearance entry's in the Render library's favourites, by its look, as\n`appearance.favorite` keeps one. The app keeps both; nothing in the design changes.",
    "properties": {
      "entry": {
        "description": "The entry's id, `<library id>/<entry id>`. Only an entry the session's libraries can use is\nstarred; any star can be taken away.",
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
  },
  "output": {
    "$defs": {
      "LookReply": {
        "description": "A look, as the appearance commands report it.",
        "properties": {
          "color": {
            "description": "`\"#rrggbb\"`.",
            "type": "string"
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
