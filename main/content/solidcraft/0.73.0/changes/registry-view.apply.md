{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.apply — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-view.apply.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.apply.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Views", "in_menu": false, "label": "Restore View", "tab": "View"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"view?: front|back|top|bottom|left|right|iso|home (frames the model) | a named view's name; or camera?: {target: [x,y,z], yaw, pitch, distance, fov?, roll?} (radians, mm, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis; yaw: heading of the line of sight, 0 along +Y (Front), π/2 along +X (Left), π (Back), −π/2 (Right); pitch: the eye's elevation, within ±π/2, π/2 = Top; roll defaults to 0, turns the picture clockwise, must be finite and is clamped to ±π; frame? is the design frame the angles are in (as ui.camera and the view commands give it; null or missing: the design's current frame); the View angles readout shows these in degrees; up is refused: the up axis comes from the design settings) → camera. The viewport (and the MCP screenshot) moves there. View state: not saved, not an undo step"
```

**0.73.0**

```json
"view?: front|back|top|bottom|left|right|iso|home (frames the model; these names come first, in any letter case, so a saved view of the same name is not reached) | a named view's name; or camera?: {target: [x,y,z], yaw, pitch, distance, fov?, roll?} (radians, mm, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis; yaw: heading of the line of sight, 0 along +Y (Front), π/2 along +X (Left), π (Back), −π/2 (Right); pitch: the eye's elevation, within ±π/2, π/2 = Top; roll defaults to 0, turns the picture clockwise, must be finite and is clamped to ±π; frame? is the design frame the angles are in, {front, top} or null for none (ui.camera and the view commands always give it, so a camera given back shows the view it was captured at; missing: the design's current frame; anything else is refused); the View angles readout shows these in degrees; up is refused here: the up axis comes from the design settings) | camera?: {eye: [x,y,z], target: [x,y,z], up?: [x,y,z], fov?, roll?} (world mm: looks from eye at target, the screen's up leaning to the world direction up, default +Z; not with yaw, pitch, distance or frame; the reply gives the angles) → camera. The viewport (and the MCP screenshot) moves there. View state: not saved, not an undo step"
```

Native metadata comparison only; runtime compatibility is not verified.
