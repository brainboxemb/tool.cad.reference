{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.clean_up",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.clean_up.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.clean_up.json)

Sketch repair for imported outlines

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.clean_up.json)

## Native command JSON Schema

Clean Up: Remove Duplicates, Join Open Ends (tolerance, bridge only when given), Merge Regions (merge\_regions) and Fit to Lines and Arcs (fit, with fit\_tolerance, max\_angle, keep\_originals), then Check Sketch (v\_carve), as one undo step. Result: changed, repair \{before, after, duplicates, joined, merged, fitted, problems, kinds, unresolved, tolerated, tolerance, bridge\}. Its reference: model\_reference \{"command": "sketch.clean\_up"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.clean_up" ` | Yes |  |  |
| ` bridge ` | ` number ` | No | Wider gaps up to this are closed with lines, mm; none when left out |  |
| ` curves ` | ` array ` of (` string `) | No | Only these curves (c\<n\>); all the sketch's own profile curves when left out |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` fit ` | ` boolean ` | No | Fit splines and polylines to lines and arcs | default: ` false ` |
| ` fit_tolerance ` | ` number ` | No | Fit to Lines and Arcs' tolerance, mm; default 0.01 |  |
| ` keep_originals ` | ` boolean ` | No | Keep the fitted curves as construction geometry | default: ` false ` |
| ` max_angle ` | ` number ` | No | Fit to Lines and Arcs' corner angle, degrees; default 30 |  |
| ` merge_regions ` | ` boolean ` | No | Weld overlapping closed outlines | default: ` false ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` tolerance ` | ` number ` | No | Join Open Ends' tolerance, mm; default 0.05 |  |
| ` v_carve ` | ` boolean ` | No | Check as V-Carve takes the outlines | default: ` false ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.clean_up",
    "sketch": "F1"
  },
  {
    "cmd": "sketch.clean_up",
    "fit": true,
    "merge_regions": true,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Clean Up: Remove Duplicates, Join Open Ends (tolerance, bridge only when given), Merge Regions (merge_regions) and Fit to Lines and Arcs (fit, with fit_tolerance, max_angle, keep_originals), then Check Sketch (v_carve), as one undo step. Result: changed, repair {before, after, duplicates, joined, merged, fitted, problems, kinds, unresolved, tolerated, tolerance, bridge}. Its reference: model_reference {\"command\": \"sketch.clean_up\"}.",
  "examples": [
    {
      "cmd": "sketch.clean_up",
      "sketch": "F1"
    },
    {
      "cmd": "sketch.clean_up",
      "fit": true,
      "merge_regions": true,
      "sketch": "F1"
    }
  ],
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
    }
  ],
  "properties": {
    "bridge": {
      "description": "Wider gaps up to this are closed with lines, mm; none when left out",
      "type": "number"
    },
    "cmd": {
      "const": "sketch.clean_up"
    },
    "curves": {
      "description": "Only these curves (c<n>); all the sketch's own profile curves when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "fit": {
      "default": false,
      "description": "Fit splines and polylines to lines and arcs",
      "type": "boolean"
    },
    "fit_tolerance": {
      "description": "Fit to Lines and Arcs' tolerance, mm; default 0.01",
      "type": "number"
    },
    "keep_originals": {
      "default": false,
      "description": "Keep the fitted curves as construction geometry",
      "type": "boolean"
    },
    "max_angle": {
      "description": "Fit to Lines and Arcs' corner angle, degrees; default 30",
      "type": "number"
    },
    "merge_regions": {
      "default": false,
      "description": "Weld overlapping closed outlines",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tolerance": {
      "description": "Join Open Ends' tolerance, mm; default 0.05",
      "type": "number"
    },
    "v_carve": {
      "default": false,
      "description": "Check as V-Carve takes the outlines",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.clean_up",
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

Sketch repair for imported outlines

| Command | Fields | What it does |
|---|---|---|
| `sketch.clean_up` | `curves`, `tolerance`, `bridge`, `merge_regions` (default false), `fit` (default false), `fit_tolerance`, `max_angle`, `keep_originals`, `v_carve` | Remove Duplicates, Join Open Ends, Merge Regions (with `merge_regions`), Fit to Lines and Arcs (with `fit`), then Check Sketch, as one undo step |

## Sketch repair for imported outlines

```json
{"cmd": "sketch.clean_up", "sketch": "F1", "tolerance": 0.05, "merge_regions": true}
```

**What a joined point keeps.** Two points the repairs make one keep what
named either, as a `coincident` that merges two ends does: constraints,
dimensions, text frames and a circular pattern's centre name the kept
point, which is fixed when either was; a `symmetric` pair that becomes one
point becomes a `coincident` on its axis. A point of a pattern's originals
or copies, of a block instance or of an offset of a spline or an ellipse
is the one kept; where both are such points, Join Open Ends holds them
together with a `coincident` instead, and Remove Duplicates leaves the
curve.

**Answers.** Every repair is worked out on a copy first: when it would
change nothing the design stays as it is, with no undo step, and the
answer has `changed` false and `made` `[]`. Otherwise it is one undo step
(`Join Open Ends in Sketch1`, `Close with a Line in …`, `Remove
Duplicates in …`, `Merge Regions in …`, `Fit to Lines and Arcs in …`,
`Check Sketch in …`, `Clean Up in …`) with the editing commands' fields
and `changed` true. `repair` holds what it did:

- `sketch.clean_up`: `before`, `after`, `duplicates`, `joined` (Join Open
  Ends' `repair`), `merged` and `fitted` (null when not run), and Check
  Sketch's `problems`, `kinds`, `unresolved`, `tolerated`.
