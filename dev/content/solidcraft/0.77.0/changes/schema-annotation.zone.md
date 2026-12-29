{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "annotation.zone — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-annotation.zone.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.zone.md)

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/MiddlePlane/properties/normal/description ` | ` "The face's unit normal, out of the material." ` | ` "Its unit normal, on the side of the face's own, out of the material. For parallelism and\nperpendicularity it is at exactly 0° or 90° to the first datum, else it is the face's." ` |
| ` /properties/status/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/status/description `

**0.76.0**

```json
"`ok`; `lost`, `ambiguous`, `suppressed`, `failed` or `unmeasurable` when its face or a datum\nisn't found as one flat face (`ambiguous` too when two datum features share a letter);\n`invalid` when the frame can't have a zone as it is; `not_yet` when a zone like it isn't\ndescribed yet."
```

**0.77.0**

```json
"`ok`; `lost`, `ambiguous`, `suppressed`, `failed` or `unmeasurable` when its face or a datum\nisn't found as one flat face (`ambiguous` too when two datum features share a letter,\n`unmeasurable` too when a name is found, but not by its exact history); `invalid` when the\nframe can't have a zone as it is, such as one with a datum on another component's face;\n`not_yet` when a zone like it isn't described yet."
```

Native metadata comparison only; runtime compatibility is not verified.
