{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.commit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.prototype.commit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.prototype.commit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.prototype.commit.json)

Finish Form

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component_name ` | ` string \| null ` | No | The name of the component \`new\_component\` makes. |  |
| ` name ` | ` string \| null ` | No |  |  |
| ` new_component ` | ` boolean \| null ` | No | \`true\` makes the Form in its own component; \`false\` takes an edited Form out of the component it started. |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` targets ` | ` array ` of (` string `) | No |  | default: ` [] ` |
| ` tolerance ` | ` number \| null ` | No |  | format: ` "double" ` |


### Structure: ` targets `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "component_name": {
      "description": "The name of the component `new_component` makes.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "type": [
        "string",
        "null"
      ]
    },
    "new_component": {
      "description": "`true` makes the Form in its own component; `false` takes an edited Form out of the\ncomponent it started.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "operation": {
      "type": [
        "string",
        "null"
      ]
    },
    "targets": {
      "default": [],
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "tolerance": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "Commit",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "AnyValue"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tolerance?: mm (default: the staged Finish tolerance, else the saved one, else 0.05 mm as the app uses); operation?: new|join|cut|intersect|new_component; new_component?: true makes the Form in its own component, false takes an edited one out of it; component_name?; targets?: body names; name?. Uses staged Finish options when omitted. Fit and sew CAD patches and save the editable Form feature.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "finish",
  "id": "form.prototype.commit",
  "label": "Finish Form",
  "panel": "",
  "params": "tolerance?: mm (default: the staged Finish tolerance, else the saved one, else 0.05 mm as the app uses); operation?: new|join|cut|intersect|new_component; new_component?: true makes the Form in its own component, false takes an edited one out of it; component_name?; targets?: body names; name?. Uses staged Finish options when omitted. Fit and sew CAD patches and save the editable Form feature.",
  "ribbon": [
    {
      "group": "Finish Form",
      "in_menu": false,
      "label": "Finish Form",
      "tab": "Form"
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
