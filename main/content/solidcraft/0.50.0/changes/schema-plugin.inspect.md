{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "plugin.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-plugin.inspect.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/plugin.inspect.md)

[Current command](../commands/plugin.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/Entry/properties/file_first ` | **Not present** | ` {"description": "Importers only: File > Open, a drop and the importer's menu entry choose the file first and\nthen show the options, so they can match it. Absent or false shows the options first.", "type": "boolean"} ` |
| ` /$defs/Entry/properties/input_property_order ` | See value pair 2 | See value pair 2 |
| ` /$defs/Manifest/properties/extensions ` | **Not present** | ` {"additionalProperties": true, "description": "Inert metadata reserved for future optional fields. Unknown keys are deliberately accepted.", "type": "object"} ` |
| ` /$defs/Manifest/properties/min_host_version ` | **Not present** | `` {"description": "The oldest supported host version, as a complete semantic version (`1.2.3`).", "type": ["string", "null"]} `` |
| ` /$defs/Manifest/properties/optional_capabilities ` | **Not present** | ` {"description": "Capabilities the host grants when supported; the plugin must provide a fallback.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/Manifest/properties/shaders/description ` | `` "View backgrounds (`shaders@0.1`); a plugin may ship shaders and no runtime." `` | `` "View backgrounds and tints (`shaders@0.2`); a plugin may ship shaders and no runtime." `` |
| ` /$defs/Manifest/properties/themes ` | **Not present** | `` {"description": "Colour themes for the theme picker (`themes@0.1`); a plugin may ship themes and no runtime.", "items": {"$ref": "#/$defs/ThemeDecl"}, "type": "array"} `` |
| ` /$defs/Manifest/properties/updates ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Updates"}, {"type": "null"}], "description": "Where newer versions are published. SolidCraft before 0.49 refuses the field."} ` |
| ` /$defs/RibbonGroup/description ` | **Not present** | ` "A plugin's opt-in ribbon button and the entries its menu lists, in order." ` |
| ` /$defs/RibbonGroup/properties/icon ` | **Not present** | ` {"description": "A package-relative SVG path, checked and loaded by the host like an entry icon.", "type": ["string", "null"]} ` |
| ` /$defs/RibbonGroup/properties/label ` | **Not present** | ` {"type": "string"} ` |
| ` /$defs/RibbonGroup/properties/name ` | ` {"type": "string"} ` | **Not present** |
| ` /$defs/RibbonGroup/required ` | ` ["name", "entries"] ` | ` ["label", "entries"] ` |
| ` /$defs/RibbonGroup2 ` | See value pair 14 | See value pair 14 |
| ` /$defs/RibbonTab/properties/groups/items/$ref ` | ` "#/$defs/RibbonGroup" ` | ` "#/$defs/RibbonGroup2" ` |
| ` /$defs/RuntimeManifest/properties/ribbon_groups ` | **Not present** | ` {"description": "Explicit ribbon menus. Entries not named here keep their individual buttons.", "items": {"$ref": "#/$defs/RibbonGroup"}, "type": "array"} ` |
| ` /$defs/Shader/properties/blur ` | **Not present** | `` {"description": "A panel shader's blur radius in pixels (1 to 60), for `sc_blurred`; default 12.", "format": "float", "type": ["number", "null"]} `` |
| ` /$defs/Shader/properties/settings ` | **Not present** | `` {"description": "Sliders on the plugin's card, read as `sc.settings` in order (`shaders@0.2`).", "items": {"$ref": "#/$defs/ShaderSetting"}, "type": "array"} `` |
| ` /$defs/Shader/properties/state ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ShaderState"}, {"type": "null"}], "description": "A grid stepped by `fn state` every frame; needs `animated`."} `` |
| ` /$defs/ShaderKind/description ` | ` "What a shader draws. Only view backgrounds in 0.1." ` | ` "What a shader draws." ` |
| ` /$defs/ShaderKind/oneOf ` | See value pair 21 | See value pair 21 |
| ` /$defs/ShaderSetting ` | See value pair 22 | See value pair 22 |
| ` /$defs/ShaderState ` | See value pair 23 | See value pair 23 |
| ` /$defs/ShaderTexture/description ` | **Not present** | ` "A picture a shader samples: one shipped in the plugin's folder, one the person chooses, or\nboth (the shipped one until a person picks another)." ` |
| ` /$defs/ShaderTexture/properties/choose ` | **Not present** | `` {"description": "Makes the texture one the person chooses: the label shown beside it, 1..40 printable\ncharacters. Needs `shaders@0.2` and a background.", "type": ["string", "null"]} `` |
| ` /$defs/ShaderTexture/properties/file/description ` | `` "A `.png` or `.jpg` file name in the plugin's folder." `` | `` "A `.png` or `.jpg` file name in the plugin's folder. Needed unless `choose` is given." `` |
| ` /$defs/ShaderTexture/properties/file/type ` | ` "string" ` | ` ["string", "null"] ` |
| ` /$defs/ShaderTexture/required ` | ` ["name", "file"] ` | ` ["name"] ` |
| ` /$defs/ThemeDecl ` | See value pair 29 | See value pair 29 |
| ` /$defs/Updates ` | See value pair 30 | See value pair 30 |
| ` /properties/granted_capabilities ` | **Not present** | ` {"description": "Required capabilities and the optional capabilities this host supports; grants no permissions.", "items": {"type": "string"}, "type": "array"} ` |
| ` /required ` | ` ["manifest", "approval", "host_limits", "within_host_limits"] ` | ` ["manifest", "granted_capabilities", "approval", "host_limits", "within_host_limits"] ` |

#### Value pair 2: ` /$defs/Entry/properties/input_property_order `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "additionalProperties": {
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "description": "Property names in declaration order, keyed by the object schema's JSON Pointer (the\nempty string for the root). Host metadata keeps that order across entry round trips;\nordinary JSON maps remain sorted. Missing keys use the dialog's usual field order.",
  "type": "object"
}
```

#### Value pair 14: ` /$defs/RibbonGroup2 `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "entries": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    }
  },
  "required": [
    "name",
    "entries"
  ],
  "type": "object"
}
```

#### Value pair 21: ` /$defs/ShaderKind/oneOf `

**0.49.0**

```json
[
  {
    "const": "background",
    "description": "Behind the model in the 3D view, over the theme's background.",
    "type": "string"
  }
]
```

**0.50.0**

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

#### Value pair 22: ` /$defs/ShaderSetting `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "additionalProperties": false,
  "description": "A slider on the plugin's card; the shader reads its value as one component of `sc.settings`.",
  "properties": {
    "default": {
      "format": "float",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "type": "string"
    },
    "max": {
      "format": "float",
      "type": "number"
    },
    "min": {
      "format": "float",
      "type": "number"
    },
    "name": {
      "type": "string"
    }
  },
  "required": [
    "id",
    "name",
    "min",
    "max",
    "default"
  ],
  "type": "object"
}
```

#### Value pair 23: ` /$defs/ShaderState `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "additionalProperties": false,
  "description": "A grid kept between frames: `fn state` writes it from `sc_state_prev`, the background reads `sc_state`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "height": {
      "description": "Texels down, 1 to [`MAX_STATE_SIDE`].",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "width": {
      "description": "Texels across, 1 to [`MAX_STATE_SIDE`].",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "width",
    "height"
  ],
  "type": "object"
}
```

#### Value pair 29: ` /$defs/ThemeDecl `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "additionalProperties": false,
  "description": "One theme in a plugin's manifest (`\"themes\": [...]`).",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "Unique within the plugin; the app names it `plugin:<plugin-id>/<id>`.",
      "type": "string"
    },
    "source": {
      "description": "A `.json` file name in the plugin's folder.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "source"
  ],
  "type": "object"
}
```

#### Value pair 30: ` /$defs/Updates `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "additionalProperties": false,
  "description": "The plugin's GitHub repository, `owner/repo`: its latest release is the update.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "github": {
      "type": "string"
    }
  },
  "required": [
    "github"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
