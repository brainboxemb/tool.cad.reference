{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "plugin.tools",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/plugin.tools.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/plugin.tools.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/plugin.tools.json)

## Input JSON Schema

List the installed, enabled plugins' entries as tools for agents (\`plugin.tools\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string \| null ` | No | Only this tool (\`\<plugin\>.\<entry\>\`), with its \`approval\`. Without it every tool is listed, without approvals, and no component is read. | default: ` null ` |


### Exact Input JSON Schema

```json
{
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` tools ` | ` array ` of ([` PluginTool `](#output-json-schema-type-plugintool)) | Yes | One tool per entry of every installed, enabled plugin, sorted by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` tools `

- ` Array item ` — [` PluginTool `](#output-json-schema-type-plugintool)

### Referenced types

#### Output JSON Schema type Effect

` "read" ` \| ` "edit" ` \| ` "open" `



- ` oneOf 1 ` — ` "read" `: Reads the open design and changes nothing.
- ` oneOf 2 ` — ` "edit" `: Changes the open design.
- ` oneOf 3 ` — ` "open" `: Opens a file as a new design and leaves the open one as it is: every importer's effect.

#### Output JSON Schema type PluginTool

` object `

One installed plugin entry as a tool. Every text field except \`name\`, \`plugin\` and \`entry\` comes from the plugin's own manifest: plugin text, not SolidCraft's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` description ` | ` string ` | Yes |  |  |
| ` effect ` | [` Effect `](#output-json-schema-type-effect) | Yes |  |  |
| ` entry ` | ` string ` | Yes |  |  |
| ` input_schema ` | ` not specified ` | Yes | The tool's arguments: a command entry's declared inputs, strict (no undeclared field); a format entry's \`\{path, options\}\`, \`options\` its declared options. |  |
| ` kind ` | [` PluginToolKind `](#output-json-schema-type-plugintoolkind) | Yes |  |  |
| ` name ` | ` string ` | Yes | \`\<plugin\>.\<entry\>\`: the tool's name and, for a command entry, the command it runs. |  |
| ` plugin ` | ` string ` | Yes | The plugin's id. |  |
| ` plugin_name ` | ` string ` | Yes | The plugin's name, version and description, from its manifest. |  |
| ` plugin_version ` | ` string ` | Yes |  |  |
| ` approval ` | ` string \| null ` | No | A command entry's package hash, which its \`\<plugin\>.\<entry\>\` call passes as \`approval\`; given when the tool is asked for by \`name\`. |  |
| ` extensions ` | ` array ` of (` string `) | No | The extensions a format entry opens or writes, lowercase, without the dot; empty for a command. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PluginToolKind

` "command" ` \| ` "exporter" ` \| ` "importer" `

What a plugin tool does when it is called.

- ` oneOf 1 ` — ` "command" `: A command entry: called as the \`\<plugin\>.\<entry\>\` command with the entry's inputs, one undo step.
- ` oneOf 2 ` — ` "exporter" `: An exporter entry: writes the open design through \`file.export\`.
- ` oneOf 3 ` — ` "importer" `: An importer entry: opens a file it claims as a new design through \`file.import\`.

### Exact Output JSON Schema

```json
{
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
          "description": "The extensions a format entry opens or writes, lowercase, without the dot; empty for a command.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "input_schema": {
          "description": "The tool's arguments: a command entry's declared inputs, strict (no undeclared field); a\nformat entry's `{path, options}`, `options` its declared options."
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?: one tool, <plugin>.<entry>; every installed, enabled plugin's entries as tools for agents: name, kind (command, exporter or importer), the plugin's name, version and description, effect and strict input schema, and with name a command entry's approval hash; no plugin code runs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.tools",
  "label": "List Plugin Tools",
  "panel": "",
  "params": "name?: one tool, <plugin>.<entry>; every installed, enabled plugin's entries as tools for agents: name, kind (command, exporter or importer), the plugin's name, version and description, effect and strict input schema, and with name a command entry's approval hash; no plugin code runs",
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
| [0.61.0](../../0.61.0/commands/plugin.tools.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.tools.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plugin.tools.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.tools.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.tools.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/plugin.tools.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/plugin.tools.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.tools.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/plugin.tools.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
