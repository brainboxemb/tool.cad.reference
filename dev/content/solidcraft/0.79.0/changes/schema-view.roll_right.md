{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "view.roll_right — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-view.roll_right.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/view.roll_right.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`view.fit` and `view.home` take no parameters: the first frames the model or what is selected,\nthe second first returns the camera to its starting direction. Both are display actions the\nwindow applies in its own view (with a drawing open, its sheet): the design is not changed,\nnothing is added to undo, and no dialog opens. Both refuse a key they don't read, so one\ncontract describes both calls.",
    "title": "FitHomeParams",
    "type": "object"
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
