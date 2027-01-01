{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.send_to_app",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.send_to_app.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.send_to_app.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.send_to_app.json)

## Input JSON Schema

Send the open design, or some of its bodies, to an app the user added under Send to App.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` target ` | ` string ` | Yes | The app, by its id or name from \`file.apps\`. A program path is refused: only an app the user added can be started. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to send, by name (not read for \`sc\`, which sends the whole design). Default: the selected bodies. |  |
| ` copy_overwrite ` | ` boolean \| null ` | No | With \`copy\_to\`: true keeps one file named after the design and replaces it each time. Default: false. |  |
| ` copy_to ` | ` string \| null ` | No | A folder to keep the file in instead of this user's send folder (made if missing): the file is named after the design with the next free \`-v\<N\>\`, and is never replaced. The reply has \`version\` and \`copy\`. |  |
| ` format ` | ` string \| null ` | No | The format to send, in any case: \`3mf\`, \`3mf-tagged\`, \`step\`, \`stl\` or \`sc\` (the SolidCraft design file, the whole design as a copy, never the file you have open). It must be one the app takes. Default: the app's default format. |  |
| ` name ` | ` string \| null ` | No | File name without extension, validated as for \`file.send\_to\_slicer\`. Default: the design name and a distinguishing code. \`sc\` always adds a fresh \`-v\<N\>\`; ignored with \`copy\_to\`. |  |
| ` wait ` | ` integer \| null ` | No | Milliseconds to wait for the app to end, 0 to 10000. An app that ends within that time has its exit code in the reply, and a non-zero one in \`app\_error\`; one that is still running is left running. Default: 0 (do not wait). | minimum: ` 0 `; maximum: ` 10000 `; format: ` "uint32" ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Send the open design, or some of its bodies, to an app the user added under Send to App.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to send, by name (not read for `sc`, which sends the whole design). Default: the\nselected bodies."
    },
    "copy_overwrite": {
      "description": "With `copy_to`: true keeps one file named after the design and replaces it each time.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "copy_to": {
      "description": "A folder to keep the file in instead of this user's send folder (made if missing): the file\nis named after the design with the next free `-v<N>`, and is never replaced. The reply has\n`version` and `copy`.",
      "type": [
        "string",
        "null"
      ]
    },
    "format": {
      "description": "The format to send, in any case: `3mf`, `3mf-tagged`, `step`, `stl` or `sc` (the SolidCraft\ndesign file, the whole design as a copy, never the file you have open). It must be one the\napp takes. Default: the app's default format.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "description": "File name without extension, validated as for `file.send_to_slicer`. Default: the design\nname and a distinguishing code. `sc` always adds a fresh `-v<N>`; ignored with `copy_to`.",
      "type": [
        "string",
        "null"
      ]
    },
    "target": {
      "description": "The app, by its id or name from `file.apps`. A program path is refused: only an app the\nuser added can be started.",
      "type": "string"
    },
    "wait": {
      "description": "Milliseconds to wait for the app to end, 0 to 10000. An app that ends within that time has\nits exit code in the reply, and a non-zero one in `app_error`; one that is still running is\nleft running. Default: 0 (do not wait).",
      "format": "uint32",
      "maximum": 10000,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "target"
  ],
  "title": "SendToAppParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.send\_to\_app\` returns: the file that was written, and what happened when the app was started with it. The file is saved whether or not the app started.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | Its size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The format written: \`3mf\`, \`stl\`, \`step\` or \`sc\`. |  |
| ` path ` | ` string ` | Yes | The file written. |  |
| ` app ` | ` string \| null ` | No | The app's name: it was started with the file. |  |
| ` app_error ` | ` string \| null ` | No | Why the app did not take the file: it would not start, or it ended with a non-zero code. |  |
| ` command ` | ` array ` of (` string `) | No | The command that was started (or would have been, when it did not start), with its real values: the program, then each argument as it was handed over. No shell reads it. |  |
| ` copy ` | ` boolean \| null ` | No | With \`copy\_to\`: the file is the user's kept copy. |  |
| ` exit_code ` | ` integer \| null ` | No | With \`wait\`: the app's exit code, when it ended with one. | format: ` "int32" ` |
| ` exited ` | ` boolean \| null ` | No | With \`wait\`: true when the app ended within the wait. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` numbered ` | ` boolean \| null ` | No | The file name had to be numbered because the name was in use. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pid ` | ` integer \| null ` | No | The process id of the app as started. | minimum: ` 0 `; format: ` "uint32" ` |
| ` print_faces ` | ` array ` of (` string `) | No | The bodies written laid on their print face. |  |
| ` stl_fallback ` | ` boolean \| null ` | No | A 3MF was asked for and could not be written, so the file is an STL. |  |
| ` version ` | ` integer \| null ` | No | With \`copy\_to\` (without \`copy\_overwrite\`), and for \`sc\`: the \`-v\<N\>\` of the file. | minimum: ` 0 `; format: ` "uint32" ` |
| ` warnings ` | ` array ` of (` string `) | No | Warnings of the export. |  |


### Structure: ` command `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` print_faces `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.send_to_app` returns: the file that was written, and what happened when the app was\nstarted with it. The file is saved whether or not the app started.",
  "properties": {
    "app": {
      "description": "The app's name: it was started with the file.",
      "type": [
        "string",
        "null"
      ]
    },
    "app_error": {
      "description": "Why the app did not take the file: it would not start, or it ended with a non-zero code.",
      "type": [
        "string",
        "null"
      ]
    },
    "bytes": {
      "description": "Its size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "command": {
      "description": "The command that was started (or would have been, when it did not start), with its real\nvalues: the program, then each argument as it was handed over. No shell reads it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "copy": {
      "description": "With `copy_to`: the file is the user's kept copy.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "exit_code": {
      "description": "With `wait`: the app's exit code, when it ended with one.",
      "format": "int32",
      "type": [
        "integer",
        "null"
      ]
    },
    "exited": {
      "description": "With `wait`: true when the app ended within the wait.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The format written: `3mf`, `stl`, `step` or `sc`.",
      "type": "string"
    },
    "numbered": {
      "description": "The file name had to be numbered because the name was in use.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written.",
      "type": "string"
    },
    "pid": {
      "description": "The process id of the app as started.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "print_faces": {
      "description": "The bodies written laid on their print face.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "stl_fallback": {
      "description": "A 3MF was asked for and could not be written, so the file is an STL.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "version": {
      "description": "With `copy_to` (without `copy_overwrite`), and for `sc`: the `-v<N>` of the file.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "warnings": {
      "description": "Warnings of the export.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "bytes",
    "format"
  ],
  "title": "SendToAppResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
target: id or name from file.apps (only an app the user added in Send to App can be started; no command adds one); format?: 3mf|3mf-tagged|step|stl|sc (default: the app's own default; it must take it; sc: a copy of the whole design file, never the file you have open); bodies?: [names] (default: the selected bodies; not read for sc); name?: file name without extension, validated as for file.send_to_slicer (default: the design name and a distinguishing code; sc always adds a fresh -v<N>; not used with copy_to); copy_to?: a folder to keep the file in instead (made if missing): it is named after the design with the next free -v<N> and is never replaced, and the reply has `version` and `copy`; copy_overwrite?: bool (default false; with copy_to: one file named after the design, replaced each time); wait?: milliseconds to wait for the app to end, 0 to 10000 (default 0) → saves the file in this user's send folder, starts the app with its argument template ({file}, {name}, {dir}, {format}; no shell) and answers {path, bytes, format, app, pid}; with wait, an app that ended has exited, exit_code and, when it did not end with 0, app_error
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mesh_export",
  "id": "file.send_to_app",
  "label": "Send to App",
  "panel": "FILES",
  "params": "target: id or name from file.apps (only an app the user added in Send to App can be started; no command adds one); format?: 3mf|3mf-tagged|step|stl|sc (default: the app's own default; it must take it; sc: a copy of the whole design file, never the file you have open); bodies?: [names] (default: the selected bodies; not read for sc); name?: file name without extension, validated as for file.send_to_slicer (default: the design name and a distinguishing code; sc always adds a fresh -v<N>; not used with copy_to); copy_to?: a folder to keep the file in instead (made if missing): it is named after the design with the next free -v<N> and is never replaced, and the reply has `version` and `copy`; copy_overwrite?: bool (default false; with copy_to: one file named after the design, replaced each time); wait?: milliseconds to wait for the app to end, 0 to 10000 (default 0) → saves the file in this user's send folder, starts the app with its argument template ({file}, {name}, {dir}, {format}; no shell) and answers {path, bytes, format, app, pid}; with wait, an app that ended has exited, exit_code and, when it did not end with 0, app_error",
  "ribbon": [
    {
      "group": "Files",
      "in_menu": true,
      "label": "Send to App",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "INSERT"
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
