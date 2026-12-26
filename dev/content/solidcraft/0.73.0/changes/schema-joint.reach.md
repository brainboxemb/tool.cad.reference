{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.reach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.reach.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.reach.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ReachScopeName ` | **Not present** | `` {"description": "`joint.reach`'s `scope`: which joints of the occurrence's chain may move.", "enum": ["chain", "subassembly", "joint"], "type": "string"} `` |
| ` /properties/frame_checks ` | See value pair 2 | See value pair 2 |
| ` /properties/scope ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/frame_checks `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "With contact sets on, a frame of a drag: the most positions the step's contact drives sample\nalong the way, all of them together; the check where each drive starts and closing in on a\ncontact found come on top. Where they would sample more, it stops at the last position checked\nclear, once a drive has one past where it started (`stopped_by_budget` {budget: `frame`}), and\nthe next frame goes on from there. Default: no limit.",
  "format": "uint64",
  "minimum": 1,
  "type": [
    "integer",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/scope `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ReachScopeName"
    },
    {
      "type": "null"
    }
  ],
  "description": "Which joints of its chain may move: `chain` (every one, the default), `subassembly` (only\nthose with both ends inside the subassembly that places it; at the top of the assembly,\nthe whole chain) or `joint` (only its own: the nearest one up its chain that moves). With\n`joints`, only those given of these."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BudgetStop ` | See value pair 1 | See value pair 1 |
| ` /properties/stopped_by_budget ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/BudgetStop `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Where a contact check's budget stopped a drive (`stop_at_budget`).",
  "properties": {
    "budget": {
      "description": "Which budget ran out: `samples`, `work` or `intersections`; or `frame`, a reach's `frame_checks`.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fraction": {
      "description": "How far from the start to the asked-for values the drive got (0 to 1).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "budget",
    "fraction"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /properties/stopped_by_budget `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/BudgetStop"
    },
    {
      "type": "null"
    }
  ],
  "description": "With contact sets on: the contact check's budget that stopped this step short (a far point\nin one step needs more checks than one drive may make); it goes as far as the checks allow\nand the next reach goes on from there. Left out when none did."
}
```

Native metadata comparison only; runtime compatibility is not verified.
