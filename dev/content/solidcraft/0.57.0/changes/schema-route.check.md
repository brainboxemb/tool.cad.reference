{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "route.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-route.check.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/route.check.md)

[Current command](../commands/route.check.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/RouteAnchorParam/properties/occurrence/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteAnchorParam/properties/radius/description ` | `` "The smallest bend radius this anchor's bend allows, in mm (above 0). Default: `radius`." `` | `` "The smallest bend radius this anchor's bend allows, in mm (above 0). A saved rounded\ncorner needs its own radius. In an ad-hoc check, this defaults to the call's `radius`." `` |
| ` /description ` | ` "Check a cable, hose or wire route along a motion, on a copy: the design is not changed." ` | `` "Check a cable, hose or wire route along a motion, on a copy: the design is not changed.\nThe route is either `anchors` given here, or a saved `route` by id or name — exactly one\nof the two." `` |
| ` /oneOf ` | **Not present** | ` [{"properties": {"anchors": {"type": "array"}}, "required": ["anchors"]}, {"required": ["route"]}] ` |
| ` /properties/against/description ` | `` "With `od`: the parts the tube is checked against, each with everything below it. Give it\nwith `od`, or leave both out." `` | `` "Check clearance against these parts and their descendants. Give `od` or use the saved\nroute's outside diameter. Leave `against` out to skip clearance." `` |
| ` /properties/anchors/description ` | ` "The route's anchors, in order along it: 2 to 64." ` | `` "The route's anchors, in order along it: 2 to 64. Give these, or a saved `route` —\nnot both, and not neither." `` |
| ` /properties/anchors/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /properties/budget_s/description ` | `` "With `od`: seconds the clearance check runs for, at most a day. Past them it stops with\nwhat it found, and the reply says where. Default: a work budget." `` | `` "With `against`: seconds the clearance check runs for, at most a day. Past them it stops with\nwhat it found, and the reply says where. Default: a work budget." `` |
| ` /properties/od/description ` | See value pair 9 | See value pair 9 |
| ` /properties/route ` | **Not present** | `` {"description": "A saved route to check, by id or name. Give this, or `anchors` — not both, and not\nneither. With `against`, the route's own outside diameter stands in when `od` is left out.", "type": ["number", "string"]} `` |
| ` /required ` | ` ["anchors"] ` | **Not present** |

#### Value pair 1: ` /$defs/RouteAnchorParam/properties/occurrence/description `

**0.56.0**

```json
"The part the point is on: an occurrence's id (a number) or name (0 or \"root\": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64)."
```

**0.57.0**

```json
"An occurrence or component id or name (0 or \"root\": root), or the full occurrence path (up to 64 ids; [] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement."
```

#### Value pair 9: ` /properties/od/description `

**0.56.0**

```json
"The cable's outside diameter, in mm (above 0). With it, the tube around the route is\nchecked against the parts `against` lists. The parts the route's anchors sit on usually\nstay out of that list: the cable passes through their glands."
```

**0.57.0**

```json
"The cable's outside diameter, in mm (above 0). An explicit `od` requires `against`.\nThe tube around the route is checked against these parts. The parts the route's anchors sit on usually\nstay out of that list: the cable passes through their glands."
```

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/RouteClearance/description ` | `` "Sampled clearance between the straight-span tube and the chosen parts. With `od` given the\nreport is always present. Without a measurement it omits the gap, pose, part and point." `` | `` "Sampled clearance between the straight-span tube and the chosen parts. With `against`\ngiven the report is always present. Without a measurement it omits the gap, pose, part and point." `` |
| ` /properties/clearance/description ` | `` "With `od`: the tube's clearance to the parts `against` lists." `` | `` "With `against`: the tube's clearance to the parts listed." `` |

Native metadata comparison only; runtime compatibility is not verified.
