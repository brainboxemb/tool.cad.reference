{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "canvas.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-canvas.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/canvas.edit.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Images", "in_menu": false, "label": "Edit Canvas", "tab": "Insert"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"canvas: id or name; center?, width?, angle?: deg, opacity?, flip?, visible?, name?, locked? (a locked canvas refuses center, width, angle, flip, Calibrate and Delete); anchor?: {sketch: id, bottom_left, bottom_right: point ids, top_left?: point id} | null (the sketch points the image's corners follow; without top_left the height follows the image; an anchored canvas refuses center, width, angle, Calibrate and Straighten)"
```

**0.73.0**

```json
"canvas: id or name; center?, width?, height?: mm | null (null resets to the image's aspect), angle?: deg, opacity?, flip?, visible?, name?, locked? (a locked canvas refuses center, width, height, angle, flip, Calibrate and Delete); anchor?: {sketch: id, bottom_left, bottom_right: point ids, top_left?: point id} | null (the sketch points the image's corners follow; without top_left the height follows the image; an anchored canvas refuses center, width, height, angle, Calibrate and Straighten)"
```

Native metadata comparison only; runtime compatibility is not verified.
