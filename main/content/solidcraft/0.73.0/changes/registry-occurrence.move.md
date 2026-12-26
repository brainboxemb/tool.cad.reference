{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "occurrence.move — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-occurrence.move.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.move.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Position", "in_menu": false, "label": "Move", "tab": "Assemble"}, {"group": "Position", "in_menu": false, "label": "Move", "tab": "Assemble Mode"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"occurrence; path?: exact placement; space?: local|world (default local); translate?: [x,y,z] (numbers or length expressions: an occurrence moved by expressions that name parameters keeps them and moves with them when the parameters change, along the axes the move was given in; other moves of it stay; a parameter they use can't be deleted, and a renamed one carries into them); axis?: [x,y,z], angle?: radians or \"30 deg\", origin?: [x,y,z] (numbers or length expressions, kept like translate's: the point the turn is about moves the part by what the turn leaves behind when a parameter in it changes); to?: {position: [x,y,z], axis?: [x,y,z], angle?} or to_matrix?: [12 or 16 numbers] (absolute placement: where it goes in space, not a move; not with translate/axis/angle/origin/matrix); matrix?: [12 or 16 numbers] (instead of translate/axis/angle/origin: a rigid move as a row-major 3x4 rotation-and-translation or 4x4 matrix, flat or as rows, its translation column (entries 4, 8 and 12) numbers or length expressions that are kept and followed like translate's; one that is a rotation only up to rounding is orthonormalised, a scale, shear or mirror is refused); tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); capture?: bool (default true; false keeps it pending until Capture Position); move_grounded?: bool (default false: a grounded occurrence refuses; true moves it and it stays grounded). Nested occurrence definitions remain shared. Replies {occurrence, transform, pending}; when joints hold it to something fixed and put it back, transform is where it is and the reply adds reverted: true and a warning naming the joint. keep_joints?: true changes the plain rigid joints holding it in place (same names and partners) so they hold it where a translation puts it, as joint.edit translate_world; a joint toward the fixed parts that is not plain rigid refuses the move, and parts it carries follow; one undo step (default false)"
```

**0.73.0**

```json
"occurrence; path?: exact placement; space?: local|world (default local); translate?: [x,y,z] (numbers or length expressions: an occurrence moved by expressions that name parameters keeps them and moves with them when the parameters change, along the axes the move was given in; other moves of it stay; a parameter they use can't be deleted, and a renamed one carries into them); axis?: [x,y,z], angle?: radians (a plain number; the reply adds angle_note saying so) or \"30 deg\", origin?: [x,y,z] (numbers or length expressions, kept like translate's: the point the turn is about moves the part by what the turn leaves behind when a parameter in it changes); to?: {position: [x,y,z], axis?: [x,y,z], angle?} or to_matrix?: [12 or 16 numbers] (absolute placement: where it goes in space, not a move; row-major like matrix, so component.list's column-major transform goes in transposed; not with translate/axis/angle/origin/matrix); matrix?: [12 or 16 numbers] (instead of translate/axis/angle/origin: a rigid move as a row-major 3x4 rotation-and-translation or 4x4 matrix, flat or as rows, its translation column (entries 4, 8 and 12) numbers or length expressions that are kept and followed like translate's; one that is a rotation only up to rounding is orthonormalised, a scale, shear or mirror is refused); tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); capture?: bool (default true; false keeps it pending until Capture Position); move_grounded?: bool (default false: a grounded occurrence refuses; true moves it and it stays grounded). Nested occurrence definitions remain shared. Replies {occurrence, transform, pending}; when joints hold it to something fixed and put it back, transform is where it is and the reply adds reverted: true and a warning naming the joint. keep_joints?: true changes the plain rigid joints holding it in place (same names and partners) so they hold it where a translation puts it, as joint.edit translate_world, an offset that follows an expression keeping it with the shift added; a joint toward the fixed parts that is not plain rigid refuses the move, and parts it carries follow; one undo step (default false). until_contact?: {against?: [bodies or occurrences] (default every other solid body), clearance?: mm (default 0: stop this far short of touching), tolerance?: mm (above 0, at most 1, default 0.01)}: translate gives the direction and the longest travel, and the occurrence moves only as far as it can before one of its bodies comes within clearance of another, on the exact bodies (it ends on the clear side, within tolerance of the stop); found on the exact swept volume of each moving body, so nothing is passed through and no contact is missed; a body it touches, or is within clearance of, where it starts stops it only where the move brings them closer (into each other, when touching), one it overlaps does not stop it (a plug partly in its socket is pushed home); a body that cannot be swept refuses the move; translate's expressions are not kept; not with axis, angle, origin, matrix, to, to_matrix, base_transform, keep_joints or capture: false; the reply adds until_contact: {travel_mm (0 when joints put it back: reverted), requested_mm, stopped_by: {a: a body of the occurrence, b} | null (it met nothing and moved the whole translate), touching_at_start, overlapping_at_start, unchecked: [{a, b}] (mesh or open bodies: not measured, never a stop)}"
```

Native metadata comparison only; runtime compatibility is not verified.
