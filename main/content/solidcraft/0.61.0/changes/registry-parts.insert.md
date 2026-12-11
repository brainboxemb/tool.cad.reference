{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "parts.insert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-parts.insert.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.insert.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"family (socket_head_cap_screw | button_head_cap_screw | countersunk_socket_screw | hex_bolt | hex_nut | washer | set_screw | dowel_pin | bearing | hex_bolt_gost | socket_head_cap_screw_gost | set_screw_gost | hex_nut_gost | hex_nut_thin_gost | washer_gost | washer_large_gost | dowel_pin_gost | hex_cap_screw_inch | hex_nut_inch | washer_sae | washer_uss | washer_narrow, also iso_7092, din_433, narrow_washer); size (\"M6\", \"608\" for bearings, \"1/2-13 UNC\" for inch screws and nuts, \"1/2\" for inch washers); length? (mm, inch parts too; screws, bolts, set screws, pins; default a standard length near 2.5 d); at?: [x,y,z] on a hole's rim or wall (the part seats on the hole's face with a rigid joint, head on the picked face and shank into the hole, whichever way the face points) or on a flat face (seated at that point, head out of the face), or a list of them (one component, placed and seated once per pick) | point?: [x,y,z] with direction?: [x,y,z] (no joint: the part's seating plane, under a head or the bottom of a nut, washer or bearing, the top of a set screw, pin or countersunk head, goes to point, and direction is its +z, from the shank's tip toward the head; default [0,0,1], head up, shank down -z); flip?: bool (default false: turned over, head into the material with at, +z against direction with point); material?: physical material (default \"Steel\"); hardness_class?: \"200 HV\" | \"300 HV\" | \"380 HV\" (washer, washer_narrow: saved as a part property; a washer under 300 HV under a property class 10.9 or 12.9 screw adds a warning); property_class?: \"4.6\" … \"12.9\" (ISO 898-1, metric only) (screws and bolts: saved as a part property); name?; thread?: for a part with a metric thread, cosmetic (default: recorded on the face, the body unchanged) | modeled (cut into the body over the standard's thread length from the tip, the start chamfered; slower, and refused past 80 turns); auto_length?: bool (default false; with at, and no length: measure the stack of coaxial holes under each picked rim and take the shortest standard length that engages the tapped layer min_engagement_d? nominal diameters (default 1.5; capped at the tapped layer's depth, with a warning) without passing a blind tapped hole's floor less two thread pitches (bottoming clearance), or, with no thread, with through_bolt?: bool, clears a nut and two pitches; washer_thickness_mm? (default 0) is the thickness of a washer not placed in the model, added under the head (ignored, with a warning, when the pick is on a placed washer); when nothing fits the default length stays and warnings says why) → component, occurrence, thread? (how the thread was made, for a part with a metric thread), joint?, directions (each placement's head direction in the world, the one chosen), and with at: occurrences, joints (one per pick, in pick order); hardness_class?, property_class?, length_mm?, warnings? (non-blocking)"
```

**0.61.0**

```json
"family (socket_head_cap_screw | button_head_cap_screw | countersunk_socket_screw | hex_bolt | hex_nut | washer | set_screw | dowel_pin | bearing | shoulder_screw | hex_bolt_gost | socket_head_cap_screw_gost | set_screw_gost | set_screw_cone | set_screw_dog | hex_nut_gost | hex_nut_thin_gost | washer_gost | washer_large_gost | dowel_pin_gost | hex_cap_screw_inch | hex_nut_inch | washer_sae | washer_uss | washer_narrow, also iso_7092, din_433, narrow_washer); size (\"M6\", \"608\" for bearings, \"1/2-13 UNC\" for inch screws and nuts, \"1/2\" for inch washers); length? (mm, inch parts too; screws, bolts, set screws, pins; default a standard length near 2.5 d); at?: [x,y,z] on a hole's rim or wall (the part seats on the hole's face with a rigid joint, head on the picked face and shank into the hole, whichever way the face points) or on a flat face (seated at that point, head out of the face), or a list of them (one component, placed and seated once per pick) | point?: [x,y,z] with direction?: [x,y,z] (no joint: the part's seating plane, under a head or the bottom of a nut, washer or bearing, the top of a set screw, pin or countersunk head, goes to point, and direction is its +z, from the shank's tip toward the head; default [0,0,1], head up, shank down -z); flip?: bool (default false: turned over, head into the material with at, +z against direction with point); material?: physical material (default \"Steel\"); hardness_class?: \"200 HV\" | \"300 HV\" | \"380 HV\" (washer, washer_narrow: saved as a part property; a washer under 300 HV under a property class 10.9 or 12.9 screw adds a warning); property_class?: \"4.6\" … \"12.9\" (ISO 898-1, metric only) (screws and bolts: saved as a part property); name?; thread?: for a part with a metric thread, cosmetic (default: recorded on the face, the body unchanged) | modeled (cut into the body over the standard's thread length from the tip, the start chamfered; slower, and refused past 80 turns); auto_length?: bool (default false; with at, and no length: measure the stack of coaxial holes under each picked rim and take the shortest standard length that engages the tapped layer min_engagement_d? nominal diameters (default 1.5; capped at the tapped layer's depth, with a warning) without passing a blind tapped hole's floor less two thread pitches (bottoming clearance), or, with no thread, with through_bolt?: bool, clears a nut and two pitches; washer_thickness_mm? (default 0) is the thickness of a washer not placed in the model, added under the head (ignored, with a warning, when the pick is on a placed washer); when nothing fits the default length stays and warnings says why) → component, occurrence, thread? (how the thread was made, for a part with a metric thread), joint?, directions (each placement's head direction in the world, the one chosen), and with at: occurrences, joints (one per pick, in pick order); hardness_class?, property_class?, length_mm?, warnings? (non-blocking)"
```

Native metadata comparison only; runtime compatibility is not verified.
