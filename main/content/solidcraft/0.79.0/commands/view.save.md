{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.save",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.save.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.save.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.save.json)

## Input JSON Schema

Keep the camera as a named view of the design. One undo step. A view of the same name is replaced.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` ViewCamera `](#input-json-schema-type-viewcamera) | Yes | The camera to keep: \`\{target: \[x, y, z\], yaw, pitch, distance, fov?, roll?, up?\}\`, finite, with a distance above 0. Up is "z" or "y". |  |
| ` name ` | [` SavedViewName `](#input-json-schema-type-savedviewname) \| ` null ` | No | The view's name, at most 128 characters once surrounding spaces are cut. Default: "Named View" and the first number no view's name has. A value that is not text is reported, though the handler would read it as left out. |  |


### Structure: ` name `

- ` anyOf 1 ` — [` SavedViewName `](#input-json-schema-type-savedviewname)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SavedViewName

` string `

A name of at most 128 characters once surrounding spaces are cut.


#### Input JSON Schema type ViewCamera

` object `

An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | exclusiveMinimum: ` 0 ` |
| ` pitch ` | ` number ` | Yes | Elevation of the eye above the ground plane. |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. |  |
| ` fov ` | ` number ` | No | Vertical field of view; 0 is orthographic. Default: 0. | default: ` 0.0 ` |
| ` frame ` | ` object \| null ` | No | The design frame the angles are in, as \`ui.camera\` and the view commands always give it: \{front, top\}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused. |  |
| ` roll ` | ` number ` | No | Rotation about the view direction, in radians. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` string ` | No | The world axis pointing up. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "SavedViewName": {
      "description": "A name of at most 128 characters once surrounding spaces are cut.",
      "type": "string"
    },
    "ViewCamera": {
      "description": "An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view; 0 is orthographic. Default: 0.",
          "type": "number"
        },
        "frame": {
          "description": "The design frame the angles are in, as `ui.camera` and the view commands always give it: {front, top}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation of the eye above the ground plane.",
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Rotation about the view direction, in radians. Default: 0.",
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm: [x, y, z].",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "default": "z",
          "description": "The world axis pointing up. Default: z.",
          "enum": [
            "z",
            "y"
          ],
          "type": "string"
        },
        "yaw": {
          "description": "Turn about the up axis; 0 looks along +Y, from the front.",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keep the camera as a named view of the design. One undo step. A view of the same name is\nreplaced.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/ViewCamera",
      "description": "The camera to keep: `{target: [x, y, z], yaw, pitch, distance, fov?, roll?, up?}`,\nfinite, with a distance above 0. Up is \"z\" or \"y\"."
    },
    "name": {
      "anyOf": [
        {
          "$ref": "#/$defs/SavedViewName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The view's name, at most 128 characters once surrounding spaces are cut. Default: \"Named View\"\nand the first number no view's name has. A value that is not text is reported, though the\nhandler would read it as left out."
    }
  },
  "required": [
    "camera"
  ],
  "title": "ViewSaveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.save\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | ` string ` | Yes | The name the view was kept under. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | A warning when \`view.apply\` turns to a standard view or the Home view first for the name, so this saved view cannot be restored by its name (#30302); left out when the name is the view's own. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.save` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "view": {
      "description": "The name the view was kept under.",
      "type": "string"
    },
    "warning": {
      "description": "A warning when `view.apply` turns to a standard view or the Home view first for the name,\nso this saved view cannot be restored by its name (#30302); left out when the name is the\nview's own.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "view"
  ],
  "title": "ViewSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; camera: {target: [x,y,z], yaw, pitch, distance, fov?, roll?, up?: z|y} (replaces a view of the same name). A name view.apply reads as a standard view (front, back, top, bottom, left, right, iso, home or isometric, in any letter case) is warned about: the standard view comes first, so give the saved view a name of its own
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.save",
  "label": "New Named View",
  "panel": "",
  "params": "name?; camera: {target: [x,y,z], yaw, pitch, distance, fov?, roll?, up?: z|y} (replaces a view of the same name). A name view.apply reads as a standard view (front, back, top, bottom, left, right, iso, home or isometric, in any letter case) is warned about: the standard view comes first, so give the saved view a name of its own",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": false,
      "label": "Save View",
      "tab": "View"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
