{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.review",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.review.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.review.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.review.json)

## Input JSON Schema

Show or hide the navigation bar. A window setting the app keeps, not saved with the design; the same optional flag as the other viewport toggles, under the key this command uses.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visible ` | ` boolean ` | No | True shows the bar, false hides it; omitted toggles it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide the navigation bar. A window setting the app keeps, not saved with the design; the\nsame optional flag as the other viewport toggles, under the key this command uses.",
  "properties": {
    "visible": {
      "description": "True shows the bar, false hides it; omitted toggles it.",
      "type": "boolean"
    }
  },
  "title": "NavigationBarParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.navigation\_bar\` answers: the flag it was given, and nothing when the call asked for a toggle.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` visible ` | ` boolean \| null ` | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.navigation_bar` answers: the flag it was given, and nothing when the call asked for\na toggle.",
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
    "visible": {
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "NavigationBarResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
visible?: bool (omitted: toggle) → visible?; show the Review list and the review pins on the model, and let M mark (window setting; the markups themselves are markup.*)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "review_mark",
  "id": "view.review",
  "label": "Review",
  "panel": "INSPECT",
  "params": "visible?: bool (omitted: toggle) → visible?; show the Review list and the review pins on the model, and let M mark (window setting; the markups themselves are markup.*)",
  "ribbon": [
    {
      "group": "Check",
      "in_menu": true,
      "label": "Review",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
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
