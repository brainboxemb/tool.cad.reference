{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.76.0",
  "title": "SolidCraft 0.76.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.76.0/changes-from-0.75.0.json)

## Registry changes from 0.75.0

4 added · 0 removed · 37 changed · 1227 unchanged.

### Registry: added (4)

| Command | Change summary |
| --- | --- |
| [assembly.clash\_review.list](changes/registry-assembly.clash_review.list.md) | New native record |
| [assembly.clash\_review.save\_check](changes/registry-assembly.clash_review.save_check.md) | New native record |
| [assembly.clash\_review.set](changes/registry-assembly.clash_review.set.md) | New native record |
| [sketch.line.segment\_kind](changes/registry-sketch.line.segment_kind.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (37)

| Command | Change summary |
| --- | --- |
| [doc.open](changes/registry-doc.open.md) | params |
| [doc.recover](changes/registry-doc.recover.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params |
| [drawing.view.section](changes/registry-drawing.view.section.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_step](changes/registry-file.export_step.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [file.revert\_saved](changes/registry-file.revert_saved.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [inspect.holes](changes/registry-inspect.holes.md) | params |
| [parts.hole\_size](changes/registry-parts.hole_size.md) | params |
| [parts.insert](changes/registry-parts.insert.md) | params |
| [pointcloud.deviation](changes/registry-pointcloud.deviation.md) | params |
| [sketch.arc.tangent](changes/registry-sketch.arc.tangent.md) | params |
| [sketch.arc3d](changes/registry-sketch.arc3d.md) | params |
| [sketch.break](changes/registry-sketch.break.md) | params |
| [sketch.finish](changes/registry-sketch.finish.md) | params |
| [sketch.group.close](changes/registry-sketch.group.close.md) | params |
| [sketch.group.make](changes/registry-sketch.group.make.md) | params |
| [sketch.line3d](changes/registry-sketch.line3d.md) | params |
| [sketch.trim](changes/registry-sketch.trim.md) | params |
| [sketch.trim.path](changes/registry-sketch.trim.path.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.loft](changes/registry-solid.loft.md) | params |
| [solid.split\_body](changes/registry-solid.split_body.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [surface.midsurface](changes/registry-surface.midsurface.md) | params |
| [surface.stitch](changes/registry-surface.stitch.md) | params |
| [surface.thicken](changes/registry-surface.thicken.md) | params |
| [surface.trim](changes/registry-surface.trim.md) | params |
| [timeline.delete](changes/registry-timeline.delete.md) | params |
| [timeline.edit](changes/registry-timeline.edit.md) | params |
| [timeline.move\_many](changes/registry-timeline.move_many.md) | params |
| [timeline.reorder](changes/registry-timeline.reorder.md) | params |
| [timeline.reorder\_many](changes/registry-timeline.reorder_many.md) | params |
| [timeline.suppress](changes/registry-timeline.suppress.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.76.0/schema-changes-from-0.75.0.json)

## Typed schema changes from 0.75.0

4 added · 0 removed · 48 changed · 1216 unchanged.

### Typed schema: added (4)

| Command | Change summary |
| --- | --- |
| [assembly.clash\_review.list](changes/schema-assembly.clash_review.list.md) | New native record |
| [assembly.clash\_review.save\_check](changes/schema-assembly.clash_review.save_check.md) | New native record |
| [assembly.clash\_review.set](changes/schema-assembly.clash_review.set.md) | New native record |
| [sketch.line.segment\_kind](changes/schema-sketch.line.segment_kind.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (48)

| Command | Change summary |
| --- | --- |
| [doc.open](changes/schema-doc.open.md) | output: modified (4 paths) |
| [doc.recover](changes/schema-doc.recover.md) | output: modified (2 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (1 paths) |
| [drawing.export](changes/schema-drawing.export.md) | output: modified (1 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (1 paths) |
| [drawing.sketch.create](changes/schema-drawing.sketch.create.md) | output: modified (1 paths) |
| [drawing.sketch.edit](changes/schema-drawing.sketch.edit.md) | output: modified (1 paths) |
| [drawing.sketch.inspect](changes/schema-drawing.sketch.inspect.md) | output: modified (1 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (5 paths) |
| [drawing.view.section](changes/schema-drawing.view.section.md) | input: modified (2 paths) |
| [drawing.view.snapshot](changes/schema-drawing.view.snapshot.md) | output: modified (3 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (3 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (1 paths), output: modified (5 paths) |
| [file.revert\_saved](changes/schema-file.revert_saved.md) | output: modified (9 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | input: modified (1 paths), output: modified (20 paths) |
| [inspect.holes](changes/schema-inspect.holes.md) | output: modified (3 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | output: modified (1 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (1 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (1 paths) |
| [pointcloud.deviation](changes/schema-pointcloud.deviation.md) | input: modified (2 paths), output: modified (3 paths) |
| [sketch.arc.tangent](changes/schema-sketch.arc.tangent.md) | input: modified (4 paths) |
| [sketch.arc3d](changes/schema-sketch.arc3d.md) | input: modified (2 paths) |
| [sketch.break](changes/schema-sketch.break.md) | output: modified (1 paths) |
| [sketch.finish](changes/schema-sketch.finish.md) | output: modified (4 paths) |
| [sketch.group.close](changes/schema-sketch.group.close.md) | output: modified (1 paths) |
| [sketch.group.make](changes/schema-sketch.group.make.md) | input: modified (1 paths) |
| [sketch.inspect](changes/schema-sketch.inspect.md) | output: modified (4 paths) |
| [sketch.line3d](changes/schema-sketch.line3d.md) | input: modified (2 paths) |
| [sketch.pattern.circular](changes/schema-sketch.pattern.circular.md) | input: modified (1 paths), output: modified (1 paths) |
| [sketch.pattern.rectangular](changes/schema-sketch.pattern.rectangular.md) | input: modified (1 paths), output: modified (1 paths) |
| [sketch.point](changes/schema-sketch.point.md) | input: modified (1 paths) |
| [sketch.rectangle.center](changes/schema-sketch.rectangle.center.md) | input: modified (1 paths) |
| [sketch.rectangle.two\_point](changes/schema-sketch.rectangle.two_point.md) | input: modified (1 paths) |
| [sketch.trim](changes/schema-sketch.trim.md) | output: modified (1 paths) |
| [sketch.trim.path](changes/schema-sketch.trim.path.md) | output: modified (1 paths) |
| [solid.hole](changes/schema-solid.hole.md) | input: modified (2 paths) |
| [solid.loft](changes/schema-solid.loft.md) | input: modified (1 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (1 paths) |
| [surface.midsurface](changes/schema-surface.midsurface.md) | input: modified (1 paths) |
| [surface.stitch](changes/schema-surface.stitch.md) | input: modified (1 paths) |
| [surface.thicken](changes/schema-surface.thicken.md) | input: modified (4 paths) |
| [surface.trim](changes/schema-surface.trim.md) | input: modified (1 paths) |
| [timeline.delete](changes/schema-timeline.delete.md) | output: modified (3 paths) |
| [timeline.move\_many](changes/schema-timeline.move_many.md) | output: modified (3 paths) |
| [timeline.reorder](changes/schema-timeline.reorder.md) | output: modified (3 paths) |
| [timeline.reorder\_many](changes/schema-timeline.reorder_many.md) | output: modified (3 paths) |
| [timeline.suppress](changes/schema-timeline.suppress.md) | output: modified (3 paths) |
