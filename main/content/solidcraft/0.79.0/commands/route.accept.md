{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "route.accept",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/route.accept.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/route.accept.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/route.accept.json)

## Input JSON Schema

Accept a route's installation: solve the cable's shape where the parts are placed now and save it on the route, with the anchor placements it was accepted at. Route Check's pose chain and the Cable body's rebuild are seeded from it, so a cable with two mirror shapes follows the side the user installed instead of whichever side a cold solve lands on. One undo step. Editing the route's anchors or lengths clears it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` route ` | ` number \| string ` | Yes | A saved route, by id (a number) or name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Accept a route's installation: solve the cable's shape where the parts are placed now and\nsave it on the route, with the anchor placements it was accepted at. Route Check's pose\nchain and the Cable body's rebuild are seeded from it, so a cable with two mirror shapes\nfollows the side the user installed instead of whichever side a cold solve lands on. One\nundo step. Editing the route's anchors or lengths clears it.",
  "properties": {
    "route": {
      "description": "A saved route, by id (a number) or name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "route"
  ],
  "title": "RouteAcceptParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`route.accept\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` length_mm ` | ` number ` | Yes | The accepted installation's whole length, in mm. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The route's name. |  |
| ` route ` | ` integer ` | Yes | The route's id, unchanged by the acceptance. | minimum: ` 0 `; format: ` "uint64" ` |
| ` spans ` | ` integer ` | Yes | How many spans the accepted installation's centreline lists. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `route.accept` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "length_mm": {
      "description": "The accepted installation's whole length, in mm.",
      "format": "double",
      "type": "number"
    },
    "name": {
      "description": "The route's name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "route": {
      "description": "The route's id, unchanged by the acceptance.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "spans": {
      "description": "How many spans the accepted installation's centreline lists.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "route",
    "name",
    "spans",
    "length_mm"
  ],
  "title": "RouteAccepted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
route: id|name (a route with its lengths) → route, name, spans, length_mm: the cable's solved shape where the parts are placed now, kept on the route as the installation the user accepted. Route Check's pose chain and the Cable body's rebuild are seeded from it, so a cable with two mirror shapes follows the installed side instead of whichever side a cold solve lands on; Route Check's reply says which it did (shape.followed_accepted). Editing the route's anchors or lengths clears the acceptance. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "checkpoint",
  "id": "route.accept",
  "label": "Accept Cable Installation",
  "panel": "",
  "params": "route: id|name (a route with its lengths) → route, name, spans, length_mm: the cable's solved shape where the parts are placed now, kept on the route as the installation the user accepted. Route Check's pose chain and the Cable body's rebuild are seeded from it, so a cable with two mirror shapes follows the installed side instead of whichever side a cold solve lands on; Route Check's reply says which it did (shape.followed_accepted). Editing the route's anchors or lengths clears the acceptance. One undo step",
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
