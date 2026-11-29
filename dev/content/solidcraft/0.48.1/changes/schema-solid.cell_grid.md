{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.cell_grid — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.cell_grid.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.cell_grid.md)

[Current command](../commands/solid.cell_grid.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CellGridModeParam/description ` | `` "What the feature does with its cells. Only `cut` is built so far." `` | ` "What the feature does with its cells." ` |
| ` /$defs/CellGridModeParam/oneOf ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/depth/description ` | `` "How deep the cells are cut along the sketch normal. Required unless `through_all`." `` | `` "How deep the cells are cut, or how high they stand when raised, along the sketch normal.\nRequired unless `through_all`." `` |
| ` /properties/direction/description ` | ` "Which way to cut. Default: positive (along the sketch normal)." ` | ` "Which way to cut or raise. Default: positive (along the sketch normal)." ` |
| ` /properties/mode/description ` | ` "What to do with the cells. Default: cut." ` | ` "What to do with the cells: cut them out, or raise them as material. Default: cut." ` |
| ` /properties/targets/description ` | `` "The bodies to cut. Default: the bodies of the active component (or `participants`)." `` | `` "The bodies to cut, or to join the raised cells to. Default: the bodies of the active component (or `participants`)." `` |
| ` /properties/through_all/description ` | `` "Cut through every body in the way, instead of `depth`." `` | `` "Cut through every body in the way, instead of `depth`. Refused with `mode: raised`." `` |

#### Value pair 2: ` /$defs/CellGridModeParam/oneOf `

**0.45.0**

```json
[
  {
    "const": "cut",
    "description": "Cut the cells out of the bodies.",
    "type": "string"
  }
]
```

**0.48.1**

```json
[
  {
    "const": "cut",
    "description": "Cut the cells out of the bodies.",
    "type": "string"
  },
  {
    "const": "raised",
    "description": "Add the cells as material: they stand `depth` from the sketch plane in `direction`, joined\nto the bodies (a new body if there is none). Not with `through_all`.",
    "type": "string"
  }
]
```

#### Value pair 3: ` /description `

**0.45.0**

```json
"Fill the closed profiles of a sketch with cells of one shape and cut them out of the bodies:\nvents, speaker grilles, weight-saving pockets. A profile's outer loop is the field to fill;\na loop inside it is a keep-out that no cell crosses. The cells are cut in one operation, a few\nhundred at most (the command help names the limit); a sheet metal body is refused (use\n`sheet.perforate`). The faces cut have no stable names yet."
```

**0.48.1**

```json
"Fill the closed profiles of a sketch with cells of one shape and cut them out of the bodies\n(vents, speaker grilles, weight-saving pockets), or with `mode: raised` stand them on the\nsketch plane as material (knurling, grip pads, standoffs). A profile's outer loop is the field to fill;\na loop inside it is a keep-out that no cell crosses. The cells are cut in one operation, up to\n1000 (the command help names the limit); a sheet metal body is refused (use\n`sheet.perforate`). The faces cut have no stable names yet."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
