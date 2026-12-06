{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.insert_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.insert_dxf.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.insert_dxf.md)

[Current command](../commands/sketch.insert_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/fixed/description ` | See value pair 1 | See value pair 1 |
| ` /properties/group ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/fixed/description `

**0.54.1**

```json
"`true` puts a Fix constraint on every point the drawing adds (as `sketch.constraint.fix`\ndoes), so it stays where it is put; a circle's or ellipse's radius stays free, and text and\nthe points the sketch already had are not touched. Default: false."
```

**0.56.0**

```json
"`true` puts a Fix constraint on every point the drawing adds (as `sketch.constraint.fix`\ndoes), so it stays where it is put; a circle's or ellipse's radius stays free, and text and\nthe points the sketch already had are not touched. With `group`, only the group's two\naxis ends are fixed (and any point no curve holds), which holds the whole group; Ungroup\nGroup then leaves its curves free and only the axis line fixed. Default: false."
```

#### Value pair 2: ` /properties/group `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "default": null,
  "description": "`true` makes the curves the drawing adds one group, as `sketch.group.make` makes one, with Fixed\nscale: they keep their shape and move and turn as one. The group's origin goes where `at`\nputs the file's origin (with `align` \"center\", the drawing's middle; with `size_from`\n\"viewbox\" as well, the sheet's middle) and its axis runs along `angle`, about as long as\nthe drawing is large. Text stays outside the group (groups of text are not supported yet).\nThe reply's `group` gives the group. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/InsertedGroup ` | See value pair 1 | See value pair 1 |
| ` /properties/group ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/InsertedGroup"}, {"type": "null"}], "description": "With `group: true`: the group the drawing's curves became. Left out otherwise, and when\nthe drawing added no curves."} `` |

#### Value pair 1: ` /$defs/InsertedGroup `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "The group an insert with `group: true` made: its id, with the axis and origin `sketch.group.make`\nalso replies with.",
  "properties": {
    "axis": {
      "description": "The group's axis, a construction line from its origin along the insert angle: constrain\nit to turn the group.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The group's id.",
      "type": "string"
    },
    "origin": {
      "description": "The group's origin, the axis start: constrain it to place the group.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "axis",
    "origin"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
