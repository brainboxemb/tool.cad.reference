{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "motion.export_animation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-motion.export_animation.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/motion.export_animation.md)

[Current command](../commands/motion.export_animation.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /oneOf ` | ` [{"required": ["view"]}, {"required": ["study"]}, {"required": ["joint"]}] ` | ` [{"required": ["view"]}, {"required": ["study"]}, {"required": ["joint"]}, {"allOf": [{"required": ["camera_keys"]}, {"not": {"required": ["view"]}}, {"not": {"required": ["study"]}}, {"not": {"required": ["joint"]}}]}] ` |
| ` /properties/background ` | See value pair 3 | See value pair 3 |
| ` /properties/camera/description ` | ` "The camera the frames are drawn from: fields of ui.camera's reply. Fields left out keep the default view: view.apply's camera, or the home view framing the model (for an exploded view, both assembled and exploded). Angles in radians." ` | ` "The base camera the frames are drawn from: fields of ui.camera's reply. Fields left out keep the default view: view.apply's camera, or the home view framing the model (for an exploded view, both assembled and exploded). Angles in radians." ` |
| ` /properties/camera_keys ` | See value pair 5 | See value pair 5 |
| ` /properties/fps/description ` | `` "A GIF's frames per second, 1…50. A GIF counts in hundredths of a second, so the reply's `fps` is the rate it plays at. Default: 20." `` | `` "A GIF or APNG's frames per second, 1…50. Both count in hundredths of a second, so the reply's `fps` is the rate it plays at. Default: 20." `` |
| ` /properties/path/description ` | See value pair 7 | See value pair 7 |
| ` /properties/samples/description ` | See value pair 8 | See value pair 8 |

#### Value pair 1: ` /description `

**0.53.0**

```json
"Draw a motion as an animation, frame by frame with the headless renderer: a motion study played (`study`), one joint driven from `from` to `to` (`joint`), or an exploded view coming apart (`view`, and back together with `back`). Written as an animated GIF, or as a folder of PNG frames. The design is not changed, nor its placements."
```

**0.54.1**

```json
"Draw a motion as an animation, frame by frame with the headless renderer: a motion study played (`study`), one joint driven from `from` to `to` (`joint`), an exploded view coming apart (`view`, and back together with `back`), or a camera path (`camera_keys`). Written as an animated GIF, an APNG, or a folder of PNG frames. The design is not changed, nor its placements."
```

#### Value pair 3: ` /properties/background `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "enum": [
        "light",
        "dark",
        "transparent"
      ]
    },
    {
      "items": {
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "additionalProperties": false,
      "properties": {
        "bottom": {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "middle": {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "top": {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "top",
        "bottom"
      ],
      "type": "object"
    }
  ],
  "description": "Frame backdrop: `\"light\"` (default), `\"dark\"`, `\"transparent\"` (PNG folder or `.apng` only), `[r, g, b]` solid colour (0…255), or `{top, bottom, middle?}` gradient."
}
```

#### Value pair 5: ` /properties/camera_keys `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "Keyframed camera track across the clip (2…1000 keyframes with strictly increasing `at` in 0…1). Can animate alone or alongside `study`, `joint`, or `view`. `yaw` is interpolated without wrapping mod 2π so full turntable orbits work cleanly. Omitted camera fields fall back to the resolved base camera.",
  "items": {
    "additionalProperties": false,
    "properties": {
      "at": {
        "description": "Normalized position in the clip, 0…1, strictly increasing across keyframes.",
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "distance": {
        "description": "From the target to the eye, in mm.",
        "exclusiveMinimum": 0,
        "maximum": 1000000000000000.0,
        "type": "number"
      },
      "easing": {
        "default": "linear",
        "description": "Easing curve across the segment starting at this keyframe. Default: `linear`.",
        "enum": [
          "linear",
          "ease_in",
          "ease_out",
          "ease_in_out",
          "step"
        ]
      },
      "fov": {
        "description": "Vertical field of view; 0 is orthographic.",
        "exclusiveMaximum": 3,
        "minimum": 0,
        "type": "number"
      },
      "pitch": {
        "description": "Elevation of the eye above the ground plane.",
        "maximum": 1.5707963267948966,
        "minimum": -1.5707963267948966,
        "type": "number"
      },
      "roll": {
        "description": "Turn about the viewing direction.",
        "type": "number"
      },
      "target": {
        "description": "The point looked at, [x, y, z] in mm.",
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "up": {
        "description": "The world's up axis.",
        "enum": [
          "z",
          "y"
        ]
      },
      "yaw": {
        "description": "Turn about the up axis; 0 looks along +Y, from the front.",
        "type": "number"
      }
    },
    "required": [
      "at"
    ],
    "type": "object"
  },
  "maxItems": 1000,
  "minItems": 2,
  "type": "array"
}
```

#### Value pair 7: ` /properties/path/description `

**0.53.0**

```json
"A .gif file, or a folder for the PNG frames (frame-0001.png, frame-0002.png, …), made where missing; frames of an earlier export there are removed first. Not one .png file. At most 4096 bytes (the schema counts characters), with no control characters."
```

**0.54.1**

```json
"A .gif or .apng file, or a folder for the PNG frames (frame-0001.png, frame-0002.png, …), made where missing; frames of an earlier export there are removed first. Not one .png file. At most 4096 bytes (the schema counts characters), with no control characters."
```

#### Value pair 8: ` /properties/samples/description `

**0.53.0**

```json
"How many frames, 2…1000, with at most 2^26 pixels in all for a GIF and 2^30 for PNG frames, so fewer for big frames (4 at 4096 × 4096 for a GIF). Default: the study's steps + 1, 100 for a joint, 41 for an exploded view (81 with `back`)."
```

**0.54.1**

```json
"How many frames, 2…1000, with at most 2^30 pixels in all for explicit GIF `samples` and PNG frames (omitted `samples` on a GIF keeps the 2^26-pixel default cap: 4 at 4096 × 4096). Default: the study's steps + 1, 100 for a joint, 41 for an exploded view (81 with `back`), or 61 for camera-only."
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/bytes/description ` | ` "The bytes written: the GIF's, or all the PNG frames'." ` | ` "The bytes written: the GIF or APNG's, or all the PNG frames'." ` |
| ` /properties/format/description ` | `` "`gif` for an animated GIF, `png` for a folder of PNG frames." `` | `` "`gif` for an animated GIF, `apng` for an animated PNG, `png` for a folder of PNG frames." `` |
| ` /properties/fps/description ` | ` "A GIF's frames per second: the rate it plays at, which a GIF counts in hundredths of a\nsecond. Absent for PNG frames." ` | ` "A GIF or APNG's frames per second: the rate it plays at, in hundredths of a second. Absent\nfor a folder of PNG frames." ` |

Native metadata comparison only; runtime compatibility is not verified.
