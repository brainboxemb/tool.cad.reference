{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.level",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.level.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.level.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.level.json)

## Input JSON Schema

\`view.fit\` and \`view.home\` take no parameters: the first frames the model or what is selected, the second first returns the camera to its starting direction. Both are display actions the window applies in its own view (with a drawing open, its sheet): the design is not changed, nothing is added to undo, and no dialog opens. Both refuse a key they don't read, so one contract describes both calls.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.fit` and `view.home` take no parameters: the first frames the model or what is selected,\nthe second first returns the camera to its starting direction. Both are display actions the\nwindow applies in its own view (with a drawing open, its sheet): the design is not changed,\nnothing is added to undo, and no dialog opens. Both refuse a key they don't read, so one\ncontract describes both calls.",
  "title": "FitHomeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the two framing commands answer: nothing, because the window frames its own view and has nothing to report back. A call with a key either command doesn't read is refused by the command itself, so no reply carries \`param\_warnings\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the two framing commands answer: nothing, because the window frames its own view and has\nnothing to report back. A call with a key either command doesn't read is refused by the command\nitself, so no reply carries `param_warnings`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "title": "FitHomeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → turn a rolled view about its line of sight until up (the design's own top, when it has one) is up on the screen; keeps the direction, target, zoom and projection; display only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.level",
  "label": "Level View",
  "panel": "",
  "params": "no parameters → turn a rolled view about its line of sight until up (the design's own top, when it has one) is up on the screen; keeps the direction, target, zoom and projection; display only",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
