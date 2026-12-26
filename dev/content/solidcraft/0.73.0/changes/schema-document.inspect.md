{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "document.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-document.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/history ` | See value pair 1 | See value pair 1 |
| ` /properties/limit ` | **Not present** | `` {"default": null, "description": "At most this many entries in `bodies` and in `timeline`. Default: all.", "format": "uint", "minimum": 1, "type": ["integer", "null"]} `` |
| ` /properties/offset ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /properties/history `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "Also name the undo and redo steps, as `undo_history` and `redo_history`: what `edit.undo`\nand `edit.redo` would take next, the next one first, without undoing anything. Only the\nsteps of the part they act on are listed (the open drawing's, else the model's), while\n`undo` and `redo` count all parts. In a sketch opened and not yet changed, `edit.undo`\ncloses the sketch instead of taking the first label. Default: false (only how many\nthere are).",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/offset `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "Skip this many entries first in `bodies` and in `timeline` (default 0). With `limit` or\n`offset`, the reply adds totals and truncation flags for the included lists.",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DocumentParam/properties/display_value ` | **Not present** | `` {"description": "Its value in its own unit, as the Parameters window shows it; `null` when it doesn't evaluate.", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/DocumentParam/properties/value/description ` | `` "What the expression comes to; `null` when it doesn't evaluate." `` | `` "What the expression comes to, in mm for a length and degrees for an angle; `null` when\nit doesn't evaluate." `` |
| ` /$defs/DocumentParam/required ` | ` ["name", "expression", "unit", "value", "model", "comment", "error"] ` | ` ["name", "expression", "unit", "value", "display_value", "model", "comment", "error"] ` |
| ` /$defs/FeatureNotice ` | See value pair 4 | See value pair 4 |
| ` /$defs/HistoryStep ` | See value pair 5 | See value pair 5 |
| ` /$defs/NoticeAction ` | See value pair 6 | See value pair 6 |
| ` /$defs/TimelineEntry/properties/ms/description ` | `` "How long it took to evaluate (ms); `null` when it has no result." `` | `` "How long it took to evaluate (ms); `null` when it has no result, or the design was opened\nfrom a file that keeps no times (all but a model cache too large to hold every state) and\nthe feature was not evaluated since." `` |
| ` /$defs/TimelineEntry/properties/notice ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FeatureNotice"}, {"type": "null"}], "description": "A notice when a join kept touching bodies separate, with the edit to make one body."} ` |
| ` /$defs/TimelineSummary/properties/notice ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FeatureNotice"}, {"type": "null"}], "description": "A notice when a join kept touching bodies separate, with the edit to make one body."} ` |
| ` /properties/bodies_total ` | **Not present** | `` {"description": "Total bodies in the design; present only when `limit` or `offset` is given and `bodies` is\nincluded.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/bodies_truncated ` | **Not present** | `` {"description": "Whether more bodies follow this page; present only when `limit` or `offset` is given and\n`bodies` is included.", "type": ["boolean", "null"]} `` |
| ` /properties/offset ` | **Not present** | `` {"description": "Starting index applied to `bodies` and `timeline`; present only when `limit` or `offset`\nis given and at least one of those lists is included.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/redo_history ` | **Not present** | `` {"description": "With `history`: the redo steps `edit.redo` would take, the next one first. Left out\notherwise, and when there are none.", "items": {"$ref": "#/$defs/HistoryStep"}, "type": "array"} `` |
| ` /properties/timeline_total ` | **Not present** | `` {"description": "Total features in the timeline; present only when `limit` or `offset` is given and\n`timeline` is included.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/timeline_truncated ` | **Not present** | `` {"description": "Whether more timeline features follow this page; present only when `limit` or `offset` is\ngiven and `timeline` is included.", "type": ["boolean", "null"]} `` |
| ` /properties/truncated ` | **Not present** | `` {"description": "Whether either `bodies` or `timeline` has more entries after this page; present only when\n`limit` or `offset` is given and at least one of those lists is included.", "type": ["boolean", "null"]} `` |
| ` /properties/undo_history ` | **Not present** | `` {"description": "With `history`: the undo steps `edit.undo` would take, the next one first. Left out\notherwise, and when there are none.", "items": {"$ref": "#/$defs/HistoryStep"}, "type": "array"} `` |

#### Value pair 4: ` /$defs/FeatureNotice `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Something a feature's result tells the user without stopping them, with an action to take.",
  "properties": {
    "action": {
      "$ref": "#/$defs/NoticeAction",
      "description": "The command that changes the feature as the notice offers."
    },
    "contact": {
      "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "message": {
      "description": "The text to show.",
      "type": "string"
    }
  },
  "required": [
    "message",
    "contact",
    "action"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/HistoryStep `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One undo or redo step in `document.inspect`'s `history`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "label": {
      "description": "The step's label, as `edit.undo` answers it in `undone` (`Update Links`).",
      "type": "string"
    },
    "steps": {
      "description": "How many commands the step takes back at once: 1, or more for a step that grouped several.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "label",
    "steps"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/NoticeAction `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A command a notice offers to run.",
  "properties": {
    "command": {
      "description": "The command's id.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "label": {
      "description": "The action's label.",
      "type": "string"
    },
    "params": {
      "description": "Its parameters."
    }
  },
  "required": [
    "label",
    "command",
    "params"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
