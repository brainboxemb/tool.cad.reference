{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.export_script",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.export_script.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.export_script.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.export_script.json)

## Input JSON Schema

Write the design's history as a command script that rebuilds it (\`solidcraft-cli eval\` and \`run\` replay it): one step per setting and feature, and a list of what the script leaves out. Components, their placements and joints are exported. A design the script cannot rebuild is refused with a "not supported yet" error that names the case: nested components or a nested occurrence path, bodies moved between components, a model parameter outside a sketch dimension, a timeline reordered relative to creation order in a design with components or placements, an occurrence the replay would name differently, a component whose first placement is missing or another's, a joint made as an assembly constraint, a joint whose snap the export cannot express, a motion link on a joint the design does not keep, a gear, rack-and-pinion, screw or cam coupling, a standard part whose builder output was changed or cannot be rebuilt from its library entry, or whose rebuilt features would not keep their ids, a linked design whose import feature is suppressed, missing or changed or would not keep its id, or a reference to an item the design does not have. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | No | A file to write the script to, as JSON. Default: none, the script is only returned. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Write the design's history as a command script that rebuilds it (`solidcraft-cli eval` and\n`run` replay it): one step per setting and feature, and a list of what the script leaves out.\nComponents, their placements and joints are exported. A design the script cannot rebuild is\nrefused with a \"not supported yet\" error that names the case: nested components or a nested\noccurrence path, bodies moved between components, a model parameter outside a sketch\ndimension, a timeline reordered relative to creation order in a design with components or\nplacements, an occurrence the replay would name differently, a component whose first\nplacement is missing or another's, a joint made as an assembly constraint, a joint whose snap\nthe export cannot express, a motion link on a joint the design does not keep, a gear,\nrack-and-pinion, screw or cam coupling, a standard part whose builder output was changed or\ncannot be rebuilt from its library entry, or whose rebuilt features would not keep their ids,\na linked design whose import feature is suppressed, missing or changed or would not keep its\nid, or a reference to an item the design does not have. The design is not changed.",
  "properties": {
    "path": {
      "description": "A file to write the script to, as JSON. Default: none, the script is only returned.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ExportScriptParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.export\_script\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` omitted ` | ` array ` of (` string `) | Yes | What the script leaves out (appearances, folders, views, configurations a replay cannot rebuild, print-face assignments…). |  |
| ` path ` | ` string \| null ` | Yes | The file written, as the call's \`path\` gave it, or null. |  |
| ` script ` | [` Script `](#output-json-schema-type-script) | Yes | The script. |  |
| ` steps ` | ` integer ` | Yes | How many steps it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` absolute_path ` | ` string \| null ` | No | With \`path\`: the file written as an absolute path (a relative \`path\` resolved against the folder SolidCraft runs in; on Linux and macOS a \`..\` is kept, as a symbolic link before it would make removing it name another file). Left out when it can't be worked out: in browser storage, or when that folder's name isn't valid UTF-8. |  |
| ` bytes ` | ` integer \| null ` | No | With \`path\`: the size of the file written, in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` omitted `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Script

` object `

A command script. Fields stay in alphabetical order (see \[\`ScriptAbout\`\]).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` about ` | [` ScriptAbout `](#output-json-schema-type-scriptabout) | Yes |  |  |
| ` commands ` | ` array ` of ([` ScriptStep `](#output-json-schema-type-scriptstep)) | Yes | The steps that rebuild the design on an empty one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ScriptAbout

` object `

Where a script came from and how to replay it. Fields stay in alphabetical order: a script file is written from this type, and its keys have always been sorted.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design's name. |  |
| ` format ` | ` string ` | Yes | The design file format the \`timeline.add\` steps hold features in. Replaying the script runs the format steps from it to the replaying build's on each of them (#34235). |  |
| ` replay ` | ` string ` | Yes | How to replay the script. |  |
| ` version ` | ` string ` | Yes | The version of SolidCraft that wrote it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` format_pending ` | ` array ` of (` string `) | No | The pending format changes that format has, as a design file's \`format\_pending\` lists them; left out when there are none. |  |


#### Output JSON Schema type ScriptStep

` object `

One step of a command script.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command the step runs. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Script": {
      "description": "A command script. Fields stay in alphabetical order (see [`ScriptAbout`]).",
      "properties": {
        "about": {
          "$ref": "#/$defs/ScriptAbout"
        },
        "commands": {
          "description": "The steps that rebuild the design on an empty one.",
          "items": {
            "$ref": "#/$defs/ScriptStep"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "about",
        "commands"
      ],
      "type": "object"
    },
    "ScriptAbout": {
      "description": "Where a script came from and how to replay it. Fields stay in alphabetical order: a script file\nis written from this type, and its keys have always been sorted.",
      "properties": {
        "design": {
          "description": "The design's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The design file format the `timeline.add` steps hold features in. Replaying the script runs\nthe format steps from it to the replaying build's on each of them (#34235).",
          "type": "string"
        },
        "format_pending": {
          "description": "The pending format changes that format has, as a design file's `format_pending` lists them;\nleft out when there are none.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "replay": {
          "description": "How to replay the script.",
          "type": "string"
        },
        "version": {
          "description": "The version of SolidCraft that wrote it.",
          "type": "string"
        }
      },
      "required": [
        "design",
        "format",
        "replay",
        "version"
      ],
      "type": "object"
    },
    "ScriptStep": {
      "description": "One step of a command script.",
      "properties": {
        "command": {
          "description": "The command the step runs.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "command",
        "params"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.export_script` returns.",
  "properties": {
    "absolute_path": {
      "description": "With `path`: the file written as an absolute path (a relative `path` resolved against the\nfolder SolidCraft runs in; on Linux and macOS a `..` is kept, as a symbolic link before\nit would make removing it name another file). Left out when it can't be worked out: in browser storage,\nor when that folder's name isn't valid UTF-8.",
      "type": [
        "string",
        "null"
      ]
    },
    "bytes": {
      "description": "With `path`: the size of the file written, in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "omitted": {
      "description": "What the script leaves out (appearances, folders, views, configurations a replay cannot rebuild, print-face\nassignments…).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written, as the call's `path` gave it, or null.",
      "type": [
        "string",
        "null"
      ]
    },
    "script": {
      "$ref": "#/$defs/Script",
      "description": "The script."
    },
    "steps": {
      "description": "How many steps it has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "omitted",
    "path",
    "script",
    "steps"
  ],
  "title": "ExportScriptResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path?: write the script to this file → script: {commands: [...]} that rebuilds the design (solidcraft-cli eval/run), steps, path (as given), absolute_path (with path: the file written as an absolute path, left out when it can't be worked out), bytes (with path: the size of the file written), omitted: what the script leaves out (appearances, folders, views, configurations a replay cannot rebuild, print-face assignments, cable routes). Components, their placements and joints are exported. Refused as not supported yet: nested components or a nested occurrence path; bodies moved between components; a Cable body; a model parameter outside a sketch dimension; a timeline reordered relative to creation order in a design with components or placements; an occurrence the replay would name differently; a component whose first placement is missing or another's; a joint made as an assembly constraint; a joint whose snap the export cannot express; a motion link on a joint the design does not keep; a gear, rack-and-pinion, screw or cam coupling; a standard part whose builder output was changed or cannot be rebuilt from its library entry, or whose rebuilt features would not keep their ids; a linked design whose import feature is suppressed, missing or changed, or would not keep its id; a reference to an item the design does not have. Also listed in omitted, having no step: identification colours, drawings, notes, design notes, model annotations, welds, weld standard and symbol appearance, bodies excluded from mass, masses given to bodies, component mass overrides, joint dynamics, BOM types of placed parts, saved BOM item numbers, intended contacts, links from mirrored parts to their sources, named selections, spur gear settings, collision shapes, material contact properties, body visual styles, edge display of bodies, construction plane sizes, the design's Front and Top, plugin data, render settings, bend notes, plugin screens, the materials imported files gave their bodies
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "timeline.export_script",
  "label": "Export Command Script",
  "panel": "",
  "params": "path?: write the script to this file → script: {commands: [...]} that rebuilds the design (solidcraft-cli eval/run), steps, path (as given), absolute_path (with path: the file written as an absolute path, left out when it can't be worked out), bytes (with path: the size of the file written), omitted: what the script leaves out (appearances, folders, views, configurations a replay cannot rebuild, print-face assignments, cable routes). Components, their placements and joints are exported. Refused as not supported yet: nested components or a nested occurrence path; bodies moved between components; a Cable body; a model parameter outside a sketch dimension; a timeline reordered relative to creation order in a design with components or placements; an occurrence the replay would name differently; a component whose first placement is missing or another's; a joint made as an assembly constraint; a joint whose snap the export cannot express; a motion link on a joint the design does not keep; a gear, rack-and-pinion, screw or cam coupling; a standard part whose builder output was changed or cannot be rebuilt from its library entry, or whose rebuilt features would not keep their ids; a linked design whose import feature is suppressed, missing or changed, or would not keep its id; a reference to an item the design does not have. Also listed in omitted, having no step: identification colours, drawings, notes, design notes, model annotations, welds, weld standard and symbol appearance, bodies excluded from mass, masses given to bodies, component mass overrides, joint dynamics, BOM types of placed parts, saved BOM item numbers, intended contacts, links from mirrored parts to their sources, named selections, spur gear settings, collision shapes, material contact properties, body visual styles, edge display of bodies, construction plane sizes, the design's Front and Top, plugin data, render settings, bend notes, plugin screens, the materials imported files gave their bodies",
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
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | unchanged |
| 0.74.0 | metadata changed | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
