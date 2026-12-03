{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "plugin.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-plugin.inspect.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/plugin.inspect.md)

[Current command](../commands/plugin.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Manifest/properties/screen ` | See value pair 1 | See value pair 1 |
| ` /$defs/RuntimeManifest/properties/screen ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ScreenSpec"}, {"type": "null"}], "description": "A live screen (capability `screen@0.1`): the component is world `screen-plugin`, and the\nruntime declares no entries."} `` |
| ` /$defs/ScreenFile ` | See value pair 3 | See value pair 3 |
| ` /$defs/ScreenSpec ` | See value pair 4 | See value pair 4 |
| ` /$defs/ShaderKind/oneOf ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/Manifest/properties/screen `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ScreenSpec"
    },
    {
      "type": "null"
    }
  ],
  "description": "A live screen drawn by one of the plugin's shaders alone, no runtime (`screen@0.1` and\n`shaders@0.2`): `shader` names a `\"kind\": \"screen\"` shader, which draws its picture at\n`rate_hz`. A screen with frames is `runtime.screen` instead."
}
```

#### Value pair 3: ` /$defs/ScreenFile `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "additionalProperties": false,
  "description": "The file a screen may be given.",
  "properties": {
    "extensions": {
      "description": "Extensions the file picker offers, lowercase, without the dot: at most 8.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "label": {
      "description": "What the file is, in the plugin's words (e.g. \"Level file\").",
      "type": "string"
    }
  },
  "required": [
    "label",
    "extensions"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ScreenSpec `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "additionalProperties": false,
  "description": "`runtime.screen` in the manifest.",
  "properties": {
    "aspect": {
      "description": "The shape it is shown at, `[width, height]`, when its pixels are not square (a 320x200\npicture made for a 4:3 screen says `[4, 3]`). Default: the frame's own shape.",
      "items": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "file": {
      "anyOf": [
        {
          "$ref": "#/$defs/ScreenFile"
        },
        {
          "type": "null"
        }
      ],
      "description": "A file the user may pick for it; the plugin reads it with `source.read(\"\", ...)`."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "height": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "rate_hz": {
      "description": "Ticks a second while it is shown, 1..=60.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "scale": {
      "description": "The shader's picture is this many times the frame's size, 1..=8 and at most 1024 pixels a\nside, so an effect can be finer than the frame's pixels (a 320x200 game at 3: 960x600).\nDefault 1. Needs `shader`.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "shader": {
      "description": "One of the plugin's shaders, `\"kind\": \"screen\"` (`shaders@0.2`), that draws the picture\nshown: from each frame (its `sc_frame`), or alone for a screen declared without a runtime.",
      "type": [
        "string",
        "null"
      ]
    },
    "title": {
      "description": "What the app's menus call it, in the plugin's words (e.g. \"Play the game\").",
      "type": "string"
    },
    "width": {
      "description": "The frame size in pixels, 1..=1024 on a side.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "title",
    "width",
    "height",
    "rate_hz"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/ShaderKind/oneOf `

**0.53.0**

```json
[
  {
    "const": "background",
    "description": "Behind the model in the 3D view, over the theme's background.",
    "type": "string"
  },
  {
    "const": "tint",
    "description": "A colour for each ribbon icon, button block and panel the host asks about (`shaders@0.2`).",
    "type": "string"
  },
  {
    "const": "panel",
    "description": "Each see-through panel's background, from what is behind the panel (`shaders@0.2`).",
    "type": "string"
  }
]
```

**0.54.1**

```json
[
  {
    "const": "background",
    "description": "Behind the model in the 3D view, over the theme's background.",
    "type": "string"
  },
  {
    "const": "tint",
    "description": "A colour for each ribbon icon, button block and panel the host asks about (`shaders@0.2`).",
    "type": "string"
  },
  {
    "const": "panel",
    "description": "Each see-through panel's background, from what is behind the panel (`shaders@0.2`).",
    "type": "string"
  },
  {
    "const": "screen",
    "description": "The picture of a live screen (`screen@0.1` with `shaders@0.2`): drawn from the plugin's\nlatest frame (`sc_frame`), or alone for a screen without frames.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
