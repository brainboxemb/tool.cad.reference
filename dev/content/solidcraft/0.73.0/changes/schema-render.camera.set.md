{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "render.camera.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-render.camera.set.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/render.camera.set.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RenderCamera/properties/frame/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/RenderCamera/properties/frame/description `

**0.61.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none."
```

**0.73.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). A render camera is kept as given, not turned into the design's frame, so omitted is null, as in render setups saved before frames. Every camera given back has it. A given camera with a bad `frame` is refused."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RenderCamera/properties/frame/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/RenderCamera/properties/frame/description `

**0.61.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none."
```

**0.73.0**

```json
"The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). A render camera is kept as given, not turned into the design's frame, so omitted is null, as in render setups saved before frames. Every camera given back has it. A given camera with a bad `frame` is refused."
```

Native metadata comparison only; runtime compatibility is not verified.
