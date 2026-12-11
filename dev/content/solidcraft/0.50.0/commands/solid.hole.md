{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "solid.hole",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/solid.hole.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/solid.hole.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/solid.hole.json)

Hole

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (eeb366c2)](https://github.com/tangency-labs/solidcraft/tree/eeb366c2ff276987a15c043d63b9072b58274703)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | position: \[x,y,z\] on a face of a body (numbers, or length expressions the hole follows; a position on no face is refused: the hole starts at that face, its depths are measured from it, and material above it (a body over it, a taller wall beside it) is left standing) \| sketch + points: \[sketch point ids\] (one hole each, perpendicular to the sketch, into the material on whichever side of the sketch plane it is) \| sketch alone (every sketch point: standalone points and circle centres); |
| 2 | flip?: bool (sketch points: drill to the other side); |
| 3 | single?: bool (with one sketch point: a Single hole that follows the point, drilled into the face there); |
| 4 | direction?: \[x,y,z\], each a number or an expression with no unit ("-sin(t)") the hole follows as the parameters change (default: into the face, against its outward normal; where faces of several bodies meet there, the face of a body in \`targets\`; one that leaves the face is mirrored into it; ignored with sketch points unless single); |
| 5 | diameter \| thread (a tapped hole, drilled with the tap maker's tabulated drill: ISO metric (a custom metric size: major minus pitch), UNC/UNF, G, Rp, Rc 1/16 to 4, NPT 1/16 to 3; a \`diameter\` given with it chooses another drill, from the thread's minor diameter to 5% over the tap maker's) \| clearance: "M6" with fit?: close\|normal\|loose (ISO 273); |
| 6 | head?: "ISO 4762" (socket head) \| "ISO 7380-1" (button head) \| "ISO 10642" (countersunk head) (with clearance: the recess the screw's head sits in. A cap screw's: a counterbore, so type defaults to counterbore; its diameter is the head's dk plus head\_gap each side, its depth the head's k plus head\_gap; a cb\_diameter or cb\_depth given keeps its value. A countersunk head's: a countersink, so type defaults to countersink; 90° unless cs\_angle is given, its diameter the head's dk plus head\_gap each side, so the head sits head\_gap below the face; a cs\_diameter given keeps its value); |
| 7 | head\_gap?: length (default 0.5 mm; an expression with parameters is kept, so the recess follows them); |
| 8 | depth? (default through all; from where the hole starts, not from \`position\`: the face it enters, or for a sketch point inside a body the sketch plane) \| to?: \[x,y,z\] (To Object: drill to that face or point); |
| 9 | references?: \[\{edge: \[x,y,z\] on a straight edge of the face, distance: expr\}\] (at most two; the centre goes that far from each edge's line, in the face's plane, and follows the edges; with a numeric position only); |
| 10 | type?: simple\|drilled\|counterbore\|countersink; |
| 11 | tip\_angle?; |
| 12 | cb\_diameter?, cb\_depth? (from where the hole starts, as depth), bridge?: length (counterbore: two 3D-printing bridge layers this thick below its floor, a slot along X then a square; e.g. 0.2 mm); |
| 13 | cs\_diameter?, cs\_angle?; |
| 14 | thread?: "M6", "1/4-20 UNC", "G 1/4", "Rp 1/4", "Rc 1/4" or "1/4-18 NPT" (cosmetic unless modeled); |
| 15 | hand?: right\|left (the tapped thread's hand; default right; needs thread); |
| 16 | thread\_class?: the tapped thread's tolerance class, saved for drawings and changing no geometry (ISO metric: 6H, 5H, 7G, or a pitch and minor diameter class such as 5H6H; UNC/UNF: 1B, 2B or 3B; G, Rp, Rc and NPT take none; needs thread); |
| 17 | thread\_depth?: positive length independent of drill depth (default: full useful cylindrical wall; must fit that wall); |
| 18 | modeled?: bool (needs thread: the tapped thread cut into the wall, the groove between its teeth, as solid.thread's modelled one; default false: listed only); |
| 19 | ease\_out?: expr\|standard\|short (modelled tapped threads: the inner end, towards the bottom, fades out over this length, ISO 3508's runout, standard 2.5 P, short 1.25 P; without it the groove stops square at thread\_depth, or clear of a blind hole's bottom); |
| 20 | targets?: \[body\] (the bodies to drill; holes at the points of a sketch on a body's face default to that body, found along the holes' direction on it alone; explicit targets or participants override, \["\*"\] every body); |
| 21 | old\_surface\_start?: bool (sketch points: a point inside a body starts the hole at the body's surface whatever plane the sketch lies on, as designs saved before #11538 drilled; set on those holes, keeps them as they were when edited) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
position: [x,y,z] on a face of a body (numbers, or length expressions the hole follows; a position on no face is refused: the hole starts at that face, its depths are measured from it, and material above it (a body over it, a taller wall beside it) is left standing) | sketch + points: [sketch point ids] (one hole each, perpendicular to the sketch, into the material on whichever side of the sketch plane it is) | sketch alone (every sketch point: standalone points and circle centres); flip?: bool (sketch points: drill to the other side); single?: bool (with one sketch point: a Single hole that follows the point, drilled into the face there); direction?: [x,y,z], each a number or an expression with no unit ("-sin(t)") the hole follows as the parameters change (default: into the face, against its outward normal; where faces of several bodies meet there, the face of a body in `targets`; one that leaves the face is mirrored into it; ignored with sketch points unless single); diameter | thread (a tapped hole, drilled with the tap maker's tabulated drill: ISO metric (a custom metric size: major minus pitch), UNC/UNF, G, Rp, Rc 1/16 to 4, NPT 1/16 to 3; a `diameter` given with it chooses another drill, from the thread's minor diameter to 5% over the tap maker's) | clearance: "M6" with fit?: close|normal|loose (ISO 273); head?: "ISO 4762" (socket head) | "ISO 7380-1" (button head) | "ISO 10642" (countersunk head) (with clearance: the recess the screw's head sits in. A cap screw's: a counterbore, so type defaults to counterbore; its diameter is the head's dk plus head_gap each side, its depth the head's k plus head_gap; a cb_diameter or cb_depth given keeps its value. A countersunk head's: a countersink, so type defaults to countersink; 90° unless cs_angle is given, its diameter the head's dk plus head_gap each side, so the head sits head_gap below the face; a cs_diameter given keeps its value); head_gap?: length (default 0.5 mm; an expression with parameters is kept, so the recess follows them); depth? (default through all; from where the hole starts, not from `position`: the face it enters, or for a sketch point inside a body the sketch plane) | to?: [x,y,z] (To Object: drill to that face or point); references?: [{edge: [x,y,z] on a straight edge of the face, distance: expr}] (at most two; the centre goes that far from each edge's line, in the face's plane, and follows the edges; with a numeric position only); type?: simple|drilled|counterbore|countersink; tip_angle?; cb_diameter?, cb_depth? (from where the hole starts, as depth), bridge?: length (counterbore: two 3D-printing bridge layers this thick below its floor, a slot along X then a square; e.g. 0.2 mm); cs_diameter?, cs_angle?; thread?: "M6", "1/4-20 UNC", "G 1/4", "Rp 1/4", "Rc 1/4" or "1/4-18 NPT" (cosmetic unless modeled); hand?: right|left (the tapped thread's hand; default right; needs thread); thread_class?: the tapped thread's tolerance class, saved for drawings and changing no geometry (ISO metric: 6H, 5H, 7G, or a pitch and minor diameter class such as 5H6H; UNC/UNF: 1B, 2B or 3B; G, Rp, Rc and NPT take none; needs thread);thread_depth?: positive length independent of drill depth (default: full useful cylindrical wall; must fit that wall); modeled?: bool (needs thread: the tapped thread cut into the wall, the groove between its teeth, as solid.thread's modelled one; default false: listed only); ease_out?: expr|standard|short (modelled tapped threads: the inner end, towards the bottom, fades out over this length, ISO 3508's runout, standard 2.5 P, short 1.25 P; without it the groove stops square at thread_depth, or clear of a blind hole's bottom); targets?: [body] (the bodies to drill; holes at the points of a sketch on a body's face default to that body, found along the holes' direction on it alone; explicit targets or participants override, ["*"] every body); old_surface_start?: bool (sketch points: a point inside a body starts the hole at the body's surface whatever plane the sketch lies on, as designs saved before #11538 drilled; set on those holes, keeps them as they were when edited)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "hole",
  "id": "solid.hole",
  "label": "Hole",
  "panel": "CREATE",
  "params": "position: [x,y,z] on a face of a body (numbers, or length expressions the hole follows; a position on no face is refused: the hole starts at that face, its depths are measured from it, and material above it (a body over it, a taller wall beside it) is left standing) | sketch + points: [sketch point ids] (one hole each, perpendicular to the sketch, into the material on whichever side of the sketch plane it is) | sketch alone (every sketch point: standalone points and circle centres); flip?: bool (sketch points: drill to the other side); single?: bool (with one sketch point: a Single hole that follows the point, drilled into the face there); direction?: [x,y,z], each a number or an expression with no unit (\"-sin(t)\") the hole follows as the parameters change (default: into the face, against its outward normal; where faces of several bodies meet there, the face of a body in `targets`; one that leaves the face is mirrored into it; ignored with sketch points unless single); diameter | thread (a tapped hole, drilled with the tap maker's tabulated drill: ISO metric (a custom metric size: major minus pitch), UNC/UNF, G, Rp, Rc 1/16 to 4, NPT 1/16 to 3; a `diameter` given with it chooses another drill, from the thread's minor diameter to 5% over the tap maker's) | clearance: \"M6\" with fit?: close|normal|loose (ISO 273); head?: \"ISO 4762\" (socket head) | \"ISO 7380-1\" (button head) | \"ISO 10642\" (countersunk head) (with clearance: the recess the screw's head sits in. A cap screw's: a counterbore, so type defaults to counterbore; its diameter is the head's dk plus head_gap each side, its depth the head's k plus head_gap; a cb_diameter or cb_depth given keeps its value. A countersunk head's: a countersink, so type defaults to countersink; 90° unless cs_angle is given, its diameter the head's dk plus head_gap each side, so the head sits head_gap below the face; a cs_diameter given keeps its value); head_gap?: length (default 0.5 mm; an expression with parameters is kept, so the recess follows them); depth? (default through all; from where the hole starts, not from `position`: the face it enters, or for a sketch point inside a body the sketch plane) | to?: [x,y,z] (To Object: drill to that face or point); references?: [{edge: [x,y,z] on a straight edge of the face, distance: expr}] (at most two; the centre goes that far from each edge's line, in the face's plane, and follows the edges; with a numeric position only); type?: simple|drilled|counterbore|countersink; tip_angle?; cb_diameter?, cb_depth? (from where the hole starts, as depth), bridge?: length (counterbore: two 3D-printing bridge layers this thick below its floor, a slot along X then a square; e.g. 0.2 mm); cs_diameter?, cs_angle?; thread?: \"M6\", \"1/4-20 UNC\", \"G 1/4\", \"Rp 1/4\", \"Rc 1/4\" or \"1/4-18 NPT\" (cosmetic unless modeled); hand?: right|left (the tapped thread's hand; default right; needs thread); thread_class?: the tapped thread's tolerance class, saved for drawings and changing no geometry (ISO metric: 6H, 5H, 7G, or a pitch and minor diameter class such as 5H6H; UNC/UNF: 1B, 2B or 3B; G, Rp, Rc and NPT take none; needs thread);thread_depth?: positive length independent of drill depth (default: full useful cylindrical wall; must fit that wall); modeled?: bool (needs thread: the tapped thread cut into the wall, the groove between its teeth, as solid.thread's modelled one; default false: listed only); ease_out?: expr|standard|short (modelled tapped threads: the inner end, towards the bottom, fades out over this length, ISO 3508's runout, standard 2.5 P, short 1.25 P; without it the groove stops square at thread_depth, or clear of a blind hole's bottom); targets?: [body] (the bodies to drill; holes at the points of a sketch on a body's face default to that body, found along the holes' direction on it alone; explicit targets or participants override, [\"*\"] every body); old_surface_start?: bool (sketch points: a point inside a body starts the hole at the body's surface whatever plane the sketch lies on, as designs saved before #11538 drilled; set on those holes, keeps them as they were when edited)",
  "shortcut": "H",
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.hole.md) | metadata changed | unchanged |
| [0.57.0](../../0.57.0/commands/solid.hole.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/solid.hole.md) | metadata changed | unchanged |
| [0.54.1](../../0.54.1/commands/solid.hole.md) | metadata changed | unchanged |
| [0.53.0](../../0.53.0/commands/solid.hole.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.hole.md) | unchanged | unchanged |
| 0.50.0 (current) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/solid.hole.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.hole.md) | metadata changed | unchanged |
| [0.45.0](../../0.45.0/commands/solid.hole.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/solid.hole.md) | metadata changed | unchanged |
| [0.42.0](../../0.42.0/commands/solid.hole.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
