{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.rename",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.rename.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.rename.json)

## Input JSON Schema

Rename a named view. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` NewName `](#input-json-schema-type-newname) | Yes | The new name, 1 to 128 characters once surrounding spaces are cut; no other view may have it. |  |
| ` view ` | [` ViewKey `](#input-json-schema-type-viewkey) | Yes | The view to rename, by name. |  |


### Referenced types

#### Input JSON Schema type NewName

` string `

Text of 1 to 128 characters once surrounding spaces are cut.


#### Input JSON Schema type ViewKey

` string `

A named view's name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "NewName": {
      "description": "Text of 1 to 128 characters once surrounding spaces are cut.",
      "type": "string"
    },
    "ViewKey": {
      "description": "A named view's name.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a named view. One undo step.",
  "properties": {
    "name": {
      "$ref": "#/$defs/NewName",
      "description": "The new name, 1 to 128 characters once surrounding spaces are cut; no other view may\nhave it."
    },
    "view": {
      "$ref": "#/$defs/ViewKey",
      "description": "The view to rename, by name."
    }
  },
  "required": [
    "view",
    "name"
  ],
  "title": "ViewRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.rename\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | ` string ` | Yes | The view's name now, without surrounding spaces. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | A warning when \`view.apply\` turns to a standard view or the Home view first for the new name, so the renamed view cannot be restored by its name (#30302); left out when the name is the view's own. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.rename` returns.",
  "properties": {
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
    },
    "view": {
      "description": "The view's name now, without surrounding spaces.",
      "type": "string"
    },
    "warning": {
      "description": "A warning when `view.apply` turns to a standard view or the Home view first for the new\nname, so the renamed view cannot be restored by its name (#30302); left out when the name\nis the view's own.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "view"
  ],
  "title": "ViewRenamed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: name, name (a new name view.apply reads as a standard view is warned about, as view.save)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "view.rename",
  "label": "Rename Named View",
  "panel": "",
  "params": "view: name, name (a new name view.apply reads as a standard view is warned about, as view.save)",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": true,
      "label": "Rename Named View",
      "tab": "View"
    }
  ],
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
| 0.73.0 | metadata changed | output: modified |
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
