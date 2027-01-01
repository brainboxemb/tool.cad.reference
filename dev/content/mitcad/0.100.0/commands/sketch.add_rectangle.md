{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_rectangle",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_rectangle.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_rectangle.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_rectangle.json)

## Native command JSON Schema

A dimensioned rectangle: a fixed first corner, horizontal and vertical sides, width and height dimensions. Its reference: model\_reference \{"command": "sketch.add\_rectangle"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_rectangle" ` | Yes |  |  |
| ` corner ` | ` array ` of (` number `) | Yes | The first corner, a new fixed point: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` height ` | ` number \| string ` | Yes | The height: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` width ` | ` number \| string ` | Yes | The width: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` corner `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.add_rectangle",
    "corner": [
      0,
      0
    ],
    "height": 20,
    "sketch": "F1",
    "width": "w"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A dimensioned rectangle: a fixed first corner, horizontal and vertical sides, width and height dimensions. Its reference: model_reference {\"command\": \"sketch.add_rectangle\"}.",
  "examples": [
    {
      "cmd": "sketch.add_rectangle",
      "corner": [
        0,
        0
      ],
      "height": 20,
      "sketch": "F1",
      "width": "w"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.add_rectangle"
    },
    "corner": {
      "description": "The first corner, a new fixed point: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "height": {
      "description": "The height: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "width": {
      "description": "The width: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "corner",
    "width",
    "height"
  ],
  "title": "sketch.add_rectangle",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.add_rectangle` | `corner` [x, y] (a position only: the corner is a new fixed point; `sketch.rectangle` takes point ids), `width`, `height` (values) | a dimensioned rectangle: fixed first corner, horizontal and vertical constraints, `width` and `height` dimensions; result also `curves`, `region` |

## Identities and names

| What | Form | Notes |
|---|---|---|
| feature | `"F7"` | assigned when created and saved in the design file; its timeline position is separate |
| body | `"F7.b0"` | the creating feature and a number; its display name (`Body1`) is separate and can be renamed |
| component, occurrence | `"C2"`, `"O3"` | `C0` is the root component; names `Plate` and `Plate:2` are separate (see [Components and occurrences](assemblies.md#components-and-occurrences)) |
| sketch point, curve | `"p4"`, `"c3"` | one id space per sketch; `sketch.add_rectangle` makes lines `c<k>`..`c<k+3>` (line i from corner i to i + 1, corners counter-clockwise from the anchor) and then their corner points, a circle a curve and its centre |
| sketch constraint, dimension | `"k2"` | one id space per sketch |
| sketch text | `"t5"` | numbered with the points and curves |
| glyph contour of a text | `"t5.g2.c1"` | contour 1 of character 2 (spaces and line breaks counted) of text t5; usable wherever a curve id can stand in a name (`r{t5.g2.c0}`, `F3:side(t5.g2.c0)#1`, `#k` numbering the contour's pieces) |
| profile region | `"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"` | the sorted segments of its outer boundary; a circle alone is `"r{c5}"`; an end where several curves meet is `c2+c5`, a free end `-` |
| face | `"F3:side(c1[c4,c2])"`, `"F3:end(r{…})#1"` | named by the feature that made it; each feature type lists its face names below; `#k` numbers the pieces of a split face |
| edge | `"E{<face>\|<face>}"` | the two faces that meet there, sorted by text; `#k` when several edges lie between the same faces |
| vertex | `"V{<face>\|<face>\|…}"` | the faces that meet there, sorted |
