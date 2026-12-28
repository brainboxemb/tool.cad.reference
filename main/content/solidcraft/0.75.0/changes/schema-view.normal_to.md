{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "view.normal_to — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-view.normal_to.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.normal_to.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/FacedSection ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/section ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FacedSection"}, {"type": "null"}], "description": "Face this section instead of the selection, from its open side, centred on what its plane\ncuts."} ` |

#### Value pair 1: ` /$defs/FacedSection `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "anyOf": [
    {
      "description": "The id of a plane of the Section Analysis, on show or hidden.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    {
      "description": "The name of a saved section: its first plane is faced.",
      "type": "string"
    }
  ],
  "description": "A section for `view.normal_to` to face."
}
```

#### Value pair 2: ` /description `

**0.74.0**

```json
"Look along a straight model edge or normal to a planar edge, planar face, plane or\nfinished sketch curve or profile. Uses the first supported selection. Targets the\npick on model geometry, the centre for circular edges and arcs, the origin for\nplanes and the centroid for profiles. Repeat to flip sides. Keeps the camera's\ndistance, projection and up axis without editing the design or adding undo history."
```

**0.75.0**

```json
"Look along a straight model edge or normal to a planar edge, planar face, plane or\nfinished sketch curve or profile, or squarely at the cut of a `section`. Uses the first\nsupported selection when no `section` is given. Targets the pick on model geometry, the\ncentre for circular edges and arcs, the origin for planes and the centroid for profiles.\nRepeat to flip sides. Keeps the camera's distance, projection and up axis without editing\nthe design or adding undo history."
```

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /description ` | `` "What the standard views and `view.normal_to` return: the camera after the turn, which the\nsession keeps as its view." `` | `` "What `view.normal_to` returns: the camera after the turn, which the session keeps as its view." `` |
| ` /properties/cuts ` | **Not present** | `` {"description": "With `section`: whether its plane cuts a visible body. The view is centred on that cut, else\nit keeps looking where it did.", "type": ["boolean", "null"]} `` |
| ` /title ` | ` "CameraReply" ` | ` "NormalToReply" ` |

Native metadata comparison only; runtime compatibility is not verified.
