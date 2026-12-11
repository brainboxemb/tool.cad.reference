{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.home",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.home.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.home.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.home.json)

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
no parameters → home orientation framing the active canvas (with a drawing open, its whole sheet); display only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "home",
  "id": "view.home",
  "label": "Home View",
  "panel": "",
  "params": "no parameters → home orientation framing the active canvas (with a drawing open, its whole sheet); display only",
  "shortcut": "Home",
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
| [0.61.0](../../0.61.0/commands/view.home.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.home.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.home.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.home.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.home.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.home.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.home.md) | metadata changed | unchanged |
| [0.48.1](../../0.48.1/commands/view.home.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/view.home.md) | metadata changed | unchanged |
| [0.43.0](../../0.43.0/commands/view.home.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.home.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
