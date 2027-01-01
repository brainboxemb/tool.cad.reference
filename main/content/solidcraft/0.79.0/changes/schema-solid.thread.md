{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "solid.thread — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-solid.thread.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.thread.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/class/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/class/description `

**0.77.0**

```json
"The thread's tolerance class: one the thread service gives the thread on the face's side (a\nshaft's `6g` or `2A`, a hole's `6H` or `2B`). A modelled thread is made at the middle of its\ntolerances; a cosmetic one carries it for drawings.\nA class the designation writes after the size (`1/4-20 UNC-2A`) is its class too; given\nboth, they must agree. Blank text is the same as left out. Needs `designation`."
```

**0.79.0**

```json
"The thread's tolerance class: one the thread service gives the thread on the face's side (a\nshaft's `6g` or `2A`, a hole's `6H` or `2B`). A side whose standard gives it one tolerance\nwith no class letter takes it as `internal` or `external` (a G or Rp hole: `internal`); a\ntaper thread takes none. A modelled thread is made at the middle of its tolerances; a\ncosmetic one carries it for drawings.\nA class the designation writes after the size (`1/4-20 UNC-2A`) is its class too; given\nboth, they must agree. Blank text is the same as left out. Needs `designation`."
```

Native metadata comparison only; runtime compatibility is not verified.
