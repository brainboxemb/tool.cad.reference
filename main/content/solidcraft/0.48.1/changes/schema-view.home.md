{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.home — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.home.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/view.home.md)

[Current command](../commands/view.home.md)

## Input: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.fit` and `view.home` take no parameters: the first frames the model or what is selected,\nthe second first returns the camera to its starting direction. Both are display actions the\nwindow applies in its own view (with a drawing open, its sheet): the design is not changed,\nnothing is added to undo, and no dialog opens. Both refuse a key they don't read, so one\ncontract describes both calls.",
  "title": "FitHomeParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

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

Native metadata comparison only; runtime compatibility is not verified.
