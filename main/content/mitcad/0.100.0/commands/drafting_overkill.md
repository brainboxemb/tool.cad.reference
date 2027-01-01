{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_overkill",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_overkill.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_overkill.json)

2D drafting \> Purge, audit and overkill \> \`drafting\_overkill\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_overkill.json)

## Native command JSON Schema

Removes duplicates among entities of a drawing's model space, or with sheet a sheet's paper space, as one undo step: entities agreeing within tolerance and in their properties (those ignored aside), the first in draw order staying; collinear lines and arcs of one circle within another erased, overlapping ones combined (overlaps), meeting ones too (end\_to\_end). Bound entities stay. Result: drawing, duplicates, combined, changed, message. Its reference: model\_reference \{"command": "drafting\_overkill"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_overkill" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` end_to_end ` | ` boolean ` | No | Whether lines and arcs meeting end to end are combined; left out, false |  |
| ` handles ` | ` array ` of (` string `) | No | The entities to compare; left out, every entity of the space |  |
| ` ignore ` | ` array ` of (` enum `) | No | Properties left out of the comparison |  |
| ` overlaps ` | ` boolean ` | No | Whether partly overlapping lines and arcs are combined; left out, true |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` tolerance ` | ` number ` | No | How far numbers may be apart and agree, in the space's unit; left out, 0.000001 | minimum: ` 0 ` |


### Structure: ` handles `

- ` Array item ` — ` string `

### Structure: ` ignore `

- ` Array item ` — ` enum `: enum: ` ["color", "layer", "linetype", "linetype_scale", "lineweight", "transparency", "plot_style"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_overkill",
    "drawing": "D1"
  },
  {
    "cmd": "drafting_overkill",
    "drawing": "D1",
    "end_to_end": true,
    "handles": [
      "2A",
      "2B"
    ],
    "ignore": [
      "layer"
    ],
    "sheet": 0,
    "tolerance": 0.01
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes duplicates among entities of a drawing's model space, or with sheet a sheet's paper space, as one undo step: entities agreeing within tolerance and in their properties (those ignored aside), the first in draw order staying; collinear lines and arcs of one circle within another erased, overlapping ones combined (overlaps), meeting ones too (end_to_end). Bound entities stay. Result: drawing, duplicates, combined, changed, message. Its reference: model_reference {\"command\": \"drafting_overkill\"}.",
  "examples": [
    {
      "cmd": "drafting_overkill",
      "drawing": "D1"
    },
    {
      "cmd": "drafting_overkill",
      "drawing": "D1",
      "end_to_end": true,
      "handles": [
        "2A",
        "2B"
      ],
      "ignore": [
        "layer"
      ],
      "sheet": 0,
      "tolerance": 0.01
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_overkill"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "end_to_end": {
      "description": "Whether lines and arcs meeting end to end are combined; left out, false",
      "type": "boolean"
    },
    "handles": {
      "description": "The entities to compare; left out, every entity of the space",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "ignore": {
      "description": "Properties left out of the comparison",
      "items": {
        "enum": [
          "color",
          "layer",
          "linetype",
          "linetype_scale",
          "lineweight",
          "transparency",
          "plot_style"
        ]
      },
      "type": "array"
    },
    "overlaps": {
      "description": "Whether partly overlapping lines and arcs are combined; left out, true",
      "type": "boolean"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "tolerance": {
      "description": "How far numbers may be apart and agree, in the space's unit; left out, 0.000001",
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_overkill",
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

#### `drafting_overkill`

```json
{"cmd": "drafting_overkill", "drawing": "D1", "sheet": 0, "handles": ["2A", "2B"],
 "tolerance": 0.01, "ignore": ["layer"], "end_to_end": true}
```

- Compares the entities given (`handles`; every entity of the space when
  left out; `sheet` from 0 for a sheet's paper space, else the model
  space):
  - duplicates, of one kind and agreeing within `tolerance` (0.000001
    when left out; a negative one is refused) and in their properties
    (`ignore`: `color`, `layer`, `linetype`, `linetype_scale`,
    `lineweight`, `transparency`, `plot_style`), a line drawn the other
    way round too: the first in draw order stays;
  - collinear lines and arcs of one circle: one within another is erased;
    partly overlapping ones are combined (`overlaps`, true when left
    out), and ones meeting end to end too (`end_to_end`, false when left
    out); the longest is made to reach over the others; arcs closing the
    circle become a circle.
- An entity bound to others (a hatch's boundary, a dimension's measured
  entity, an entity under a constraint) is never erased or changed: of
  two duplicates it stays.
- Answer: `drawing`, `duplicates`, `combined` (erased), `changed`
  (grown), `message`. Undo label `Overkill in the model space of
  Drawing1`.

On the command line: **Purge** asks `Unused entries to purge` (All,
Layers, Line Types, Text Styles, Dimension Styles, Blocks, Multiline
Styles, Multileader Styles, Table Styles, Groups, Zero-Length Geometry,
Empty Texts; All by Enter, the named kinds), then for table entries
`Names to purge (* for all)`, several separated by commas; the report:
`Purged` and a row per kind. **Audit** asks `Fix the defects found?`
(No by Enter: the check alone); the report: `Defects found` and a row
per defect found, `1 found`, `1 fixed`. **Overkill** asks `Select
entities to remove duplicates from`, then `Press Enter to remove the
duplicates, or change a setting` (Tolerance, Ignore, Overlaps, End to
End; Ignore lists the properties ignored and switches the one picked);
the report: `Entities erased`, `Duplicates`, `Overlaps combined`. Purge
keeps the layers the sheets' model space views freeze
(`CommandLine::set_used_outside`).

Code: `core/drafting/src/purge.rs`, `core/drafting/src/audit.rs`,
`core/drafting/src/overkill.rs`, `core/drafting/src/command/cleanup_cmds.rs`,
`core/model-api/src/drafting_purge.rs`,
`core/mcp/src/schemas/drafting_purge.rs`. Tests:
`core/drafting/src/purge/tests.rs`, `core/drafting/src/audit/tests.rs`,
`core/drafting/src/overkill/tests.rs`,
`core/drafting/src/command/cleanup_cmds/tests.rs`,
`core/model-tests/api/src/drafting_purge_4757_tests.rs`.
