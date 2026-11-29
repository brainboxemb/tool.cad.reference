{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "plugin.tools — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-plugin.tools.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.tools.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the installed, enabled plugins' entries as tools for agents (`plugin.tools`).",
    "properties": {
      "name": {
        "default": null,
        "description": "Only this tool (`<plugin>.<entry>`), with its `approval`. Without it every tool is\nlisted, without approvals, and no component is read.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "ToolsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Effect": {
        "oneOf": [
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
      },
      "PluginTool": {
        "description": "One installed plugin entry as a tool. Every text field except `name`, `plugin` and `entry`\ncomes from the plugin's own manifest: plugin text, not SolidCraft's.",
        "properties": {
          "approval": {
            "description": "A command entry's package hash, which its `<plugin>.<entry>` call passes as `approval`;\ngiven when the tool is asked for by `name`.",
            "type": [
              "string",
              "null"
            ]
          },
          "description": {
            "type": "string"
          },
          "effect": {
            "$ref": "#/$defs/Effect"
          },
          "entry": {
            "type": "string"
          },
          "extensions": {
            "description": "The extensions an importer opens, lowercase, without the dot; empty for a command.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "input_schema": {
            "description": "The tool's arguments: a command entry's declared inputs, strict (no undeclared field); an\nimporter's `{path, options}`, `options` its declared options."
          },
          "kind": {
            "$ref": "#/$defs/PluginToolKind"
          },
          "name": {
            "description": "`<plugin>.<entry>`: the tool's name and, for a command entry, the command it runs.",
            "type": "string"
          },
          "plugin": {
            "description": "The plugin's id.",
            "type": "string"
          },
          "plugin_name": {
            "description": "The plugin's name, version and description, from its manifest.",
            "type": "string"
          },
          "plugin_version": {
            "type": "string"
          }
        },
        "required": [
          "name",
          "kind",
          "plugin",
          "entry",
          "plugin_name",
          "plugin_version",
          "description",
          "effect",
          "input_schema"
        ],
        "type": "object"
      },
      "PluginToolKind": {
        "description": "What a plugin tool does when it is called.",
        "oneOf": [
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "tools": {
        "description": "One tool per entry of every installed, enabled plugin, sorted by name.",
        "items": {
          "$ref": "#/$defs/PluginTool"
        },
        "type": "array"
      }
    },
    "required": [
      "tools"
    ],
    "title": "ToolsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
