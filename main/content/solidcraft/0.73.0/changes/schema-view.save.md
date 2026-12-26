{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.save — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.save.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.save.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ViewCamera/properties/frame/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ViewCamera/properties/frame/description `

**0.61.0**

```json
"The design frame the angles are in, as `ui.camera` and the view commands give it: {front, top}, two world axes. Omitted or null: the design's current frame."
```

**0.73.0**

```json
"The design frame the angles are in, as `ui.camera` and the view commands always give it: {front, top}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warning ` | **Not present** | `` {"description": "A warning when `view.apply` turns to a standard view or the Home view first for the name,\nso this saved view cannot be restored by its name (#30302); left out when the name is the\nview's own.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
