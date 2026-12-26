{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/name/description ` | See value pair 1 | See value pair 1 |
| ` /properties/translate_world/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/name/description `

**0.61.0**

```json
"The joint's new name, at most 128 characters once surrounding spaces are cut (the joint's\nown name is taken whatever its length). Blank text changes nothing."
```

**0.73.0**

```json
"The joint's new name, at most 128 characters once surrounding spaces are cut (the joint's\nown name is taken whatever its length). Left out or blank, the joint keeps its name, but an\nautomatic one (`Rigid Joint1`) follows a changed `type`."
```

#### Value pair 2: ` /properties/translate_world/description `

**0.61.0**

```json
"Shift b relative to a by this vector `[dx, dy, dz]`, in mm in WORLD coordinates (#24112),\nincluding off the joint's offset axis: the joint's `offset` and `offset_x` / `offset_y`\nchange by the vector's parts along a's frame. A plain rigid joint only; not with `a`, `b`,\n`type`, `offset`, `offset_x` or `offset_y`. An offset that followed an expression becomes\nthe number."
```

**0.73.0**

```json
"Shift b relative to a by this vector `[dx, dy, dz]`, in mm in WORLD coordinates (#24112),\nincluding off the joint's offset axis: the joint's `offset` and `offset_x` / `offset_y`\nchange by the vector's parts along a's frame. A plain rigid joint only; not with `a`, `b`,\n`type`, `offset`, `offset_x` or `offset_y`. An offset that follows an expression keeps it,\nwith the shift added to it (`(expression) + 5 mm`)."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/name ` | **Not present** | ` {"description": "The joint's new name, when its automatic name followed its new type.", "type": ["string", "null"]} ` |
| ` /properties/warnings ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/warnings `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Both sides moved to other faces with `flip` left out while the joint has `flip: true`: that\nflip was set for the old faces and may turn b over on the new ones. Left out when there is\nnone.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
