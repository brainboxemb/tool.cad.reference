{
  "referenceBackend": "solidcraft",
  "referenceCategory": "route",
  "referenceKind": "command",
  "referenceVersion": "0.56.0",
  "title": "route.check",
  "type": "reference",
  "url": "/solidcraft/0.56.0/commands/route.check.html"
}

[Registry JSON](../../../../solidcraft/0.56.0/commands/route.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.56.0/describe/route.check.json)

## Input JSON Schema

Check a cable, hose or wire route along a motion, on a copy: the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` array ` of ([` RouteAnchorParam `](#input-json-schema-type-routeanchorparam)) | Yes | The route's anchors, in order along it: 2 to 64. |  |
| ` against ` | ` array ` of ([` PartRef `](#input-json-schema-type-partref)) | No | With \`od\`: the parts the tube is checked against, each with everything below it. Give it with \`od\`, or leave both out. |  |
| ` budget_s ` | ` number \| null ` | No | With \`od\`: seconds the clearance check runs for, at most a day. Past them it stops with what it found, and the reply says where. Default: a work budget. | default: ` null `; format: ` "double" ` |
| ` cut_length ` | ` number \| null ` | No | The length the cable is cut to, in mm (above 0). With it, the spare length at every pose is reported, and the deepest slack loop a span forms with it. | default: ` null `; format: ` "double" ` |
| ` from ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion starts at. |  |
| ` index ` | ` integer \| null ` | No | With \`joint\`: which of its values is driven (0 for a revolute's angle), below the joint's value count. Default: 0. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` joint ` | [` JointRef `](#input-json-schema-type-jointref) | No | The joint to drive, with \`from\` and \`to\`. |  |
| ` od ` | ` number \| null ` | No | The cable's outside diameter, in mm (above 0). With it, the tube around the route is checked against the parts \`against\` lists. The parts the route's anchors sit on usually stay out of that list: the cable passes through their glands. | default: ` null `; format: ` "double" ` |
| ` radius ` | ` number \| null ` | No | The smallest bend radius every anchor without its own allows, in mm (above 0). | default: ` null `; format: ` "double" ` |
| ` samples ` | ` number ` | No | How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint. | minimum: ` 2 `; maximum: ` 500.0 ` |
| ` study ` | ` number \| string ` | No | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` to ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | With \`joint\`: the value the motion ends at. |  |


### Structure: ` against `

- ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Structure: ` anchors `

- ` Array item ` — [` RouteAnchorParam `](#input-json-schema-type-routeanchorparam)

### Referenced types

#### Input JSON Schema type JointRef

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


#### Input JSON Schema type RouteAnchorParam

` object `

One anchor of a route: a point on a part, as Motion Trace's \`occurrence\` and \`point\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | Yes | The part the point is on: an occurrence's id (a number) or name (0 or "root": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64). |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | Yes | The traced point, in world coordinates (mm) where the parts are placed now: \[x, y, z\] or \{x, y, z\}, smaller than 1e7 mm from the origin. |  |
| ` radius ` | ` number \| null ` | No | The smallest bend radius this anchor's bend allows, in mm (above 0). Default: \`radius\`. | default: ` null `; format: ` "double" ` |
| ` round ` | ` boolean ` | No | Whether the cable may round past this corner at its radius, instead of passing through it. Only a corner between two spans can be rounded: the first and last anchors are the cable's ends. Default: the cable passes through. | default: ` false ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "JointRef": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointValue": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
    },
    "PartRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "RouteAnchorParam": {
      "additionalProperties": false,
      "description": "One anchor of a route: a point on a part, as Motion Trace's `occurrence` and `point`.",
      "properties": {
        "occurrence": {
          "anyOf": [
            {
              "type": [
                "number",
                "string"
              ]
            },
            {
              "items": {
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 64,
              "type": "array"
            }
          ],
          "description": "The part the point is on: an occurrence's id (a number) or name (0 or \"root\": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64)."
        },
        "point": {
          "anyOf": [
            {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "properties": {
                "x": {
                  "type": "number"
                },
                "y": {
                  "type": "number"
                },
                "z": {
                  "type": "number"
                }
              },
              "required": [
                "x",
                "y",
                "z"
              ],
              "type": "object"
            }
          ],
          "description": "The traced point, in world coordinates (mm) where the parts are placed now: [x, y, z] or {x, y, z}, smaller than 1e7 mm from the origin."
        },
        "radius": {
          "default": null,
          "description": "The smallest bend radius this anchor's bend allows, in mm (above 0). Default: `radius`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "round": {
          "default": false,
          "description": "Whether the cable may round past this corner at its radius, instead of passing through\nit. Only a corner between two spans can be rounded: the first and last anchors are the\ncable's ends. Default: the cable passes through.",
          "type": "boolean"
        }
      },
      "required": [
        "occurrence",
        "point"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check a cable, hose or wire route along a motion, on a copy: the design is not changed.",
  "properties": {
    "against": {
      "description": "With `od`: the parts the tube is checked against, each with everything below it. Give it\nwith `od`, or leave both out.",
      "items": {
        "$ref": "#/$defs/PartRef"
      },
      "type": "array"
    },
    "anchors": {
      "description": "The route's anchors, in order along it: 2 to 64.",
      "items": {
        "$ref": "#/$defs/RouteAnchorParam"
      },
      "type": "array"
    },
    "budget_s": {
      "default": null,
      "description": "With `od`: seconds the clearance check runs for, at most a day. Past them it stops with\nwhat it found, and the reply says where. Default: a work budget.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "cut_length": {
      "default": null,
      "description": "The length the cable is cut to, in mm (above 0). With it, the spare length at every pose\nis reported, and the deepest slack loop a span forms with it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/JointValue",
      "description": "With `joint`: the value the motion starts at."
    },
    "index": {
      "default": null,
      "description": "With `joint`: which of its values is driven (0 for a revolute's angle), below the joint's\nvalue count. Default: 0.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "joint": {
      "$ref": "#/$defs/JointRef",
      "description": "The joint to drive, with `from` and `to`."
    },
    "od": {
      "default": null,
      "description": "The cable's outside diameter, in mm (above 0). With it, the tube around the route is\nchecked against the parts `against` lists. The parts the route's anchors sit on usually\nstay out of that list: the cable passes through their glands.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "radius": {
      "default": null,
      "description": "The smallest bend radius every anchor without its own allows, in mm (above 0).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "samples": {
      "description": "How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint.",
      "maximum": 500.0,
      "minimum": 2,
      "type": "number"
    },
    "study": {
      "description": "The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first.",
      "type": [
        "number",
        "string"
      ]
    },
    "to": {
      "$ref": "#/$defs/JointValue",
      "description": "With `joint`: the value the motion ends at."
    }
  },
  "required": [
    "anchors"
  ],
  "title": "RouteCheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`route.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` integer ` | Yes | How many anchors the route lists. | minimum: ` 0 `; format: ` "uint" ` |
| ` length ` | [` RouteLength `](#output-json-schema-type-routelength) | Yes | The route's length envelope over the motion. |  |
| ` lengths_mm ` | ` array ` of (` number `) | Yes | The route's length at every sample, in mm. |  |
| ` samples ` | ` integer ` | Yes | How many samples were taken. | minimum: ` 0 `; format: ` "uint" ` |
| ` shortest ` | [` RoutePose `](#output-json-schema-type-routepose) | Yes | The pose where the route is shortest. |  |
| ` stopped_at ` | ` integer \| null ` | Yes | The sample where the motion stopped short, or \`null\`: the check ends there. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | Where contact stopped the joints, or \`null\`. |  |
| ` stopped_by_loop ` | [` LoopStop `](#output-json-schema-type-loopstop) \| ` null ` | Yes | Where a loop stopped the joints, or \`null\`. |  |
| ` turns ` | ` array ` of ([` RouteTurn `](#output-json-schema-type-routeturn)) | Yes | The turn at each anchor the route bends through: every anchor but the first and last. |  |
| ` worst ` | [` RoutePose `](#output-json-schema-type-routepose) | Yes | The pose where the route is longest. |  |
| ` clearance ` | [` RouteClearance `](#output-json-schema-type-routeclearance) \| ` null ` | No | With \`od\`: the tube's clearance to the parts \`against\` lists. |  |
| ` excess_mm ` | ` array \| null ` | No | With \`cut\_length\`: the spare length at every sample, in mm (negative: the cable cannot reach that far). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` rounded ` | [` RouteRounded `](#output-json-schema-type-routerounded) \| ` null ` | No | With a \`round\` anchor: the corners it marks, at every pose the motion reached — whether their arcs fit on the spans, and the centreline length with them rounded. The polyline report above is unchanged. |  |
| ` slack_loop ` | [` RouteSlackLoop `](#output-json-schema-type-routeslackloop) \| ` null ` | No | With \`cut\_length\`: the deepest slack loop any span forms at any pose, every span checked as if it held all the spare length (the worst case), or \`null\`: no spare length anywhere. |  |


### Structure: ` clearance `

- ` anyOf 1 ` — [` RouteClearance `](#output-json-schema-type-routeclearance)
- ` anyOf 2 ` — ` null `

### Structure: ` excess_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` lengths_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rounded `

- ` anyOf 1 ` — [` RouteRounded `](#output-json-schema-type-routerounded)
- ` anyOf 2 ` — ` null `

### Structure: ` slack_loop `

- ` anyOf 1 ` — [` RouteSlackLoop `](#output-json-schema-type-routeslackloop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_contact `

- ` anyOf 1 ` — [` ContactStop `](#output-json-schema-type-contactstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_loop `

- ` anyOf 1 ` — [` LoopStop `](#output-json-schema-type-loopstop)
- ` anyOf 2 ` — ` null `

### Structure: ` turns `

- ` Array item ` — [` RouteTurn `](#output-json-schema-type-routeturn)

### Referenced types

#### Output JSON Schema type ContactStop

` object `

Where contact stopped the joints: two parts touched.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The two parts, by name. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoopStop

` object `

Where a closed loop of joints could no longer close.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` joint ` | ` string ` | Yes | The joint whose loop opens first, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteClearance

` object `

Sampled clearance between the straight-span tube and the chosen parts. With \`od\` given the report is always present. Without a measurement it omits the gap, pose, part and point.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | No | The nearest point on that part, world, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` at_sample ` | ` integer \| null ` | No | The pose of the smallest gap. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` min_mm ` | ` number \| null ` | No | The smallest sampled surface gap in mm, less the tube and part chord tolerances and clamped to zero. A positive gap does not rule out a clash between samples, at a rounded bend or slack loop, or when one closed surface lies entirely inside the other. | format: ` "double" ` |
| ` part ` | ` string \| null ` | No | The part the tube came nearest to, by name. |  |
| ` stopped_at ` | ` integer \| null ` | No | The first sample skipped due to the work or time budget, if the budget ran out. | minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type RouteLength

` object `

The route's length over the motion.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_mm ` | ` number ` | Yes | The largest length the route needs, in mm. | format: ` "double" ` |
| ` min_mm ` | ` number ` | Yes | The smallest length the route needs, in mm. | format: ` "double" ` |
| ` swing_mm ` | ` number ` | Yes | How much the needed length changes over the motion, in mm: max − min, what every cycle flexes the cable by. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RoutePose

` object `

A pose of the motion, by its sample, with the route's length there.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` length_mm ` | ` number ` | Yes | The route's length there, in mm. | format: ` "double" ` |
| ` sample ` | ` integer ` | Yes | The sample, 0 first. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteRounded

` object `

The corners \`round\` marks, at every pose the motion reached: whether their tangent arcs fit on the spans, and the centreline length with them rounded. The samples cover the poses the motion reached: one that stopped short ends at the pose where it stopped, which is not necessarily the pose asked for.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` corners ` | ` array ` of (` integer `) | Yes | The anchors marked \`round\`, by their place in \`anchors\`. |  |
| ` samples ` | ` array ` of ([` RouteRoundedSample `](#output-json-schema-type-routeroundedsample)) | Yes | One entry per pose the motion reached, in order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` length ` | [` RouteLength `](#output-json-schema-type-routelength) \| ` null ` | No | The rounded length's envelope, present only when the arcs fit at every pose reached. |  |


#### Output JSON Schema type RouteRoundedSample

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

One pose's rounding of the corners \`round\` marks.

- ` oneOf 1 ` — ` object `: The arcs fit. \`length\_mm\` is the centreline length with the corners rounded, at the radii given: not the cable's required cut length, and not a promise that the whole cable meets its bend limit where a corner is left unrounded.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` length_mm ` — ` number ` (required in this object): The centreline length with the rounded corners, in mm. format: ` "double" `
    - ` result ` — ` "fits" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): The pose, as \`lengths\_mm\` numbers them. minimum: ` 0 `; format: ` "uint" `
- ` oneOf 2 ` — ` object `: A span is short of the straight the arcs take from its two ends.
    - ` deficit_mm ` — ` number ` (required in this object): How much the span is short, in mm. format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "short_span" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` span ` — ` integer ` (required in this object): The span: the anchors \`span\` and \`span\` + 1. minimum: ` 0 `; format: ` "uint" `
- ` oneOf 3 ` — ` object `: A corner cannot be rounded at all.
    - ` corner ` — ` integer ` (required in this object): The anchor, by its place in \`anchors\`. minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — [` RouteUnrounded `](#output-json-schema-type-routeunrounded) (required in this object)
    - ` result ` — ` "unrounded_corner" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` oneOf 4 ` — ` object `: The numbers cannot settle a span: its straight is within their tolerance of what the arcs need, so the arcs may just fit, or be short by less than that.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` result ` — ` "unresolved_span" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` span ` — ` integer ` (required in this object): The span: the anchors \`span\` and \`span\` + 1. minimum: ` 0 `; format: ` "uint" `
    - ` within_mm ` — ` number ` (required in this object): How close the span's straight is to what the arcs need, at most: the tolerance the numbers settle the span at — the lengths' rounding, plus the arcs' own error where a turn near a fold-back magnifies it — in mm. format: ` "double" `
- ` oneOf 5 ` — ` object `: The numbers cannot settle a corner's turn.
    - ` corner ` — ` integer ` (required in this object): The anchor, by its place in \`anchors\`. minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` reason ` — [` RouteUnresolved `](#output-json-schema-type-routeunresolved) (required in this object)
    - ` result ` — ` "unresolved_corner" ` (required in this object)
    - ` sample ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `

#### Output JSON Schema type RouteSlackLoop

` object `

The deepest slack loop the spare length of a \`cut\_length\` cable can form.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at_sample ` | ` integer ` | Yes | The pose the loop is deepest at. | minimum: ` 0 `; format: ` "uint" ` |
| ` depth_mm ` | ` number ` | Yes | How far the loop reaches from the span's line, in mm. | format: ` "double" ` |
| ` span ` | ` integer ` | Yes | The span the loop is deepest on: the anchors \`span\` and \`span\` + 1. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RouteTurn

` object `

The turn at one anchor the route bends through.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | ` integer ` | Yes | The anchor, by its place in \`anchors\` (0 first). | minimum: ` 0 `; format: ` "uint" ` |
| ` at_sample ` | ` integer ` | Yes | The sample where that largest turn is. | minimum: ` 0 `; format: ` "uint" ` |
| ` max_deg ` | ` number ` | Yes | The largest turn the route makes at the anchor over the motion, in degrees: the change of travel direction, 0 for a route that runs straight through, 180 for one that folds back. | format: ` "double" ` |
| ` arc_mm ` | ` number \| null ` | No | The length of the bend's arc at \`radius\_mm\`, in mm, or \`null\` with it. | format: ` "double" ` |
| ` bulge_mm ` | ` number \| null ` | No | The bend's sagitta: how far the arc dips from the chord joining its ends, in mm — how much the bend cuts inside the polyline corner — or \`null\` with it. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` radius_mm ` | ` number \| null ` | No | The bend radius the anchor allows, in mm, or \`null\`: none was given. | format: ` "double" ` |


#### Output JSON Schema type RouteUnresolved

` "reversal" ` \| ` "coincident" `

Why a corner's turn cannot be settled.

- ` oneOf 1 ` — ` "reversal" `: The turn is too close to a fold-back for the numbers to read.
- ` oneOf 2 ` — ` "coincident" `: The anchors are too close, at the pose's size, to tell a short span from none.

#### Output JSON Schema type RouteUnrounded

` "fold_back" ` \| ` "coincident" `

Why a corner cannot be rounded.

- ` oneOf 1 ` — ` "fold_back" `: The route folds straight back at the anchor: no arc rounds a reversal.
- ` oneOf 2 ` — ` "coincident" `: The anchor sits on its neighbour: there is no span to round.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactStop": {
      "description": "Where contact stopped the joints: two parts touched.",
      "properties": {
        "a": {
          "description": "The two parts, by name.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "fraction"
      ],
      "type": "object"
    },
    "LoopStop": {
      "description": "Where a closed loop of joints could no longer close.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        },
        "joint": {
          "description": "The joint whose loop opens first, by name.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "fraction"
      ],
      "type": "object"
    },
    "RouteClearance": {
      "description": "Sampled clearance between the straight-span tube and the chosen parts. With `od` given the\nreport is always present. Without a measurement it omits the gap, pose, part and point.",
      "properties": {
        "at": {
          "description": "The nearest point on that part, world, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "at_sample": {
          "description": "The pose of the smallest gap.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "min_mm": {
          "description": "The smallest sampled surface gap in mm, less the tube and part chord tolerances and\nclamped to zero. A positive gap does not rule out a clash between samples, at a rounded\nbend or slack loop, or when one closed surface lies entirely inside the other.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "part": {
          "description": "The part the tube came nearest to, by name.",
          "type": [
            "string",
            "null"
          ]
        },
        "stopped_at": {
          "description": "The first sample skipped due to the work or time budget, if the budget ran out.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "RouteLength": {
      "description": "The route's length over the motion.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_mm": {
          "description": "The largest length the route needs, in mm.",
          "format": "double",
          "type": "number"
        },
        "min_mm": {
          "description": "The smallest length the route needs, in mm.",
          "format": "double",
          "type": "number"
        },
        "swing_mm": {
          "description": "How much the needed length changes over the motion, in mm: max − min, what every cycle\nflexes the cable by.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "min_mm",
        "max_mm",
        "swing_mm"
      ],
      "type": "object"
    },
    "RoutePose": {
      "description": "A pose of the motion, by its sample, with the route's length there.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length_mm": {
          "description": "The route's length there, in mm.",
          "format": "double",
          "type": "number"
        },
        "sample": {
          "description": "The sample, 0 first.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sample",
        "length_mm"
      ],
      "type": "object"
    },
    "RouteRounded": {
      "description": "The corners `round` marks, at every pose the motion reached: whether their tangent arcs\nfit on the spans, and the centreline length with them rounded. The samples cover the\nposes the motion reached: one that stopped short ends at the pose where it stopped, which\nis not necessarily the pose asked for.",
      "properties": {
        "corners": {
          "description": "The anchors marked `round`, by their place in `anchors`.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length": {
          "anyOf": [
            {
              "$ref": "#/$defs/RouteLength"
            },
            {
              "type": "null"
            }
          ],
          "description": "The rounded length's envelope, present only when the arcs fit at every pose reached."
        },
        "samples": {
          "description": "One entry per pose the motion reached, in order.",
          "items": {
            "$ref": "#/$defs/RouteRoundedSample"
          },
          "type": "array"
        }
      },
      "required": [
        "corners",
        "samples"
      ],
      "type": "object"
    },
    "RouteRoundedSample": {
      "description": "One pose's rounding of the corners `round` marks.",
      "oneOf": [
        {
          "description": "The arcs fit. `length_mm` is the centreline length with the corners rounded, at the\nradii given: not the cable's required cut length, and not a promise that the whole\ncable meets its bend limit where a corner is left unrounded.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "length_mm": {
              "description": "The centreline length with the rounded corners, in mm.",
              "format": "double",
              "type": "number"
            },
            "result": {
              "const": "fits",
              "type": "string"
            },
            "sample": {
              "description": "The pose, as `lengths_mm` numbers them.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "length_mm"
          ],
          "type": "object"
        },
        {
          "description": "A span is short of the straight the arcs take from its two ends.",
          "properties": {
            "deficit_mm": {
              "description": "How much the span is short, in mm.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "short_span",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "span": {
              "description": "The span: the anchors `span` and `span` + 1.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "span",
            "deficit_mm"
          ],
          "type": "object"
        },
        {
          "description": "A corner cannot be rounded at all.",
          "properties": {
            "corner": {
              "description": "The anchor, by its place in `anchors`.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "$ref": "#/$defs/RouteUnrounded"
            },
            "result": {
              "const": "unrounded_corner",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "corner",
            "reason"
          ],
          "type": "object"
        },
        {
          "description": "The numbers cannot settle a span: its straight is within their tolerance of what the\narcs need, so the arcs may just fit, or be short by less than that.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "result": {
              "const": "unresolved_span",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "span": {
              "description": "The span: the anchors `span` and `span` + 1.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "within_mm": {
              "description": "How close the span's straight is to what the arcs need, at most: the tolerance\nthe numbers settle the span at — the lengths' rounding, plus the arcs' own\nerror where a turn near a fold-back magnifies it — in mm.",
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "result",
            "sample",
            "span",
            "within_mm"
          ],
          "type": "object"
        },
        {
          "description": "The numbers cannot settle a corner's turn.",
          "properties": {
            "corner": {
              "description": "The anchor, by its place in `anchors`.",
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "reason": {
              "$ref": "#/$defs/RouteUnresolved"
            },
            "result": {
              "const": "unresolved_corner",
              "type": "string"
            },
            "sample": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "result",
            "sample",
            "corner",
            "reason"
          ],
          "type": "object"
        }
      ]
    },
    "RouteSlackLoop": {
      "description": "The deepest slack loop the spare length of a `cut_length` cable can form.",
      "properties": {
        "at_sample": {
          "description": "The pose the loop is deepest at.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "depth_mm": {
          "description": "How far the loop reaches from the span's line, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "span": {
          "description": "The span the loop is deepest on: the anchors `span` and `span` + 1.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "span",
        "at_sample",
        "depth_mm"
      ],
      "type": "object"
    },
    "RouteTurn": {
      "description": "The turn at one anchor the route bends through.",
      "properties": {
        "anchor": {
          "description": "The anchor, by its place in `anchors` (0 first).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "arc_mm": {
          "description": "The length of the bend's arc at `radius_mm`, in mm, or `null` with it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "at_sample": {
          "description": "The sample where that largest turn is.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "bulge_mm": {
          "description": "The bend's sagitta: how far the arc dips from the chord joining its ends, in mm — how\nmuch the bend cuts inside the polyline corner — or `null` with it.",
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
        "max_deg": {
          "description": "The largest turn the route makes at the anchor over the motion, in degrees: the change of\ntravel direction, 0 for a route that runs straight through, 180 for one that folds back.",
          "format": "double",
          "type": "number"
        },
        "radius_mm": {
          "description": "The bend radius the anchor allows, in mm, or `null`: none was given.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "anchor",
        "max_deg",
        "at_sample"
      ],
      "type": "object"
    },
    "RouteUnresolved": {
      "description": "Why a corner's turn cannot be settled.",
      "oneOf": [
        {
          "const": "reversal",
          "description": "The turn is too close to a fold-back for the numbers to read.",
          "type": "string"
        },
        {
          "const": "coincident",
          "description": "The anchors are too close, at the pose's size, to tell a short span from none.",
          "type": "string"
        }
      ]
    },
    "RouteUnrounded": {
      "description": "Why a corner cannot be rounded.",
      "oneOf": [
        {
          "const": "fold_back",
          "description": "The route folds straight back at the anchor: no arc rounds a reversal.",
          "type": "string"
        },
        {
          "const": "coincident",
          "description": "The anchor sits on its neighbour: there is no span to round.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `route.check` returns.",
  "properties": {
    "anchors": {
      "description": "How many anchors the route lists.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteClearance"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `od`: the tube's clearance to the parts `against` lists."
    },
    "excess_mm": {
      "description": "With `cut_length`: the spare length at every sample, in mm (negative: the cable cannot\nreach that far).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "length": {
      "$ref": "#/$defs/RouteLength",
      "description": "The route's length envelope over the motion."
    },
    "lengths_mm": {
      "description": "The route's length at every sample, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "rounded": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteRounded"
        },
        {
          "type": "null"
        }
      ],
      "description": "With a `round` anchor: the corners it marks, at every pose the motion reached —\nwhether their arcs fit on the spans, and the centreline length with them rounded. The\npolyline report above is unchanged."
    },
    "samples": {
      "description": "How many samples were taken.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "shortest": {
      "$ref": "#/$defs/RoutePose",
      "description": "The pose where the route is shortest."
    },
    "slack_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/RouteSlackLoop"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `cut_length`: the deepest slack loop any span forms at any pose, every span checked\nas if it held all the spare length (the worst case), or `null`: no spare length anywhere."
    },
    "stopped_at": {
      "description": "The sample where the motion stopped short, or `null`: the check ends there.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "stopped_by_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/ContactStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where contact stopped the joints, or `null`."
    },
    "stopped_by_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoopStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where a loop stopped the joints, or `null`."
    },
    "turns": {
      "description": "The turn at each anchor the route bends through: every anchor but the first and last.",
      "items": {
        "$ref": "#/$defs/RouteTurn"
      },
      "type": "array"
    },
    "worst": {
      "$ref": "#/$defs/RoutePose",
      "description": "The pose where the route is longest."
    }
  },
  "required": [
    "anchors",
    "samples",
    "lengths_mm",
    "length",
    "worst",
    "shortest",
    "turns",
    "stopped_at",
    "stopped_by_loop",
    "stopped_by_contact"
  ],
  "title": "RouteChecked",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the route's)}…] (2…64, in order along the route); radius?: the bend radius every anchor without its own allows (mm, above 0); od?: the cable's outside diameter (mm, above 0), with against: [parts] the tube around the route is checked against (the parts the anchors sit on usually stay out: the cable passes through their glands); cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance check runs for (above 0, at most 86400; past it it stops with what it found); study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm, length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate; the design is not changed)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "route.check",
  "label": "Route Check",
  "panel": "",
  "params": "anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the route's)}…] (2…64, in order along the route); radius?: the bend radius every anchor without its own allows (mm, above 0); od?: the cable's outside diameter (mm, above 0), with against: [parts] the tube around the route is checked against (the parts the anchors sit on usually stay out: the cable passes through their glands); cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance check runs for (above 0, at most 86400; past it it stops with what it found); study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm, length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate; the design is not changed)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/route.check.md) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/route.check.md) | metadata changed | input: modified, output: modified |
| 0.56.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
