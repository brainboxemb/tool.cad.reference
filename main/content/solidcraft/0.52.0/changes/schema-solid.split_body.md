{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.split_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.split_body.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.split_body.md)

[Current command](../commands/solid.split_body.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/curves ` | See value pair 2 | See value pair 2 |
| ` /properties/extend ` | See value pair 3 | See value pair 3 |
| ` /properties/line/description ` | See value pair 4 | See value pair 4 |
| ` /properties/plane/description ` | `` "The plane to split across. Read when none of `tool`, `sketch` and `line` is given; then it\nis required." `` | `` "The plane to split across. Read when none of `tool`, `sketch`, `line` and `curves` is given;\nthen it is required." `` |
| ` /properties/sketch/description ` | `` "With `line`: the sketch, by feature id (not its name), whose line splits the body." `` | `` "With `line` or `curves`: the sketch, by feature id (not its name), whose curves split the\nbody." `` |
| ` /properties/tool/description ` | `` "A face of a body to split along, its surface extended. Read when neither `sketch` nor\n`line` is given." `` | `` "A face of a body to split along, its surface extended. Read when none of `sketch`, `line`\nand `curves` is given." `` |
| ` /properties/tool_sheet/description ` | See value pair 8 | See value pair 8 |

#### Value pair 1: ` /description `

**0.50.0**

```json
"Cut a body into pieces along a plane, a face of another body (its surface extended), or a\nstraight sketch line (along the sketch's normal). Each piece becomes a body."
```

**0.52.0**

```json
"Cut a body into pieces along a plane, a face of another body (its surface extended), or sketch\ncurves (along the sketch's normal). Each piece becomes a body. A surface body split with\n`tool_sheet` `body` is cut into its connected regions, each a surface body."
```

#### Value pair 2: ` /properties/curves `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "With `sketch`: more curve ids, joined end to end with `line` (when given) into one chain\nthat splits the body as the sheet it sweeps, as for a single curve.",
  "items": {
    "type": "string"
  },
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/extend `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "With `sketch`: true (the default) continues an open chain's ends along their tangents past\nthe body; false cuts with the curves exactly as drawn, refused where they do not cut the\nbody through.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 4: ` /properties/line/description `

**0.50.0**

```json
"With `sketch`: a straight line's id; the body is split by the plane through it along the\nsketch's normal, which follows the line when the sketch changes."
```

**0.52.0**

```json
"With `sketch`: a curve's id. A straight line splits the body by the plane through it along\nthe sketch's normal; any other curve (an arc, a spline) by the sheet it sweeps along the\nnormal through the body, its open ends continued along their tangents past the body. The\nsplit follows the curve when the sketch changes."
```

#### Value pair 8: ` /properties/tool_sheet/description `

**0.50.0**

```json
"With `tool`: what of the tool body cuts. `extended` (the default): the face's surface\nextended. `faces`: the `tool` face and the faces at `tool_faces`, exactly as they are, not\nextended. `body`: every face of the tool's surface body, exactly as it is."
```

**0.52.0**

```json
"With `tool`: what of the tool body cuts. `extended` (the default): the face's surface\nextended. `faces`: the `tool` face and the faces at `tool_faces`, exactly as they are, not\nextended. `body`: every face of the tool's surface body, exactly as it is; it also splits\na surface body, into the regions the tool bodies cut it into."
```

Native metadata comparison only; runtime compatibility is not verified.
