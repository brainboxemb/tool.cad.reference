{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_region_boolean",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_region_boolean.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_region_boolean.json)

2D drafting \> Drafting regions \> \`drafting\_region\_boolean\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_region_boolean.json)

## Native command JSON Schema

Unites, subtracts or intersects regions (mitcad#5218), one undo step, also regions that touch or overlap along edges: the result goes into the first region of handles (its handle and properties), the others are erased. union and intersect take two regions or more; subtract takes the regions to subtract from in handles and those to take away in subtract. Another entity, a region whose shape MitCad cannot read and an empty result are refused, nothing changed. Result: drawing, handle (the result), area. Its reference: model\_reference \{"command": "drafting\_region\_boolean"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_region_boolean" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | The regions to unite or intersect, or to subtract from, by their handles | minItems: ` 1 ` |
| ` operation ` | ` string ` | Yes | The boolean | enum: ` ["union", "subtract", "intersect"] ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` subtract ` | ` array ` of (` string `) | No | subtract's regions to take away, by their handles |  |


### Structure: ` handles `

- ` Array item ` — ` string `

### Structure: ` subtract `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_region_boolean",
    "drawing": "D1",
    "handles": [
      "2A",
      "2B"
    ],
    "operation": "union"
  },
  {
    "cmd": "drafting_region_boolean",
    "drawing": "D1",
    "handles": [
      "2A"
    ],
    "operation": "subtract",
    "subtract": [
      "2B"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Unites, subtracts or intersects regions (mitcad#5218), one undo step, also regions that touch or overlap along edges: the result goes into the first region of handles (its handle and properties), the others are erased. union and intersect take two regions or more; subtract takes the regions to subtract from in handles and those to take away in subtract. Another entity, a region whose shape MitCad cannot read and an empty result are refused, nothing changed. Result: drawing, handle (the result), area. Its reference: model_reference {\"command\": \"drafting_region_boolean\"}.",
  "examples": [
    {
      "cmd": "drafting_region_boolean",
      "drawing": "D1",
      "handles": [
        "2A",
        "2B"
      ],
      "operation": "union"
    },
    {
      "cmd": "drafting_region_boolean",
      "drawing": "D1",
      "handles": [
        "2A"
      ],
      "operation": "subtract",
      "subtract": [
        "2B"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_region_boolean"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "The regions to unite or intersect, or to subtract from, by their handles",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "operation": {
      "description": "The boolean",
      "enum": [
        "union",
        "subtract",
        "intersect"
      ],
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "subtract": {
      "description": "subtract's regions to take away, by their handles",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "operation",
    "handles"
  ],
  "title": "drafting_region_boolean",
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

#### `drafting_region_boolean`

```json
{"cmd": "drafting_region_boolean", "drawing": "D1", "operation": "subtract",
 "handles": ["2A"], "subtract": ["2B"]}
```

`union` (two regions or more in `handles`), `intersect` (likewise) or
`subtract` (`handles` the regions to subtract from, `subtract` those to
take away). The regions' curves are cut where they meet into a graph of
pieces (the hatch boundary's, pieces lying on each other made one); each
half piece is told whether the result lies on its left (a region's own
edge by its direction, any other piece by whether its middle lies in the
region), and the half pieces with the result on their left only make
the result's loops, pieces of one curve joined again. Regions touching
or overlapping along edges combine so. The result goes into the first
region of `handles` (its handle, properties and place in the draw
order); the others are erased. One undo step (`Subtract in Drawing1`).
Refused in words, nothing changed: another entity (`Only regions can be
combined.`), a region whose body was not read, an empty result (`The
regions have no area in common: nothing is left.`, `Nothing is left: the
regions taken away cover the regions to subtract from.`). Answer:
`drawing`, `handle`, `area`.

**On the command line** (`drafting_command_line`): **Boundary**
(`boundary`, `BO`) asks `Pick an internal point` with the options
`Object type` (`Polyline`, `Region`) and `Islands` (`Island detection`:
`Detect`, `Ignore`), a point each run's objects, Enter ends, the note
`Boundary made 2 regions.`; **Region** (`region`, `REG`) asks `Select
objects`, the note `2 regions made. 1 object forms no closed loop.`;
**Union** (`union`, `UNI`) and **Intersect** (`intersect`, `IN`) ask
`Select regions`; **Subtract** (`subtract`, `SU`) asks `Select regions
to subtract from`, then `Select regions to subtract`. Explode takes
regions; Area's Object asks `Select a circle, an ellipse, a polyline, a
spline, a hatch or a region`. Steps in `app/COMMANDS.md` ("Drafting
regions").

Code: `core/drafting/src/region.rs` (loops, Region, Boundary, the
booleans), `core/drafting/src/region/sat.rs` (the body read and
written), `core/drafting/src/kinds.rs` (`Region`),
`core/drafting/src/command/region_cmds.rs`,
`core/drafting/src/command/modify/explode.rs`,
`core/drafting/src/inquiry.rs`, `core/drafting/src/dxf/read.rs`
(`ACDSDATA`), `core/drafting/src/dxf/write/entities.rs`,
`core/drafting/src/dxf/write/data_storage.rs` (the `ACDSDATA` section
written), `core/drafting/src/dxf/write/versions.rs`,
`core/model-api/src/drafting_region.rs`,
`core/mcp/src/schemas/drafting_region.rs`. Tests:
`core/drafting/src/region/tests.rs`,
`core/model-tests/api/src/drafting_region_5218_tests.rs`.
