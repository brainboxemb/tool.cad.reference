{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "set_origin_visible",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/set_origin_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/set_origin_visible.json)

Commands \> Visibility and display

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/set_origin_visible.json)

## Native command JSON Schema

Shows or hides the root's origin planes, axes and point. Its reference: model\_reference \{"command": "set\_origin\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_origin_visible" ` | Yes |  |  |
| ` visible ` | ` boolean ` | Yes | Shown or hidden |  |
| ` opening ` | ` boolean ` | No | As a new design opens: no undo step, no new revision | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_origin_visible",
    "visible": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides the root's origin planes, axes and point. Its reference: model_reference {\"command\": \"set_origin_visible\"}.",
  "examples": [
    {
      "cmd": "set_origin_visible",
      "visible": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_origin_visible"
    },
    "opening": {
      "default": false,
      "description": "As a new design opens: no undo step, no new revision",
      "type": "boolean"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "visible"
  ],
  "title": "set_origin_visible",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Visibility and display

| Command | Fields | Result |
|---|---|---|
| `set_origin_visible` | `visible`, `opening` (default false: an undo step; true: as a new design opens, mitcad#1683, with no undo step and no new revision, so the document stays as modified as it was; the application shows the origin of every new design it opens so) | the root's Origin folder shown; undo step `Show Origin` / `Hide Origin` unless nothing changes; nothing recomputed |

## View › Show of the whole design

- A hidden kind is left out of the view in every component, linked
  ones included: `origins` the design's origin planes, axes and point
  and the joint origins, `construction` the construction planes, axes and
  points, `sketches` the sketches. No feature's own light bulb
  (`set_feature_visible`, `set_origin_visible`) changes: showing the kind
  again shows what the light bulbs show.
