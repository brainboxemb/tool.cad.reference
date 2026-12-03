{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "drawing.hole_callout — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-drawing.hole_callout.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/drawing.hole_callout.md)

[Current command](../commands/drawing.hole_callout.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/CalloutValues/properties/count/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/CalloutValues/properties/unlike ` | **Not present** | `` {"description": "How many copies read otherwise (another diameter, through where this is blind, blind to\nanother depth): not in `count`. Absent when none.", "format": "uint", "minimum": 0, "type": "integer"} `` |

#### Value pair 1: ` /$defs/CalloutValues/properties/count/description `

**0.53.0**

```json
"How many holes the feature drills (all of them, which may differ in extent; see `extent`)."
```

**0.54.1**

```json
"How many holes the callout counts: the feature's own (which may differ in extent; see\n`extent`) and the copies later patterns and mirrors of the feature made that read as this\none does (same diameter, through or blind to the same depth below their own start face)."
```

Native metadata comparison only; runtime compatibility is not verified.
