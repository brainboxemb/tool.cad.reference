{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.navigate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.navigate.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.navigate.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Camera/properties/frame/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/NavigateAction/oneOf ` | See value pair 2 | See value pair 2 |
| ` /properties/action/description ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/Camera/properties/frame/description `

**0.61.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none."
```

**0.73.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and `ui.camera` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none."
```

#### Value pair 2: ` /$defs/NavigateAction/oneOf `

**0.61.0**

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

**0.73.0**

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
    "const": "level",
    "description": "Roll back to zero, keeping where the camera looks.",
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

#### Value pair 3: ` /properties/action/description `

**0.61.0**

```json
"A turn without `direction`: left, right, up or down turn the view `degrees`, clockwise and\ncounterclockwise roll it a quarter turn, home shows the isometric view framed, fit frames\nthe model. Turn Around turns half a turn about screen up."
```

**0.73.0**

```json
"A turn without `direction`: left, right, up or down turn the view `degrees`, clockwise and\ncounterclockwise roll it a quarter turn, level rolls it back to zero, home shows the\nisometric view framed, fit frames the model. Turn Around turns half a turn about screen up."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Camera/properties/frame/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/Camera/properties/frame/description `

**0.61.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none."
```

**0.73.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and `ui.camera` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none."
```

Native metadata comparison only; runtime compatibility is not verified.
