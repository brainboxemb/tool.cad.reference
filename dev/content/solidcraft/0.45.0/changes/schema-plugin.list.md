{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "plugin.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-plugin.list.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/plugin.list.md)

[Current command](../commands/plugin.list.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/Effect/enum ` | ` ["read", "edit"] ` | **Not present** |
| ` /$defs/Effect/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/Effect/type ` | ` "string" ` | **Not present** |
| ` /$defs/Entry/properties/extensions ` | **Not present** | ` {"description": "The file extensions an importer claims: lowercase, without the dot. Empty for a command.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/Entry/properties/kind ` | **Not present** | ` {"$ref": "#/$defs/EntryKind"} ` |
| ` /$defs/Entry/required ` | ` ["name", "effect", "input_schema", "slots"] ` | ` ["name", "kind", "extensions", "effect", "input_schema", "slots"] ` |
| ` /$defs/EntryKind ` | **Not present** | ` {"description": "What an entry is: a command the plugin runs on the open design, or an importer that turns a\nfile of a claimed extension into a new design.", "enum": ["command", "importer"], "type": "string"} ` |
| ` /$defs/ImporterInfo ` | See value pair 8 | See value pair 8 |
| ` /$defs/Limits/properties/stack_kib ` | **Not present** | ` {"description": "The guest stack in KiB, when the default is too small (a real decoder needed about 16 MiB).", "format": "uint32", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /$defs/Permissions/properties/input_folder ` | **Not present** | `` {"default": false, "description": "An importer may read the other files in the folder of the file it imports (an assembly's\nparts), through `source`. Nothing outside that folder, and only during that one import.", "type": "boolean"} `` |
| ` /$defs/Permissions/required ` | ` ["files", "clock", "command_groups", "net"] ` | ` ["files", "clock", "command_groups", "input_folder", "net"] ` |
| ` /$defs/RuntimeManifest/properties/data_format ` | See value pair 12 | See value pair 12 |
| ` /$defs/RuntimeManifest/properties/permissions/default/input_folder ` | **Not present** | ` false ` |
| ` /properties/importers ` | **Not present** | `` {"description": "The installed, enabled importers: the files `doc.open` and `file.import` open with them.", "items": {"$ref": "#/$defs/ImporterInfo"}, "type": "array"} `` |

#### Value pair 2: ` /$defs/Effect/oneOf `

**0.43.0**

Not present.

**0.45.0**

```json
[
  {
    "const": "read",
    "description": "Reads the open design and changes nothing.",
    "type": "string"
  },
  {
    "const": "edit",
    "description": "Changes the open design.",
    "type": "string"
  },
  {
    "const": "open",
    "description": "Opens a file as a new design and leaves the open one as it is: every importer's effect.",
    "type": "string"
  }
]
```

#### Value pair 8: ` /$defs/ImporterInfo `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "An installed importer entry.",
  "properties": {
    "extensions": {
      "description": "The file extensions it claims, lowercase, without the dot.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "id": {
      "description": "`plugin_id.entry`: what `format` names.",
      "type": "string"
    },
    "input_schema": {
      "description": "Its options, as a JSON schema."
    },
    "name": {
      "description": "The plugin's name.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "name",
    "extensions",
    "input_schema"
  ],
  "type": "object"
}
```

#### Value pair 12: ` /$defs/RuntimeManifest/properties/data_format `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The format number of the data the plugin keeps in a design (capability `storage@0.1`),\n1 or more. The app stamps it on what the plugin saves; data saved with a higher number\n(by a newer version of the plugin) is read-only to this version, and a lower one tells the\nplugin to migrate it.",
  "format": "uint32",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
