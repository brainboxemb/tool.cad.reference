{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "view.navigate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-view.navigate.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/view.navigate.md)

[Current command](../commands/view.navigate.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/NavigateAction/oneOf ` | See value pair 1 | See value pair 1 |
| ` /properties/action/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/NavigateAction/oneOf `

**0.49.0**

```json
[
  {
    "enum": [
      "left",
      "right",
      "up",
      "down",
      "clockwise",
      "counterclockwise"
    ],
    "type": "string"
  },
  {
    "const": "home",
    "description": "The isometric view, framed on the whole model.",
    "type": "string"
  },
  {
    "const": "fit",
    "description": "Frame the whole model.",
    "type": "string"
  }
]
```

**0.50.0**

```json
[
  {
    "enum": [
      "left",
      "right",
      "up",
      "down",
      "clockwise",
      "counterclockwise"
    ],
    "type": "string"
  },
  {
    "const": "turn_around",
    "description": "Turn half a turn about the screen's vertical axis, retaining screen up.",
    "type": "string"
  },
  {
    "const": "home",
    "description": "The isometric view, framed on the whole model.",
    "type": "string"
  },
  {
    "const": "fit",
    "description": "Frame the whole model.",
    "type": "string"
  }
]
```

#### Value pair 2: ` /properties/action/description `

**0.49.0**

```json
"A turn without `direction`: left, right, up or down turn the view `degrees`, clockwise and\ncounterclockwise roll it a quarter turn, home shows the isometric view framed, fit frames\nthe model."
```

**0.50.0**

```json
"A turn without `direction`: left, right, up or down turn the view `degrees`, clockwise and\ncounterclockwise roll it a quarter turn, home shows the isometric view framed, fit frames\nthe model. Turn Around turns half a turn about screen up."
```

Native metadata comparison only; runtime compatibility is not verified.
