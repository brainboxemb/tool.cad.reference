{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "plugin.install — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-plugin.install.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/plugin.install.md)

[Current command](../commands/plugin.install.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/Entry/properties/file_first ` | **Not present** | ` {"description": "Importers only: File > Open, a drop and the importer's menu entry choose the file first and\nthen show the options, so they can match it. Absent or false shows the options first.", "type": "boolean"} ` |
| ` /$defs/Entry/properties/input_property_order ` | See value pair 2 | See value pair 2 |
| ` /$defs/ThemeDecl ` | See value pair 3 | See value pair 3 |
| ` /properties/extensions ` | **Not present** | ` {"additionalProperties": true, "description": "Optional metadata reserved for future hosts; never grants permissions.", "type": "object"} ` |
| ` /properties/granted_capabilities ` | **Not present** | ` {"description": "Required capabilities and the optional capabilities this host supports; grants no permissions.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/min_host_version ` | **Not present** | ` {"description": "Oldest SolidCraft version it supports, when declared.", "type": ["string", "null"]} ` |
| ` /properties/optional_capabilities ` | **Not present** | `` {"description": "Capabilities it uses when available, as `name@major.minor`.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/panel_shaders ` | **Not present** | `` {"description": "Its panel shaders (`shaders@0.2`), as `id/shader`, checked the same way.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/themes ` | **Not present** | `` {"description": "For a plugin with `themes@0.1`: the colour themes it adds to the theme picker.", "items": {"$ref": "#/$defs/ThemeDecl"}, "type": "array"} `` |
| ` /properties/tints ` | **Not present** | `` {"description": "Its tints for the ribbon and panels (`shaders@0.2`), as `id/shader`, checked the same way.", "items": {"type": "string"}, "type": "array"} `` |
| ` /required ` | ` ["approval", "archive", "id", "name", "version", "description", "capabilities", "permissions", "host_limits", "commands", "entries", "entry_points", "installed", "folder"] ` | ` ["approval", "archive", "id", "name", "version", "description", "capabilities", "granted_capabilities", "permissions", "host_limits", "commands", "entries", "entry_points", "installed", "folder"] ` |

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

#### Value pair 3: ` /$defs/ThemeDecl `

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

Native metadata comparison only; runtime compatibility is not verified.
