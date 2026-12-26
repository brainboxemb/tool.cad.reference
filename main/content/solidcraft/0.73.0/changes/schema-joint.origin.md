{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.origin — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.origin.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.origin.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/body/description ` | See value pair 2 | See value pair 2 |
| ` /properties/occurrence/description ` | ` "The occurrence the origin is on, by id or name. Default: found from the point, or the\nnamed face's component." ` | `` "The occurrence the origin is on, by id or name. Default: the placement of `body`, else\nfound from the point, or the named face's component." `` |
| ` /properties/path/description ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Make a named joint origin: a frame on a face, a round edge, an edge, a point, or given\noutright, that joints can then take for a side by its name. Give one of `face`, `circle`,\n`edge`, `point` or `frame`; a face or circle given by its name is found again by name, so the\norigin follows its face as the design changes. Keys that apply only to some of these (`on` and\n`corner` to an edge; `end` to a circle; `body` to a name) are read only then."
```

**0.73.0**

```json
"Make a named joint origin: a frame on a face, a round edge, an edge, a point, or given\noutright, that joints can then take for a side by its name. Give one of `face`, `circle`,\n`edge`, `point` or `frame`; a face or circle given by its name is found again by name, so the\norigin follows its face as the design changes. Keys that apply only to some of these (`on` and\n`corner` to an edge; `end` to a circle) are read only then. `body` puts the origin on that\nbody's placement."
```

#### Value pair 2: ` /properties/body/description `

**0.61.0**

```json
"With a face or circle given by its name: the body the face is on."
```

**0.73.0**

```json
"The body the origin is on, by its name as `model.bodies` lists it: the origin goes on that\nbody's placement, even where another part is as near the point (a copy's name says which\ncopy; the body's own name, its placement nearest the point). With `occurrence` or `path`:\na body of that placement. Also the body a face name is on."
```

#### Value pair 4: ` /properties/path/description `

**0.61.0**

```json
"The placement picked on: occurrence ids from the top of the assembly down, ending at\n`occurrence`, so a part in a sub-assembly placed more than once is on that copy. Default:\nthe occurrence's first placement, or with no occurrence the placement nearest the pick."
```

**0.73.0**

```json
"The placement picked on: occurrence ids from the top of the assembly down, ending at\n`occurrence`, so a part in a sub-assembly placed more than once is on that copy. Default:\nthe occurrence's first placement, or with no occurrence the placement of `body` or else\nthe placement nearest the pick."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | `` {"description": "A `face` point on the border between faces: which one was taken, and the others there. Left\nout when there is none.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
