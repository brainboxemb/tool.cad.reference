{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-annotation.check.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.check.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"component?: id (default: every component) → {findings: [{kind, object: {kind: plane|frame|datum|dimension|bend_note, id}, plane?, component, why, fix}], counts: [{kind, count}], unchecked?: [{rule, object, plane, component, why}]}: what makes the model annotations wrong, in plane order (on each plane: the plane, its dimensions, datums, frames), then the dimensions of ordinary sketches that have a tolerance or are exact (sketch: the sketch's id, in place of plane), then the bend notes. kind is one of a closed list: lost, ambiguous, suppressed, failed, unmeasurable (a plane, frame, datum, dimension or bend note whose reference isn't found as one thing, depends on a suppressed or failed feature, or can't be worked out yet; a plane's dimensions, frames and datums are not listed again for their plane's status), missing_datum (a frame naming a datum letter no datum feature of its component has), invalid_frame (a frame whose grammar its component's standard or its pick refuses), duplicate_datum (a datum feature whose letters another of its component has too), other_component (a frame or datum feature on a face or edge of a body of another component than its plane's), not_a_size (a frame or datum feature on a plane dimension that measures no feature of size: one end at the centre of a circle or arc, a pattern's spacing, a length along an arc, or two faces that face the same way), shape_mismatch (a form tolerance on a shape it is not the form of, such as flatness on a hole's wall), self_datum (a frame naming its own feature as a datum), angle_mismatch (parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its feature), no_datum_axis (a runout with no datum that gives an axis), zone_shape (a diameter zone on the distance between two flat faces). The last five are read off the exact model and are the rules annotation.choices {plane, controls} answers by; unchecked lists each frame they couldn't judge (a free-form face, a datum not found) and why. fix says what fixes it and with which command. Lost records are kept, never deleted. Read-only: the same design always gives the same answer."
```

**0.79.0**

```json
"component?: id (default: every component), coverage?: bool (default: false) → {coverage?: report for annotation.check.compare, findings: [{kind, object: {kind: plane|frame|datum|dimension|bend_note, id}, plane?, component, why, fix}], counts: [{kind, count}], unchecked?: [{rule, object, plane, component, why}]}: what makes the model annotations wrong, in plane order (on each plane: the plane, its dimensions, datums, frames), then the dimensions of ordinary sketches that have a tolerance or are exact (sketch: the sketch's id, in place of plane), then the bend notes. kind is one of a closed list: lost, ambiguous, suppressed, failed, unmeasurable (a plane, frame, datum, dimension or bend note whose reference isn't found as one thing, depends on a suppressed or failed feature, or can't be worked out yet; a plane's dimensions, frames and datums are not listed again for their plane's status), missing_datum (a frame naming a datum letter no datum feature of its component has), invalid_frame (a frame whose grammar its component's standard or its pick refuses), duplicate_datum (a datum feature whose letters another of its component has too), other_component (a frame or datum feature on a face or edge of a body of another component than its plane's), not_a_size (a frame or datum feature on a plane dimension that measures no feature of size: one end at the centre of a circle or arc, a pattern's spacing, a length along an arc, or two faces that face the same way), turned_part (a plane with dimensions that an older version put on a face of a part standing turned: they can measure wrong lengths until the plane and its dimensions are made again), shape_mismatch (a form tolerance on a shape it is not the form of, such as flatness on a hole's wall), self_datum (a frame naming its own feature as a datum), angle_mismatch (parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its feature), no_datum_axis (a runout with no datum that gives an axis), zone_shape (a diameter zone on the distance between two flat faces). The last five are read off the exact model and are the rules annotation.choices {plane, controls} answers by; unchecked lists each frame they couldn't judge (a free-form face, a datum not found) and why. fix says what fixes it and with which command. Lost records are kept, never deleted. Read-only: the same design always gives the same answer."
```

Native metadata comparison only; runtime compatibility is not verified.
