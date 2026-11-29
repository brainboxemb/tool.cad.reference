{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "file.insert_mesh — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-file.insert_mesh.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/file.insert_mesh.md)

[Current command](../commands/file.insert_mesh.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/GeometryParam ` | See value pair 1 | See value pair 1 |
| ` /properties/geometry ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/GeometryParam `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "For an OpenUSD file: meshes (the default) reads its meshes as mesh bodies; exact reads its exact B-rep where it has one as B-rep bodies of an Import feature, and only its meshes with no B-rep as mesh bodies. Matching ignores case and surrounding spaces.",
  "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([mM][eE][sS][hH][eE][sS]|[eE][xX][aA][cC][tT])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
  "type": "string"
}
```

#### Value pair 2: ` /properties/geometry `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/GeometryParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "For an OpenUSD file only (any other file is refused it): what it brings in. `meshes` (the\ndefault) reads its meshes as mesh bodies, as before; `exact` reads its exact B-rep where it\nhas one (a `BrepArray`'s solids and shells) as B-rep bodies of an Import\nfeature, and only its meshes with no B-rep as mesh bodies, the reply saying `geometry:\n\"exact\"` (`crease_angle_degrees` is refused with it)."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/geometry ` | **Not present** | `` {"description": "`exact` when an OpenUSD file was read for its exact geometry (`geometry: \"exact\"`): the\nfeature is then an Import feature, its B-reps B-rep bodies. Absent for meshes.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
