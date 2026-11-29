{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "component.relink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-component.relink.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/component.relink.md)

[Current command](../commands/component.relink.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/RelinkNames ` | See value pair 1 | See value pair 1 |
| ` /properties/names ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/RelinkNames `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "Which names `component.relink` leaves on the linked bodies: `keep` (the names they have) or\n`sync` (the new source's names). The variants carry no docs of their own, so the schema is a\nplain `enum` of the two strings.",
  "enum": [
    "keep",
    "sync"
  ],
  "type": "string"
}
```

#### Value pair 2: ` /properties/names `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RelinkNames"
    },
    {
      "type": "null"
    }
  ],
  "description": "`keep` (the default) leaves the body names as relinking always did (replaced only when\nthe new source has another number of bodies); `sync` takes the new source's body names,\nalso in the materials, appearances and features that name those bodies, and gives the\nlinked feature the source design's name when it still has its component's. The\ncomponent's own name stays yours. Not used when `occurrence` relinks one of several\nplacements: that placement then shows a component made from the new source."
}
```

Native metadata comparison only; runtime compatibility is not verified.
