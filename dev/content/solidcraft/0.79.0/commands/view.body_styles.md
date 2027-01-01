{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.body_styles",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.body_styles.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.body_styles.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.body_styles.json)

## Input JSON Schema

Apply saved body styles or temporarily draw every body in the view's visual style.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | True uses the styles saved in the design. False leaves them saved but ignores them. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Apply saved body styles or temporarily draw every body in the view's visual style.",
  "properties": {
    "enabled": {
      "description": "True uses the styles saved in the design. False leaves them saved but ignores them.",
      "type": "boolean"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "BodyStylesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The window applies this setting without changing the design or the view's visual style.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The window applies this setting without changing the design or the view's visual style.",
  "properties": {
    "enabled": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "BodyStylesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled: bool → enabled. Use saved body styles when true. False applies the view style to every body without clearing saved styles
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style",
  "id": "view.body_styles",
  "label": "Use Body Styles",
  "panel": "",
  "params": "enabled: bool → enabled. Use saved body styles when true. False applies the view style to every body without clearing saved styles",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
