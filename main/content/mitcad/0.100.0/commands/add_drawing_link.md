{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_drawing_link",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_drawing_link.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_drawing_link.json)

Leaders and offsets between a sheet's views \> \`add\_drawing\_link\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_drawing_link.json)

## Native command JSON Schema

Links what two views of a sheet show (mitcad#5816), one undo step (Add Linked Leader, Add Offset). A leader: a thin line from the second point to an arrowhead on the first, its text at the second, both ends following their views and drafted items whenever they move. An offset: drives the second point's view along the sheet's x or y so that the second point lies distance from the first (the distance there is now when left out), held after every later change; two offsets of a view along both axes hold it in place. Each point is a pick of a design view, a point of the drafting a model space view shows (a block reference's too), or a point of the sheet. Result: drawing, sheet, link (its id) and entry (as drawing\_links lists it). Its reference: model\_reference \{"command": "add\_drawing\_link"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_link" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` first ` | ` object ` | Yes | A leader's arrowhead; an offset's fixed point |  |
| ` second ` | ` object ` | Yes | A leader's other end; the point whose view an offset moves |  |
| ` sheet ` | ` integer ` | Yes | The sheet (from 0) both points are on | minimum: ` 0 ` |
| ` type ` | ` string ` | Yes | A linked leader or a driving offset | enum: ` ["leader", "offset"] ` |
| ` axis ` | ` string ` | No | An offset's axis on the sheet | enum: ` ["x", "y"] ` |
| ` distance ` | ` number ` | No | An offset's distance from the first point to the second along its axis, signed, in the first point's space: the drafting's unit on a model space view, model millimeters on a design view, paper millimeters on the sheet |  |
| ` text ` | ` string ` | No | A leader's text at its second end; an empty one takes it away |  |


### Structure: ` first `

- ` at ` — ` array ` of (` number `): A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` entity ` — ` string `: On a model space view: a drafted item of the model space by its handle, with point
- ` pick ` — ` object `: On a design view: a pick of its model, as the drawing\_pick query answers it (a center line's point along it too)
- ` point ` — ` array ` of (` number `): On a model space view: the item's point in the model space (the drawing's unit), with entity; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` view ` — ` integer `: The view the point is on; left out, a point of the sheet; minimum: ` 1 `

### Structure: ` second `

- ` at ` — ` array ` of (` number `): A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` entity ` — ` string `: On a model space view: a drafted item of the model space by its handle, with point
- ` pick ` — ` object `: On a design view: a pick of its model, as the drawing\_pick query answers it (a center line's point along it too)
- ` point ` — ` array ` of (` number `): On a model space view: the item's point in the model space (the drawing's unit), with entity; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` view ` — ` integer `: The view the point is on; left out, a point of the sheet; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_drawing_link",
    "drawing": "D1",
    "first": {
      "at": [
        120,
        140
      ],
      "view": 1
    },
    "second": {
      "entity": "2A",
      "point": [
        10,
        5
      ],
      "view": 2
    },
    "sheet": 0,
    "type": "leader"
  },
  {
    "axis": "x",
    "cmd": "add_drawing_link",
    "distance": 1000,
    "drawing": "D1",
    "first": {
      "entity": "2A",
      "point": [
        0,
        0
      ],
      "view": 2
    },
    "second": {
      "at": [
        120,
        140
      ],
      "view": 1
    },
    "sheet": 0,
    "type": "offset"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Links what two views of a sheet show (mitcad#5816), one undo step (Add Linked Leader, Add Offset). A leader: a thin line from the second point to an arrowhead on the first, its text at the second, both ends following their views and drafted items whenever they move. An offset: drives the second point's view along the sheet's x or y so that the second point lies distance from the first (the distance there is now when left out), held after every later change; two offsets of a view along both axes hold it in place. Each point is a pick of a design view, a point of the drafting a model space view shows (a block reference's too), or a point of the sheet. Result: drawing, sheet, link (its id) and entry (as drawing_links lists it). Its reference: model_reference {\"command\": \"add_drawing_link\"}.",
  "examples": [
    {
      "cmd": "add_drawing_link",
      "drawing": "D1",
      "first": {
        "at": [
          120,
          140
        ],
        "view": 1
      },
      "second": {
        "entity": "2A",
        "point": [
          10,
          5
        ],
        "view": 2
      },
      "sheet": 0,
      "type": "leader"
    },
    {
      "axis": "x",
      "cmd": "add_drawing_link",
      "distance": 1000,
      "drawing": "D1",
      "first": {
        "entity": "2A",
        "point": [
          0,
          0
        ],
        "view": 2
      },
      "second": {
        "at": [
          120,
          140
        ],
        "view": 1
      },
      "sheet": 0,
      "type": "offset"
    }
  ],
  "properties": {
    "axis": {
      "description": "An offset's axis on the sheet",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "add_drawing_link"
    },
    "distance": {
      "description": "An offset's distance from the first point to the second along its axis, signed, in the first point's space: the drafting's unit on a model space view, model millimeters on a design view, paper millimeters on the sheet",
      "type": "number"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "first": {
      "additionalProperties": false,
      "description": "A leader's arrowhead; an offset's fixed point",
      "properties": {
        "at": {
          "description": "A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "entity": {
          "description": "On a model space view: a drafted item of the model space by its handle, with point",
          "type": "string"
        },
        "pick": {
          "description": "On a design view: a pick of its model, as the drawing_pick query answers it (a center line's point along it too)",
          "type": "object"
        },
        "point": {
          "description": "On a model space view: the item's point in the model space (the drawing's unit), with entity",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "view": {
          "description": "The view the point is on; left out, a point of the sheet",
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "second": {
      "additionalProperties": false,
      "description": "A leader's other end; the point whose view an offset moves",
      "properties": {
        "at": {
          "description": "A click on the view (sheet millimeters): the pick nearest it on a design view, the drafting's snap point on a model space view; without view, the point of the sheet",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "entity": {
          "description": "On a model space view: a drafted item of the model space by its handle, with point",
          "type": "string"
        },
        "pick": {
          "description": "On a design view: a pick of its model, as the drawing_pick query answers it (a center line's point along it too)",
          "type": "object"
        },
        "point": {
          "description": "On a model space view: the item's point in the model space (the drawing's unit), with entity",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "view": {
          "description": "The view the point is on; left out, a point of the sheet",
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "sheet": {
      "description": "The sheet (from 0) both points are on",
      "minimum": 0,
      "type": "integer"
    },
    "text": {
      "description": "A leader's text at its second end; an empty one takes it away",
      "type": "string"
    },
    "type": {
      "description": "A linked leader or a driving offset",
      "enum": [
        "leader",
        "offset"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet",
    "type",
    "first",
    "second"
  ],
  "title": "add_drawing_link",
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

### `add_drawing_link`

```json
{"cmd": "add_drawing_link", "drawing": "D1", "sheet": 0, "type": "leader",
 "first": {"view": 1, "at": [120, 140]},
 "second": {"view": 2, "entity": "2A", "point": [10, 5]}, "text": "V1"}
{"cmd": "add_drawing_link", "drawing": "D1", "sheet": 0, "type": "offset",
 "first": {"view": 2, "entity": "2A", "point": [0, 0]},
 "second": {"view": 1, "at": [120, 140]}, "axis": "x", "distance": 1000}
```

- `type`: `leader` or `offset`; `first` and `second` the two points as
  above, on views of `sheet`.
- A leader: `text` (optional), no `axis` or `distance`.
- An offset: `axis` (`x` or `y`) and `distance`; left out, the distance
  there is now (a view dropped in place and then held there). Its
  second point is on the view it moves, not on the first point's view.
- Refused in words: an offset of a view kept in line with its parent
  along that axis (a projected view beside or above it: hold it along
  the other axis or turn its alignment off), one held along that axis
  by another offset already, an offset whose first point would move
  with the view it moves (the view itself, a view from it, or one held
  to it), a point that is not found (nothing to hold on to near a
  click, an item gone, a point outside the view's window).
- One undo step, `Add Linked Leader` or `Add Offset`; the view moved by
  the offset with it. Answer: `drawing`, `sheet`, `link` (its id, the
  drawing's own, apart from its annotations' and views') and `entry` (as
  `drawing_links` lists it).


### Leaders and offsets between a sheet's views > `edit_drawing_link`

`first`, `second` (picked again), a leader's `text` (an empty one takes
it away), an offset's `axis` and `distance`; at least one. The view
moves to hold the offset as edited. One undo step, `Edit Linked Leader`
or `Edit Offset`. Refused as `add_drawing_link` is, and for an axis or a
distance of a leader, a text of an offset.

### Leaders and offsets between a sheet's views > `drawing_link_distance` query

An offset's distance as the space it is measured in writes it, and one
typed as it is read there: of an offset of the drawing
(`link`: the distance it holds), or of one to be made (`first`, `second`
and `axis` as `add_drawing_link` takes them: the distance there is now).
Changes nothing. Answer:

- `distance`: in the offset's own measure, as the commands take it (the
  drafting's unit from a plan, the model's millimetres from a design view,
  paper millimetres from the sheet);

- `shown`: written so that it can be typed again: from a plan in the
  drawing's drafting unit and length format (`12'-6"`), from a design view
  in the design's length unit and Length Display, from the sheet as
  decimals of the drawing's Paper Units, else the sheet's Units, else the
  design's;

- `unit`: the unit a plain number is typed in there (`inches`,
  `millimeters`, …);

- `typed`, with `text`: the distance typed, in the same measure as
  `distance`; `null` for a text that is no length. Read as the drafting
  commands read a length: a number or a fraction in that unit, or feet and
  inches in any (`12'6"`, `1'-6 1/2"`, `6"`), signed.
