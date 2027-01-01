{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.expand_all",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.expand_all.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.expand_all.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.expand_all.json)

## Input JSON Schema

Open every row of the Browser below a row (\`browser.expand\_all\`), open only the visible branches while closing hidden and non-visibility rows (\`browser.expand\_visible\`), or close them, the row itself staying open (\`browser.collapse\_all\`). Display only: not saved with the design and not an undo step. Give \`path\` or \`component\`, not both; and \`folder\` or \`group\`, not both.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` FoldComponent `](#input-json-schema-type-foldcomponent) | No | A component's own folders; 0 is the whole tree. |  |
| ` folder ` | [` FoldFolder `](#input-json-schema-type-foldfolder) | No | A folder (\`bodies\`, \`sketches\` or \`construction\`) to fold, scoped by \`path\` or \`component\`. |  |
| ` group ` | [` FoldGroup `](#input-json-schema-type-foldgroup) | No | A browser group to fold along with its nested subgroups, optionally scoped by \`path\` or \`component\`. |  |
| ` path ` | [` FoldPath `](#input-json-schema-type-foldpath) | No | A placement and its descendants, by occurrence ids (1 to 64). |  |


### Referenced types

#### Input JSON Schema type FoldComponent

` integer `

A component's id; 0 is the design. minimum: ` 0 `


#### Input JSON Schema type FoldFolder

` string `

A component folder whose branch is expanded or collapsed. enum: ` ["bodies", "sketches", "construction"] `


#### Input JSON Schema type FoldGroup

` integer `

A browser group's id. minimum: ` 0 `


#### Input JSON Schema type FoldPath

` array ` of (` integer `)

A placement, by the occurrence ids from the design down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FoldComponent": {
      "description": "A component's id; 0 is the design.",
      "minimum": 0,
      "type": "integer"
    },
    "FoldFolder": {
      "description": "A component folder whose branch is expanded or collapsed.",
      "enum": [
        "bodies",
        "sketches",
        "construction"
      ],
      "type": "string"
    },
    "FoldGroup": {
      "description": "A browser group's id.",
      "minimum": 0,
      "type": "integer"
    },
    "FoldPath": {
      "description": "A placement, by the occurrence ids from the design down.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open every row of the Browser below a row (`browser.expand_all`), open only the visible\nbranches while closing hidden and non-visibility rows (`browser.expand_visible`), or close\nthem, the row itself staying open (`browser.collapse_all`). Display only: not saved with the\ndesign and not an undo step. Give `path` or `component`, not both; and `folder` or `group`,\nnot both.",
  "properties": {
    "component": {
      "$ref": "#/$defs/FoldComponent",
      "description": "A component's own folders; 0 is the whole tree."
    },
    "folder": {
      "$ref": "#/$defs/FoldFolder",
      "description": "A folder (`bodies`, `sketches` or `construction`) to fold, scoped by `path` or `component`."
    },
    "group": {
      "$ref": "#/$defs/FoldGroup",
      "description": "A browser group to fold along with its nested subgroups, optionally scoped by `path` or `component`."
    },
    "path": {
      "$ref": "#/$defs/FoldPath",
      "description": "A placement and its descendants, by occurrence ids (1 to 64)."
    }
  },
  "title": "BrowserFoldParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.expand\_all\`, \`browser.expand\_visible\`, and \`browser.collapse\_all\` return: which Browser rows start open and which closed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed_by_default ` | ` array ` of (` string `) | Yes | Tree keys of the rows that start closed (Origin, Named Views, Features…), sorted. |  |
| ` open ` | ` boolean ` | Yes | True after \`browser.expand\_all\` or \`browser.expand\_visible\`, false after \`browser.collapse\_all\`. |  |
| ` open_by_default ` | ` array ` of (` string `) | Yes | Tree keys of the rows that start open, sorted. |  |
| ` close ` | ` array ` of (` string `) | No | Tree keys to close (\`browser.expand\_visible\` closes hidden and non-visibility rows so only visible branches remain open), sorted. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` close `

- ` Array item ` — ` string `

### Structure: ` closed_by_default `

- ` Array item ` — ` string `

### Structure: ` open_by_default `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.expand_all`, `browser.expand_visible`, and `browser.collapse_all` return: which\nBrowser rows start open and which closed.",
  "properties": {
    "close": {
      "description": "Tree keys to close (`browser.expand_visible` closes hidden and non-visibility rows so only\nvisible branches remain open), sorted.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "closed_by_default": {
      "description": "Tree keys of the rows that start closed (Origin, Named Views, Features…), sorted.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "open": {
      "description": "True after `browser.expand_all` or `browser.expand_visible`, false after `browser.collapse_all`.",
      "type": "boolean"
    },
    "open_by_default": {
      "description": "Tree keys of the rows that start open, sorted.",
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
    }
  },
  "required": [
    "open",
    "open_by_default",
    "closed_by_default"
  ],
  "title": "BrowserFoldResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path?: [occurrence ids] (that placement and its descendants); component?: id (that component's own folders); folder?: bodies|sketches|construction (that folder and its groups, scoped by path or component); group?: id (that group and its nested subgroups, optionally scoped by path or component); omit all for the whole tree, including folders that start closed (Origin, Named Views, Features). Display only: open/closed rows are not saved in the design and are not an undo step → open, open_by_default, closed_by_default
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "browser.expand_all",
  "label": "Expand All",
  "panel": "",
  "params": "path?: [occurrence ids] (that placement and its descendants); component?: id (that component's own folders); folder?: bodies|sketches|construction (that folder and its groups, scoped by path or component); group?: id (that group and its nested subgroups, optionally scoped by path or component); omit all for the whole tree, including folders that start closed (Origin, Named Views, Features). Display only: open/closed rows are not saved in the design and are not an undo step → open, open_by_default, closed_by_default",
  "ribbon": [],
  "shortcut": "Alt+Shift+E",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
