{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.thickness — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-inspect.thickness.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/inspect.thickness.md)

[Current command](../commands/inspect.thickness.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/BodyThickness/properties/measured/description ` | ` "Points measured: the positions of the body's display mesh." ` | ` "Points measured: positions of the body's display mesh, spread over every face." ` |
| ` /$defs/BodyThickness/properties/not_measured ` | **Not present** | ` {"description": "Why some points were not measured, when it is not for want of a normal or a hit: the\nanalysis's work for the body was spent (a large or blended body), or it was stopped.", "type": ["string", "null"]} ` |
| ` /properties/measuring ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/measuring `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "In the desktop app, the shown bodies still being measured beside the window, by name: not\nin `bodies` or `thinnest` yet. The view colours each as it is done; run the command again\nfor their numbers.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
