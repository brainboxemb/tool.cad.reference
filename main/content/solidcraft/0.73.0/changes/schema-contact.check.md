{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "contact.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-contact.check.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/contact.check.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ContactCollision/properties/depth_mm/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/ContactUnchecked ` | See value pair 2 | See value pair 2 |
| ` /properties/unchecked ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/ContactCollision/properties/depth_mm/description `

**0.61.0**

```json
"How deep (mm)."
```

**0.73.0**

```json
"The witnessed depth in millimetres. If the maximum could not be bounded to the contact\ntolerance, the bodies also appear in `unchecked` and this depth is a lower bound: 0 for a\npair decided by the volume the bodies share (a body with no depth bound, such as an offset\nface, or a depth search that ran out of work)."
```

#### Value pair 2: ` /$defs/ContactUnchecked `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A body `contact.check` could not check.",
  "properties": {
    "body": {
      "description": "The body's name.",
      "type": "string"
    },
    "code": {
      "description": "Why, as a stable code: `mesh` (a mesh body), `placement` (its placement could not be\napplied), `overlap` (the kernel could not measure the pair to the contact tolerance), or\n`not_in_component` (Enable All Contact checks the bodies of components; this one is in none).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrence": {
      "description": "The contact set member (occurrence) the body is in; empty for a body in no component.",
      "type": "string"
    },
    "reason": {
      "description": "Why it was not checked, in English.",
      "type": "string"
    }
  },
  "required": [
    "occurrence",
    "body",
    "code",
    "reason"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/unchecked `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Bodies of an active contact set without a complete measurement. These include mesh bodies,\nbodies whose placement failed, and bodies in pairs the kernel could not measure to the\ncontact tolerance. Enable All Contact also lists bodies in no component.",
  "items": {
    "$ref": "#/$defs/ContactUnchecked"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
