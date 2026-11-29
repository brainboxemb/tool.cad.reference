{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plugin.tools — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plugin.tools.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/plugin.tools.md)

[Current command](../commands/plugin.tools.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/PluginTool/properties/extensions/description ` | ` "The extensions an importer opens, lowercase, without the dot; empty for a command." ` | ` "The extensions a format entry opens or writes, lowercase, without the dot; empty for a command." ` |
| ` /$defs/PluginTool/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PluginTool/properties/input_schema/description ` | `` "The tool's arguments: a command entry's declared inputs, strict (no undeclared field); an\nimporter's `{path, options}`, `options` its declared options." `` | `` "The tool's arguments: a command entry's declared inputs, strict (no undeclared field); a\nformat entry's `{path, options}`, `options` its declared options." `` |
| ` /$defs/PluginToolKind/oneOf ` | See value pair 4 | See value pair 4 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 4: ` /$defs/PluginToolKind/oneOf `

**0.45.0**

```json
[
  {
    "const": "command",
    "description": "A command entry: called as the `<plugin>.<entry>` command with the entry's inputs, one\nundo step.",
    "type": "string"
  },
  {
    "const": "importer",
    "description": "An importer entry: opens a file it claims as a new design through `file.import`.",
    "type": "string"
  }
]
```

**0.48.1**

```json
[
  {
    "const": "command",
    "description": "A command entry: called as the `<plugin>.<entry>` command with the entry's inputs, one\nundo step.",
    "type": "string"
  },
  {
    "const": "exporter",
    "description": "An exporter entry: writes the open design through `file.export`.",
    "type": "string"
  },
  {
    "const": "importer",
    "description": "An importer entry: opens a file it claims as a new design through `file.import`.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
