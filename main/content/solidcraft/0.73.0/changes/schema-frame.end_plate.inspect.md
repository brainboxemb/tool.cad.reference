{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "frame.end_plate.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-frame.end_plate.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/mating_kind ` | **Not present** | `` {"default": null, "description": "The kind of mating face (its place in the reply's `mating`) to give scan lines and hole\nclearances for; none: no kind's.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/InspectCheck/properties/kind ` | **Not present** | `` {"description": "A Mating Surface line about one kind of mating face: its place in the reply's `mating`.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /$defs/InspectCheck/properties/mating ` | **Not present** | ` {"description": "A line of the Mating Surface's (not the plates' own).", "type": "boolean"} ` |
| ` /$defs/InspectMating ` | See value pair 3 | See value pair 3 |
| ` /$defs/InspectMatingHole ` | See value pair 4 | See value pair 4 |
| ` /$defs/InspectRun ` | See value pair 5 | See value pair 5 |
| ` /$defs/InspectScanLine ` | See value pair 6 | See value pair 6 |
| ` /properties/beside ` | See value pair 7 | See value pair 7 |
| ` /properties/mating ` | **Not present** | ` {"description": "The kinds of mating face, most ends first (none without a Mating Surface).", "items": {"$ref": "#/$defs/InspectMating"}, "type": "array"} ` |
| ` /required ` | ` ["mark", "variant", "section", "ends", "checks", "fitting"] ` | ` ["mark", "variant", "section", "beside", "ends", "checks", "fitting", "mating"] ` |

#### Value pair 3: ` /$defs/InspectMating `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One kind of mating face, in plate mm. Verdicts: flat, root_radius, corner_radius, behind, off,\nopen or proud.",
  "properties": {
    "conflicts": {
      "description": "The holes that aren't clear or shared, and what the plate runs onto.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "ends": {
      "description": "The ends' numbers.",
      "items": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gap": {
      "description": "How far the plate stands off the face.",
      "format": "double",
      "type": "number"
    },
    "holes": {
      "description": "One per hole of the type.",
      "items": {
        "$ref": "#/$defs/InspectMatingHole"
      },
      "type": "array"
    },
    "label": {
      "description": "The mating body's profile and the face's role (`I-Beam 200x200x8 flange`), else `face of <body>`.",
      "type": "string"
    },
    "lines": {
      "description": "The scan lines across the face, each way: only for the kind asked for (`mating_kind`).",
      "items": {
        "$ref": "#/$defs/InspectScanLine"
      },
      "type": "array"
    },
    "outline": {
      "description": "The face's loops, outer first then its holes, per region.",
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "type": "array"
    },
    "plate": {
      "description": "The verdicts at a grid of points over the plate.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "taper": {
      "description": "A tapered flange: taper washers needed.",
      "type": "boolean"
    },
    "thickness": {
      "description": "The first wall's thickness.",
      "format": "double",
      "type": "number"
    },
    "tube": {
      "description": "A closed section: the holes go through both walls.",
      "type": "boolean"
    }
  },
  "required": [
    "label",
    "ends",
    "thickness",
    "tube",
    "taper",
    "gap",
    "outline",
    "lines",
    "holes",
    "plate",
    "conflicts"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/InspectMatingHole `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A mating hole: its state (clear, shared, on_root, on_corner, behind, off, no_partner or\noverlap) and, when clear on the kind asked for (`mating_kind`), its clearance to the nearest\narea that isn't flat plate.",
  "properties": {
    "clearance": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "state": {
      "type": "string"
    }
  },
  "required": [
    "state",
    "clearance"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/InspectRun `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A run along a scan line: where it starts (0 at the line's `from`, 1 at its `to`) and its\nverdict up to the next run.",
  "properties": {
    "at": {
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "verdict": {
      "type": "string"
    }
  },
  "required": [
    "at",
    "verdict"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/InspectScanLine `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A scan line from `from` to `to`, and its runs.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "runs": {
      "items": {
        "$ref": "#/$defs/InspectRun"
      },
      "type": "array"
    },
    "to": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "from",
    "to",
    "runs"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /properties/beside `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The faces facing the first end's plates of the nearest body in front of them (up to the\nplates' larger side away, at most 2000 mm), in plate mm: each region's outline, then its\nholes. The editor draws them beside the plate.",
  "items": {
    "items": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "type": "array"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
