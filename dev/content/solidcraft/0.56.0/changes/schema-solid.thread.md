{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.thread — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.thread.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.thread.md)

[Current command](../commands/solid.thread.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ModelThread/description ` | ` "A cosmetic thread: on which cylinder, its size, and the threaded part of the axis." ` | ` "A thread: on which cylinder, its size, and the threaded part of the axis." ` |
| ` /properties/thread/description ` | `` "The cosmetic thread as `model.threads` lists it (the first face's, with `faces`), or `null`\nfor a modelled thread." `` | `` "The cosmetic thread on the first face, if any, or `null` for a modelled thread (which is the\nbody's groove, not an annotation). `model.threads` lists both kinds." `` |

Native metadata comparison only; runtime compatibility is not verified.
