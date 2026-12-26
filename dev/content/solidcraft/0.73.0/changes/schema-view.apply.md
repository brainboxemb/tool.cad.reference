{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.apply.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.apply.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ApplyCamera/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/ApplyCamera/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/ApplyCamera/not ` | ` {"required": ["up"]} ` | **Not present** |
| ` /$defs/ApplyCamera/properties/distance/description ` | ` "From the target to the eye, in mm." ` | `` "From the target to the eye, in mm. Not with `eye`." `` |
| ` /$defs/ApplyCamera/properties/eye ` | **Not present** | `` {"description": "The point the camera looks from, in world mm: [x, y, z]. Give it with `target` when using the point form."} `` |
| ` /$defs/ApplyCamera/properties/fov/description ` | ` "Vertical field of view; 0 is orthographic. Default: 0." ` | ` "Vertical field of view in radians; 0 is orthographic. Default: 0." ` |
| ` /$defs/ApplyCamera/properties/frame/description ` | See value pair 7 | See value pair 7 |
| ` /$defs/ApplyCamera/properties/pitch/description ` | ` "Elevation of the eye above the ground plane, within ±π/2; π/2 is Top." ` | `` "Elevation of the eye above the ground plane, in radians within ±π/2 (not degrees); π/2 is Top. Not with `eye`." `` |
| ` /$defs/ApplyCamera/properties/roll/description ` | ` "Turn about the viewing direction, clockwise; a finite number, clamped to ±π. Default: 0." ` | ` "Turn about the viewing direction, clockwise, in radians; a finite number, clamped to ±π. Default: 0." ` |
| ` /$defs/ApplyCamera/properties/up ` | See value pair 10 | See value pair 10 |
| ` /$defs/ApplyCamera/properties/yaw/description ` | ` "Turn about the up axis; 0 looks along +Y (Front), π/2 along +X (Left), π (Back), -π/2 (Right)." ` | `` "Turn about the up axis, in radians; 0 looks along +Y (Front), π/2 along +X (Left), π (Back), -π/2 (Right). Not with `eye`." `` |
| ` /$defs/ApplyCamera/required ` | ` ["target", "yaw", "pitch", "distance"] ` | ` ["target"] ` |

#### Value pair 1: ` /$defs/ApplyCamera/anyOf `

**0.61.0**

Not present.

**0.73.0**

```json
[
  {
    "not": {
      "required": [
        "up"
      ]
    },
    "required": [
      "yaw",
      "pitch",
      "distance"
    ]
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "yaw"
          ]
        },
        {
          "required": [
            "pitch"
          ]
        },
        {
          "required": [
            "distance"
          ]
        },
        {
          "required": [
            "frame"
          ]
        },
        {
          "required": [
            "up",
            "roll"
          ]
        }
      ]
    },
    "properties": {
      "eye": {
        "description": "The point the camera looks from, in world mm: [x, y, z]. Give it with `target` when using the point form.",
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      }
    },
    "required": [
      "eye"
    ]
  }
]
```

#### Value pair 2: ` /$defs/ApplyCamera/description `

**0.61.0**

```json
"An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else the up axis from the design settings."
```

**0.73.0**

```json
"An orbit camera, in one of two forms. Angles: `target`, `yaw`, `pitch` and `distance`, in radians about the frame the camera is in (the design's own FRONT and TOP when it has them, else the up axis from the design settings). Or a point to look from: `eye` and `target` in world mm, with `up` or `roll`. Both take `fov`. Example: {\"eye\": [200, -200, 150], \"target\": [0, 0, 0], \"up\": [0, 0, 1]}; the same view as angles is {\"target\": [0, 0, 0], \"yaw\": -0.785, \"pitch\": 0.488, \"distance\": 320.2}."
```

#### Value pair 7: ` /$defs/ApplyCamera/properties/frame/description `

**0.61.0**

```json
"The design frame the angles are in, as `ui.camera` and the view commands give it: {front, top}, two world axes. Omitted or null: the design's current frame."
```

**0.73.0**

```json
"The design frame the angles are in, as `ui.camera` and the view commands always give it: {front, top}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused. Not with `eye`."
```

#### Value pair 10: ` /$defs/ApplyCamera/properties/up `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "With `eye` only: a world direction the screen's up leans to, [x, y, z] (default [0, 0, 1], the same as `roll` 0). Not along the line of sight, and not with `roll`.",
  "items": {
    "type": "number"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": "array"
}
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
