{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.show_hidden_at",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.show_hidden_at.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.show_hidden_at.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.show_hidden_at.json)

## Input JSON Schema

\`browser.show\_hidden\_at\` (#24208): a ray in world space, as the view casts it under the cursor. The app fills it in when the command is started by its key or from command search.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` array ` of (` number `) | Yes | Which way it runs; any length but zero. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | Where the ray starts, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` direction `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` origin `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`browser.show_hidden_at` (#24208): a ray in world space, as the view casts it under the\ncursor. The app fills it in when the command is started by its key or from command search.",
  "properties": {
    "direction": {
      "description": "Which way it runs; any length but zero.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "origin": {
      "description": "Where the ray starts, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "origin",
    "direction"
  ],
  "title": "ShowHiddenAtParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.show\_hidden\_at\` returns: the hidden body it showed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body shown again. |  |
| ` point ` | ` array ` of (` number `) | Yes | Where the ray first meets it, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` point `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.show_hidden_at` returns: the hidden body it showed.",
  "properties": {
    "body": {
      "description": "The body shown again.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "point": {
      "description": "Where the ray first meets it, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "body",
    "point"
  ],
  "title": "ShownHiddenBody",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
origin: [x, y, z] mm, direction: [x, y, z] (a ray in world space; the app casts it under the cursor when the command is started by its key, unbound by default) → {body, point}: shows the nearest hidden body the ray meets, found on its exact faces; pressed again, the next one behind it. Refused when no hidden body is on the ray
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "browser.show_hidden_at",
  "label": "Show Hidden Body Under Cursor",
  "panel": "",
  "params": "origin: [x, y, z] mm, direction: [x, y, z] (a ray in world space; the app casts it under the cursor when the command is started by its key, unbound by default) → {body, point}: shows the nearest hidden body the ray meets, found on its exact faces; pressed again, the next one behind it. Refused when no hidden body is on the ray",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
