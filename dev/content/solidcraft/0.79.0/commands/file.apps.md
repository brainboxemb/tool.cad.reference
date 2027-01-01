{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.apps",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.apps.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.apps.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.apps.json)

## Input JSON Schema

\`file.apps\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`file.apps` takes no parameters.",
  "title": "AppsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.apps\` returns: the apps the user added, in the order they are listed (empty in the browser).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` apps ` | ` array ` of ([` AppInfo `](#output-json-schema-type-appinfo)) | Yes | The apps. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` apps `

- ` Array item ` — [` AppInfo `](#output-json-schema-type-appinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type AppInfo

` object `

One app the user added.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` args ` | ` array ` of (` string `) | Yes | The argument template: \`\{file\}\`, \`\{name\}\`, \`\{dir\}\` and \`\{format\}\` are replaced inside an argument. |  |
| ` default_format ` | ` string ` | Yes | The format sent when none is asked for. |  |
| ` formats ` | ` array ` of (` string `) | Yes | The formats it takes. |  |
| ` found ` | ` boolean ` | Yes | Whether the program was found on this computer and can be started. |  |
| ` id ` | ` string ` | Yes | What \`file.send\_to\_app\` takes as \`target\`. |  |
| ` kind ` | ` string ` | Yes | \`app\`: the kind of target (a slicer is listed by \`file.slicers\`). |  |
| ` name ` | ` string ` | Yes | The name shown to the user. |  |
| ` program ` | ` string ` | Yes | The program that is started, as the user chose it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AppInfo": {
      "description": "One app the user added.",
      "properties": {
        "args": {
          "description": "The argument template: `{file}`, `{name}`, `{dir}` and `{format}` are replaced inside an argument.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "default_format": {
          "description": "The format sent when none is asked for.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "formats": {
          "description": "The formats it takes.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "found": {
          "description": "Whether the program was found on this computer and can be started.",
          "type": "boolean"
        },
        "id": {
          "description": "What `file.send_to_app` takes as `target`.",
          "type": "string"
        },
        "kind": {
          "description": "`app`: the kind of target (a slicer is listed by `file.slicers`).",
          "type": "string"
        },
        "name": {
          "description": "The name shown to the user.",
          "type": "string"
        },
        "program": {
          "description": "The program that is started, as the user chose it.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "kind",
        "program",
        "args",
        "formats",
        "default_format",
        "found"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.apps` returns: the apps the user added, in the order they are listed (empty in the\nbrowser).",
  "properties": {
    "apps": {
      "description": "The apps.",
      "items": {
        "$ref": "#/$defs/AppInfo"
      },
      "type": "array"
    },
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
    }
  },
  "required": [
    "apps"
  ],
  "title": "AppsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ the apps the user added in Send to App: [{id, name, kind, program, args, formats, default_format, found}]; pass an id or a name as file.send_to_app's `target`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.apps",
  "label": "Send to App Targets",
  "panel": "",
  "params": "→ the apps the user added in Send to App: [{id, name, kind, program, args, formats, default_format, found}]; pass an id or a name as file.send_to_app's `target`",
  "ribbon": [],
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
