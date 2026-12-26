{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.interference.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.interference.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ExcludedPair ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/against/description ` | See value pair 3 | See value pair 3 |
| ` /properties/exclude_pairs/description ` | See value pair 4 | See value pair 4 |
| ` /properties/exclude_pairs/items/$ref ` | **Not present** | ` "#/$defs/ExcludedPair" ` |
| ` /properties/exclude_pairs/items/items ` | ` {"$ref": "#/$defs/PartRef"} ` | **Not present** |
| ` /properties/exclude_pairs/items/maxItems ` | ` 2 ` | **Not present** |
| ` /properties/exclude_pairs/items/minItems ` | ` 2 ` | **Not present** |
| ` /properties/exclude_pairs/items/type ` | ` "array" ` | **Not present** |
| ` /properties/limit ` | See value pair 10 | See value pair 10 |
| ` /properties/thread_from_drill ` | See value pair 11 | See value pair 11 |

#### Value pair 1: ` /$defs/ExcludedPair `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "[a, b]: a pair left out; [a, b, reason]: an overlap declared intended, with why.",
  "maxItems": 3,
  "minItems": 2,
  "prefixItems": [
    {
      "$ref": "#/$defs/PartRef"
    },
    {
      "$ref": "#/$defs/PartRef"
    },
    {
      "minLength": 1,
      "type": "string"
    }
  ],
  "type": "array"
}
```

#### Value pair 2: ` /description `

**0.61.0**

```json
"Find the pairs of solid bodies that share volume, in world placement, and how much. Pairs are\nruled out by their boxes, then by their meshes; the pairs left are intersected exactly,\nslowest first, within `budget_s`. Mesh bodies aren't intersected: each is listed in\n`unchecked`."
```

**0.73.0**

```json
"Find the pairs of solid bodies that share volume, in world placement, and how much. Pairs are\nruled out by their boxes and certified contact. The solid pairs left are intersected exactly,\nslowest first, within `budget_s`. Mesh bodies aren't intersected: each is listed in\n`unchecked`."
```

#### Value pair 3: ` /properties/against/description `

**0.61.0**

```json
"Only pairs with one body in `bodies` and the other here, as in `inspect.clearance`. A\nname that is no body is refused. Default (or `null`): every pair of `bodies`."
```

**0.73.0**

```json
"Only pairs with one body in `bodies` and the other here, as in `inspect.clearance`. A\nname that is no body is refused. `\"*\"`: every body, so `bodies` are checked against the\nrest of the design (a step's delta hints this for the bodies it made or moved). Default\n(or `null`): every pair of `bodies`."
```

#### Value pair 4: ` /properties/exclude_pairs/description `

**0.61.0**

```json
"Pairs left out, such as a pin in its hole: `[a, b]`, each side a body's world name or an\noccurrence's id or name, matching every body under it. Default: none."
```

**0.73.0**

```json
"Pairs left out, such as a pin in its hole: `[a, b]`, each side a body's world name or an\noccurrence's id or name, matching every body under it. `[a, b, reason]` also declares the\noverlap intended for the rest of the session: later checks call it `intended: declared\n(reason)` and a step's `delta` leaves it out. Default: none."
```

#### Value pair 10: ` /properties/limit `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "List only the largest this many overlaps in `interferences`, by volume, largest first (0: none\nlisted, for the totals alone). `count` still counts them all, and `total_volume_mm3` and\n`omitted` say what the list leaves out. Default (or `null`): all of them, as before.",
  "format": "uint64",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

#### Value pair 11: ` /properties/thread_from_drill `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "True reads a threaded part of the library in a plain hole of another body as a thread\nengagement when a bore on the screw's axis, over its threaded stretch, is between the\nthread's minor diameter and its tap drill (0.1 mm over), no thread is declared on that axis\nin the body, and the volume the two share is no more than the thread's ring holds over the\nlength bore and thread overlap: a tapped hole drawn as a drilled one. Such a pair is listed\nin `assumed_thread_engagements` (an assumption, to be checked) instead of `interferences`.\nA hole smaller than the minor diameter, or any volume the ring does not explain (a head\nsunk into the body, a hole too short), stays an interference. Default false: the reply is\nas without it.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AssumedThreadEngagement ` | See value pair 1 | See value pair 1 |
| ` /$defs/PlacedOverlap/properties/intent ` | See value pair 2 | See value pair 2 |
| ` /$defs/PlacedOverlap/required ` | ` ["a", "b", "volume_mm3", "area_mm2", "bbox", "center", "a_part", "b_part"] ` | ` ["a", "b", "volume_mm3", "area_mm2", "bbox", "center", "a_part", "b_part", "intent"] ` |
| ` /$defs/ThreadHandMismatch ` | See value pair 4 | See value pair 4 |
| ` /properties/assumed_thread_engagements ` | See value pair 5 | See value pair 5 |
| ` /properties/count/description ` | `` "How many: 0 isn't \"no overlap\" while `unchecked` lists pairs." `` | `` "How many. Check `pairs_below_threshold` and `unchecked` even when this is zero. All of them,\nwhatever `limit` lists." `` |
| ` /properties/interferences/description ` | ` "The pairs that share volume, with the volume, its surface area, its box and its centre." ` | ` "The pairs above the volume threshold, with the volume, its surface area, its box and its centre." ` |
| ` /properties/note ` | **Not present** | `` {"description": "Why nothing was compared, when the call's parameters make no pair of solid bodies (one body\nin `bodies` and no `against`, or nothing for `against`). Absent otherwise.", "type": ["string", "null"]} `` |
| ` /properties/omitted ` | **Not present** | `` {"description": "With `limit`: how many of the `count` overlaps `interferences` leaves out (the smaller\nones). Absent without `limit`.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/pairs_below_threshold ` | See value pair 10 | See value pair 10 |
| ` /properties/pairs_cleared/description ` | ` "Of those, the pairs cleared by their meshes, without a boolean." ` | ` "Of those, the pairs cleared by their exact boxes or exact contact test, without a boolean." ` |
| ` /properties/thread_hand_mismatches ` | See value pair 12 | See value pair 12 |
| ` /properties/total_volume_mm3 ` | **Not present** | `` {"description": "With `limit`: the volume all `count` overlaps share together (mm³). Absent without `limit`.", "format": "double", "type": ["number", "null"]} `` |
| ` /required ` | See value pair 14 | See value pair 14 |

#### Value pair 1: ` /$defs/AssumedThreadEngagement `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A threaded part in a plain hole no thread is declared on, read as tapped because the hole is\nthe tap-drill diameter of the screw's thread: a guess (`thread_from_drill`), not a thread\nthe design records. Shared with `inspect.interference`.",
  "properties": {
    "a": {
      "description": "The body with the external thread (the screw).",
      "type": "string"
    },
    "assumed_thread": {
      "description": "The thread the hole is taken to be tapped to: the screw's designation (`M6`).",
      "type": "string"
    },
    "assumption": {
      "description": "Says this is an assumption: no thread is declared on `b` here, and gives the hole read and\nthe range of diameters the thread's drill allows.",
      "type": "string"
    },
    "b": {
      "description": "The body with the plain hole.",
      "type": "string"
    },
    "engagement_length_mm": {
      "description": "How far the bore and the screw's threaded stretch overlap along the axis (mm).",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hole_diameter_mm": {
      "description": "The diameter of the hole as read from its cylindrical face (mm).",
      "format": "double",
      "type": "number"
    },
    "volume_mm3": {
      "description": "The volume the two share (mm³): at most the thread's ring over `engagement_length_mm`.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "a",
    "b",
    "assumed_thread",
    "hole_diameter_mm",
    "engagement_length_mm",
    "volume_mm3",
    "assumption"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/PlacedOverlap/properties/intent `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`unintended`, or `intended: ` and why: `declared (reason)` (`exclude_pairs` with a\nreason), `combined by <feature>` (a Combine takes both bodies) or `thread engagement (M6)`.\nAn unintended overlap is a mistake to fix: move, resize or combine the bodies.",
  "type": "string"
}
```

#### Value pair 4: ` /$defs/ThreadHandMismatch `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A threaded part on the axis of a tapped hole of its size and pitch but of the other hand,\nsuch as a right-hand screw in a hole of a mirrored body (a body mirror makes a right-hand\nthread left-hand). Still a collision: it stays in the findings, `ignore_thread_engagement`\nor not. Shared by `inspect.clearance` and `inspect.interference`.",
  "properties": {
    "a": {
      "description": "The body with the external thread (the screw).",
      "type": "string"
    },
    "b": {
      "description": "The body with the internal thread (the tapped hole).",
      "type": "string"
    },
    "designation": {
      "description": "The thread's designation, as the screw records it (`M6`).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hole_hand": {
      "description": "The tapped hole's hand: `right`, `left` or `both`.",
      "type": "string"
    },
    "overlap_length_mm": {
      "description": "How far the two threaded stretches overlap along their common axis (mm).",
      "format": "double",
      "type": "number"
    },
    "screw_hand": {
      "description": "The screw's hand: `right`, `left` or `both`.",
      "type": "string"
    }
  },
  "required": [
    "a",
    "b",
    "designation",
    "screw_hand",
    "hole_hand",
    "overlap_length_mm"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/assumed_thread_engagements `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "With `thread_from_drill`: the pairs left out of `interferences` that are a threaded part in\na plain hole at the tap-drill diameter of its thread, with no thread declared on the hole.\nEach says it is an assumption. Absent when there are none.",
  "items": {
    "$ref": "#/$defs/AssumedThreadEngagement"
  },
  "type": "array"
}
```

#### Value pair 10: ` /properties/pairs_below_threshold `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Pairs with a measured positive volume at or below 1e-9 × max(size, 1 mm)³, excluded from\n`count`. Size is the first body's bounding box diagonal. For envelopes the smaller size\napplies and such pairs are listed in `unchecked` instead.",
  "format": "uint",
  "minimum": 0,
  "type": "integer"
}
```

#### Value pair 12: ` /properties/thread_hand_mismatches `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The pairs of `interferences` that are a threaded part on the axis of a tapped hole of its\nsize but of the other hand: why they are no thread engagement. They stay in\n`interferences`. Absent when there are none.",
  "items": {
    "$ref": "#/$defs/ThreadHandMismatch"
  },
  "type": "array"
}
```

#### Value pair 14: ` /required `

**0.61.0**

```json
[
  "interferences",
  "count",
  "checked",
  "unchecked",
  "truncated",
  "skipped_pairs",
  "pairs_candidate",
  "pairs_cleared",
  "pairs_intersected",
  "pairs_not_checked",
  "pairs_excluded",
  "budget_s",
  "budget_exceeded",
  "threads",
  "boolean_ms",
  "tessellate_ms",
  "slowest",
  "ms"
]
```

**0.73.0**

```json
[
  "interferences",
  "count",
  "checked",
  "unchecked",
  "truncated",
  "skipped_pairs",
  "pairs_candidate",
  "pairs_cleared",
  "pairs_intersected",
  "pairs_below_threshold",
  "pairs_not_checked",
  "pairs_excluded",
  "budget_s",
  "budget_exceeded",
  "threads",
  "boolean_ms",
  "tessellate_ms",
  "slowest",
  "ms"
]
```

Native metadata comparison only; runtime compatibility is not verified.
