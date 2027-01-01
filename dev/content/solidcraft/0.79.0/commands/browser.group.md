{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.group",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.group.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.group.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.group.json)

## Input JSON Schema

Make a group in a Browser folder, of the items given or empty. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer \| null ` | No | The component whose folder it is. Default: 0, the design. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` folder ` | [` BrowserFolder `](#input-json-schema-type-browserfolder) | No | The folder: bodies, sketches, construction, welds, weld\_symbols or components. Needed unless \`parent\` gives it. |  |
| ` items ` | [` GroupedItems `](#input-json-schema-type-groupeditems) | No | The items to put in it, by key; they leave the other groups they were in. |  |
| ` name ` | [` GroupName `](#input-json-schema-type-groupname) \| ` null ` | No | The group's name, at most 128 characters. Default: "Group" and the next number in the folder. |  |
| ` parent ` | [` GroupId `](#input-json-schema-type-groupid) \| ` null ` | No | The group the new one nests in, which gives it its component and folder (at most 8 levels). |  |


### Structure: ` name `

- ` anyOf 1 ` — [` GroupName `](#input-json-schema-type-groupname)
- ` anyOf 2 ` — ` null `

### Structure: ` parent `

- ` anyOf 1 ` — [` GroupId `](#input-json-schema-type-groupid)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BrowserFolder

` string `

A browser folder: bodies, sketches, construction, welds (the Welds folder), weld\_symbols (the Annotations folder's weld symbols) or components (the placed sub-components). enum: ` ["bodies", "sketches", "construction", "welds", "weld_symbols", "components"] `


#### Input JSON Schema type GroupId

` integer `

A browser group's id (see \`browser.group\`). minimum: ` 0 `


#### Input JSON Schema type GroupName

` string `

A name of at most 128 characters once surrounding spaces are cut.


#### Input JSON Schema type GroupedItems

` array ` of (` string `)

Item keys (strings). minItems: ` 0 `; maxItems: ` 10000 `

- ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 256 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BrowserFolder": {
      "description": "A browser folder: bodies, sketches, construction, welds (the Welds folder), weld_symbols (the Annotations folder's weld symbols) or components (the placed sub-components).",
      "enum": [
        "bodies",
        "sketches",
        "construction",
        "welds",
        "weld_symbols",
        "components"
      ],
      "type": "string"
    },
    "GroupId": {
      "description": "A browser group's id (see `browser.group`).",
      "minimum": 0,
      "type": "integer"
    },
    "GroupName": {
      "description": "A name of at most 128 characters once surrounding spaces are cut.",
      "type": "string"
    },
    "GroupedItems": {
      "description": "Item keys (strings).",
      "items": {
        "maxLength": 256,
        "minLength": 1,
        "type": "string"
      },
      "maxItems": 10000,
      "minItems": 0,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a group in a Browser folder, of the items given or empty. One undo step.",
  "properties": {
    "component": {
      "default": null,
      "description": "The component whose folder it is. Default: 0, the design.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "folder": {
      "$ref": "#/$defs/BrowserFolder",
      "description": "The folder: bodies, sketches, construction, welds, weld_symbols or components. Needed unless `parent` gives it."
    },
    "items": {
      "$ref": "#/$defs/GroupedItems",
      "description": "The items to put in it, by key; they leave the other groups they were in."
    },
    "name": {
      "anyOf": [
        {
          "$ref": "#/$defs/GroupName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The group's name, at most 128 characters. Default: \"Group\" and the next number in the folder."
    },
    "parent": {
      "anyOf": [
        {
          "$ref": "#/$defs/GroupId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The group the new one nests in, which gives it its component and folder (at most 8\nlevels)."
    }
  },
  "title": "BrowserGroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.group\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes | The new group's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` parent ` | ` integer \| null ` | Yes | The group it is in, or \`null\` at the folder's top level. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.group` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The new group's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parent": {
      "description": "The group it is in, or `null` at the folder's top level.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "group",
    "name",
    "parent"
  ],
  "title": "BrowserGroupMade",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
folder?: bodies|sketches|construction|welds|weld_symbols|components (welds and weld_symbols: items are weld ids, component 0); component?: id (default 0); parent?: group id (the new group nests in it, taking its component and folder; at most 8 levels); name?; items?: [keys] (they leave other groups; for `components`, the ids of the components placed in it)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "browser.group",
  "label": "New Group",
  "panel": "",
  "params": "folder?: bodies|sketches|construction|welds|weld_symbols|components (welds and weld_symbols: items are weld ids, component 0); component?: id (default 0); parent?: group id (the new group nests in it, taking its component and folder; at most 8 levels); name?; items?: [keys] (they leave other groups; for `components`, the ids of the components placed in it)",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
