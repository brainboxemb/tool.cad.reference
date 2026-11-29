{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "plugin.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-plugin.inspect.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/plugin.inspect.md)

[Current command](../commands/plugin.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/Manifest/properties/shaders ` | **Not present** | `` {"description": "View backgrounds (`shaders@0.1`); a plugin may ship shaders and no runtime.", "items": {"$ref": "#/$defs/Shader"}, "type": "array"} `` |
| ` /$defs/Shader ` | See value pair 2 | See value pair 2 |
| ` /$defs/ShaderKind ` | **Not present** | ` {"description": "What a shader draws. Only view backgrounds in 0.1.", "oneOf": [{"const": "background", "description": "Behind the model in the 3D view, over the theme's background.", "type": "string"}]} ` |
| ` /$defs/ShaderTexture ` | See value pair 4 | See value pair 4 |

#### Value pair 2: ` /$defs/Shader `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "animated": {
      "default": false,
      "description": "Redrawn by itself, about 30 times a second, while it is shown. Off: drawn only when the\nview changes, and `sc.time` stays at 0.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "Unique within the plugin; the app names it `<plugin-id>/<id>`.",
      "type": "string"
    },
    "kind": {
      "$ref": "#/$defs/ShaderKind"
    },
    "name": {
      "type": "string"
    },
    "source": {
      "description": "A `.wgsl` file name in the plugin's folder.",
      "type": "string"
    },
    "textures": {
      "items": {
        "$ref": "#/$defs/ShaderTexture"
      },
      "type": "array"
    }
  },
  "required": [
    "id",
    "name",
    "kind",
    "source",
    "animated"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ShaderTexture `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "file": {
      "description": "A `.png` or `.jpg` file name in the plugin's folder.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The name the shader uses for it, a WGSL identifier (`sky`, `city_lights`).",
      "type": "string"
    }
  },
  "required": [
    "name",
    "file"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
