{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "appearance.favorite — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-appearance.favorite.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/appearance.favorite.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/Emissive ` | See value pair 1 | See value pair 1 |
| ` /$defs/FavoriteLook/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/FavoriteLook/properties/emissive ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/Emissive"}, {"type": "null"}], "description": "The glow of a lit surface, such as an LED (needs `color` or `appearance`). Left out or\n`null`, the look has none."} `` |

#### Value pair 1: ` /$defs/Emissive `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "description": "The glow a surface gives off by itself: its colour, and its strength, where 0 is off and 1 gives off exactly that colour.",
  "properties": {
    "color": {
      "$ref": "#/$defs/Color"
    },
    "strength": {
      "maximum": 10000.0,
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "color",
    "strength"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/FavoriteLook/description `

**0.77.0**

```json
"The look `appearance.favorite` asks about: the same five keys `appearance.assign` and\n`appearance.paint` take, read by the same parser (`cmd::appearance_look`), so a call either\nnames a library appearance or a starter recipe, or describes a look by `color`."
```

**0.79.0**

```json
"The look `appearance.favorite` asks about: the same six keys `appearance.assign` and\n`appearance.paint` take, read by the same parser (`cmd::appearance_look`), so a call either\nnames a library appearance or a starter recipe, or describes a look by `color`."
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/EmissiveReply ` | See value pair 1 | See value pair 1 |
| ` /$defs/LookReply/properties/emissive ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/EmissiveReply"}, {"type": "null"}], "description": "Its glow, when it has one."} ` |

#### Value pair 1: ` /$defs/EmissiveReply `

**0.77.0**

Not present.

**0.79.0**

```json
{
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
