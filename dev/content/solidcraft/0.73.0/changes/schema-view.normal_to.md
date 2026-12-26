{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.normal_to — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.normal_to.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.normal_to.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Camera/properties/frame/description ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/Camera/properties/frame/description `

**0.61.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none."
```

**0.73.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and `ui.camera` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none."
```

#### Value pair 2: ` /description `

**0.61.0**

```json
"Look straight at the first selected planar face or plane, centred on the point it was picked\nat (a plane: its origin); asked again while already facing it, look from the other side.\nKeeps the camera's distance, projection and up axis. Needs a planar face or plane in the\nselection. Display only: the design isn't changed and nothing is added to undo."
```

**0.73.0**

```json
"Look straight at the first selected planar face, plane or profile of a finished sketch, centred\non the point it was picked at (a plane: its origin; a profile: its centroid); asked again while\nalready facing it, look from the other side. Keeps the camera's distance, projection and up\naxis. Needs one of these in the selection. Display only: the design isn't changed and nothing\nis added to undo."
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
