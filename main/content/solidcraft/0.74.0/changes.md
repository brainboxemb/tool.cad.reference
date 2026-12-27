{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.74.0",
  "title": "SolidCraft 0.74.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.74.0/changes-from-0.73.0.json)

## Registry changes from 0.73.0

6 added · 0 removed · 55 changed · 1192 unchanged.

### Registry: added (6)

| Command | Change summary |
| --- | --- |
| [annotation.zone](changes/registry-annotation.zone.md) | New native record |
| [appearance.identification\_color](changes/registry-appearance.identification_color.md) | New native record |
| [form.prototype.cage\_check](changes/registry-form.prototype.cage_check.md) | New native record |
| [form.prototype.interpolate](changes/registry-form.prototype.interpolate.md) | New native record |
| [sketch.snap.next](changes/registry-sketch.snap.next.md) | New native record |
| [sketch.snap.previous](changes/registry-sketch.snap.previous.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (55)

| Command | Change summary |
| --- | --- |
| [annotation.check](changes/registry-annotation.check.md) | params |
| [annotation.choices](changes/registry-annotation.choices.md) | params |
| [appearance.assign](changes/registry-appearance.assign.md) | params |
| [assembly.drag\_scope](changes/registry-assembly.drag_scope.md) | params |
| [config.table](changes/registry-config.table.md) | params |
| [construct.plane.midplane](changes/registry-construct.plane.midplane.md) | params |
| [construct.point.center](changes/registry-construct.point.center.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_step](changes/registry-file.export_step.md) | params |
| [file.export\_view\_dxf](changes/registry-file.export_view_dxf.md) | params |
| [file.send\_to\_slicer](changes/registry-file.send_to_slicer.md) | params |
| [form.pipe](changes/registry-form.pipe.md) | params |
| [form.prototype.insert\_points](changes/registry-form.prototype.insert_points.md) | params |
| [form.prototype.tool.preview](changes/registry-form.prototype.tool.preview.md) | params |
| [form.prototype.topology](changes/registry-form.prototype.topology.md) | params |
| [form.prototype.unweld](changes/registry-form.prototype.unweld.md) | params |
| [form.prototype.weld](changes/registry-form.prototype.weld.md) | params |
| [frame.rotate\_member](changes/registry-frame.rotate_member.md) | params |
| [inspect.curvature\_comb](changes/registry-inspect.curvature_comb.md) | params |
| [inspect.holes](changes/registry-inspect.holes.md) | params |
| [inspect.measure](changes/registry-inspect.measure.md) | params |
| [inspect.minimum\_radius](changes/registry-inspect.minimum_radius.md) | params |
| [inspect.section](changes/registry-inspect.section.md) | params |
| [inspect.section.show](changes/registry-inspect.section.show.md) | params |
| [joint.sweep](changes/registry-joint.sweep.md) | params |
| [library.entry.favorite](changes/registry-library.entry.favorite.md) | params |
| [material.create](changes/registry-material.create.md) | params |
| [motion.export](changes/registry-motion.export.md) | params |
| [motion.export\_animation](changes/registry-motion.export_animation.md) | params |
| [parameters.change](changes/registry-parameters.change.md) | params |
| [pointcloud.deviation](changes/registry-pointcloud.deviation.md) | params |
| [route.check](changes/registry-route.check.md) | params |
| [select.set](changes/registry-select.set.md) | params |
| [sketch.arc.center\_point](changes/registry-sketch.arc.center_point.md) | params |
| [sketch.constraint.equal](changes/registry-sketch.constraint.equal.md) | params |
| [sketch.delete](changes/registry-sketch.delete.md) | params |
| [sketch.pattern.circular](changes/registry-sketch.pattern.circular.md) | params |
| [sketch.pattern.rectangular](changes/registry-sketch.pattern.rectangular.md) | params |
| [solid.box](changes/registry-solid.box.md) | params |
| [solid.cone](changes/registry-solid.cone.md) | params |
| [solid.cylinder](changes/registry-solid.cylinder.md) | params |
| [solid.fillet](changes/registry-solid.fillet.md) | params |
| [solid.parting\_draft](changes/registry-solid.parting_draft.md) | params |
| [solid.wedge](changes/registry-solid.wedge.md) | params |
| [surface.boundary](changes/registry-surface.boundary.md) | params |
| [surface.chamfer](changes/registry-surface.chamfer.md) | params |
| [surface.extrude](changes/registry-surface.extrude.md) | params |
| [surface.fillet](changes/registry-surface.fillet.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [surface.revolve](changes/registry-surface.revolve.md) | params |
| [surface.sweep](changes/registry-surface.sweep.md) | params |
| [timeline.export\_script](changes/registry-timeline.export_script.md) | params |
| [view.normal\_to](changes/registry-view.normal_to.md) | disabled\_reason, params |

[Exact typed schema JSON diff](../../../solidcraft/0.74.0/schema-changes-from-0.73.0.json)

## Typed schema changes from 0.73.0

6 added · 0 removed · 111 changed · 1136 unchanged.

### Typed schema: added (6)

| Command | Change summary |
| --- | --- |
| [annotation.zone](changes/schema-annotation.zone.md) | New native record |
| [appearance.identification\_color](changes/schema-appearance.identification_color.md) | New native record |
| [form.prototype.cage\_check](changes/schema-form.prototype.cage_check.md) | New native record |
| [form.prototype.interpolate](changes/schema-form.prototype.interpolate.md) | New native record |
| [sketch.snap.next](changes/schema-sketch.snap.next.md) | New native record |
| [sketch.snap.previous](changes/schema-sketch.snap.previous.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (111)

| Command | Change summary |
| --- | --- |
| [annotation.check](changes/schema-annotation.check.md) | output: modified (3 paths) |
| [annotation.choices](changes/schema-annotation.choices.md) | input: modified (14 paths), output: modified (8 paths) |
| [appearance.assign](changes/schema-appearance.assign.md) | input: modified (1 paths) |
| [appearance.favorite](changes/schema-appearance.favorite.md) | input: modified (1 paths) |
| [appearance.paint](changes/schema-appearance.paint.md) | input: modified (1 paths) |
| [appearance.replace](changes/schema-appearance.replace.md) | input: modified (1 paths) |
| [component.replace\_with\_link](changes/schema-component.replace_with_link.md) | output: modified (1 paths) |
| [config.activate](changes/schema-config.activate.md) | output: modified (1 paths) |
| [config.column](changes/schema-config.column.md) | output: modified (1 paths) |
| [config.configure](changes/schema-config.configure.md) | output: modified (1 paths) |
| [config.preview](changes/schema-config.preview.md) | output: modified (1 paths) |
| [config.rebuild\_all](changes/schema-config.rebuild_all.md) | output: modified (1 paths) |
| [config.row](changes/schema-config.row.md) | output: modified (1 paths) |
| [config.rule](changes/schema-config.rule.md) | output: modified (1 paths) |
| [config.rules](changes/schema-config.rules.md) | output: modified (1 paths) |
| [config.table](changes/schema-config.table.md) | output: modified (1 paths) |
| [config.update\_from\_design](changes/schema-config.update_from_design.md) | output: modified (1 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | input: modified (2 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | input: modified (1 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (1 paths) |
| [drawing.export](changes/schema-drawing.export.md) | output: modified (1 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (1 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (10 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (1 paths) |
| [file.export\_view\_dxf](changes/schema-file.export_view_dxf.md) | input: modified (1 paths) |
| [form.edit](changes/schema-form.edit.md) | output: modified (3 paths) |
| [form.edit\_face](changes/schema-form.edit_face.md) | output: modified (3 paths) |
| [form.edit\_face.move](changes/schema-form.edit_face.move.md) | output: modified (3 paths) |
| [form.extrude](changes/schema-form.extrude.md) | output: modified (3 paths) |
| [form.pipe](changes/schema-form.pipe.md) | input: modified (3 paths), output: modified (3 paths) |
| [form.prototype.close](changes/schema-form.prototype.close.md) | output: modified (3 paths) |
| [form.prototype.create](changes/schema-form.prototype.create.md) | output: modified (3 paths) |
| [form.prototype.detach\_surface](changes/schema-form.prototype.detach_surface.md) | output: modified (3 paths) |
| [form.prototype.extrude\_drag](changes/schema-form.prototype.extrude_drag.md) | output: modified (3 paths) |
| [form.prototype.freeze](changes/schema-form.prototype.freeze.md) | output: modified (3 paths) |
| [form.prototype.insert\_edge](changes/schema-form.prototype.insert_edge.md) | output: modified (3 paths) |
| [form.prototype.insert\_loop](changes/schema-form.prototype.insert_loop.md) | output: modified (3 paths) |
| [form.prototype.insert\_points](changes/schema-form.prototype.insert_points.md) | output: modified (3 paths) |
| [form.prototype.inspect](changes/schema-form.prototype.inspect.md) | output: modified (3 paths) |
| [form.prototype.isolate](changes/schema-form.prototype.isolate.md) | output: modified (3 paths) |
| [form.prototype.make\_circular](changes/schema-form.prototype.make_circular.md) | output: modified (3 paths) |
| [form.prototype.make\_symmetric](changes/schema-form.prototype.make_symmetric.md) | output: modified (3 paths) |
| [form.prototype.match](changes/schema-form.prototype.match.md) | output: modified (3 paths) |
| [form.prototype.parameters](changes/schema-form.prototype.parameters.md) | output: modified (3 paths) |
| [form.prototype.project](changes/schema-form.prototype.project.md) | output: modified (3 paths) |
| [form.prototype.pull](changes/schema-form.prototype.pull.md) | output: modified (3 paths) |
| [form.prototype.quality](changes/schema-form.prototype.quality.md) | output: modified (3 paths) |
| [form.prototype.redo](changes/schema-form.prototype.redo.md) | output: modified (3 paths) |
| [form.prototype.refine](changes/schema-form.prototype.refine.md) | output: modified (3 paths) |
| [form.prototype.set\_surface\_vertices](changes/schema-form.prototype.set_surface_vertices.md) | output: modified (3 paths) |
| [form.prototype.set\_vertices](changes/schema-form.prototype.set_vertices.md) | output: modified (3 paths) |
| [form.prototype.smooth](changes/schema-form.prototype.smooth.md) | output: modified (3 paths) |
| [form.prototype.symmetry](changes/schema-form.prototype.symmetry.md) | output: modified (3 paths) |
| [form.prototype.tool.apply](changes/schema-form.prototype.tool.apply.md) | output: modified (3 paths) |
| [form.prototype.tool.begin](changes/schema-form.prototype.tool.begin.md) | output: modified (3 paths) |
| [form.prototype.tool.cancel](changes/schema-form.prototype.tool.cancel.md) | output: modified (3 paths) |
| [form.prototype.tool.preview](changes/schema-form.prototype.tool.preview.md) | input: modified (5 paths), output: modified (3 paths) |
| [form.prototype.topology](changes/schema-form.prototype.topology.md) | output: modified (3 paths) |
| [form.prototype.transform](changes/schema-form.prototype.transform.md) | output: modified (3 paths) |
| [form.prototype.undo](changes/schema-form.prototype.undo.md) | output: modified (3 paths) |
| [form.prototype.unweld](changes/schema-form.prototype.unweld.md) | output: modified (3 paths) |
| [form.prototype.weld](changes/schema-form.prototype.weld.md) | output: modified (3 paths) |
| [form.surface](changes/schema-form.surface.md) | output: modified (3 paths) |
| [frame.rotate\_member](changes/schema-frame.rotate_member.md) | input: modified (5 paths) |
| [inspect.curvature\_comb](changes/schema-inspect.curvature_comb.md) | input: modified (1 paths), output: modified (2 paths) |
| [inspect.holes](changes/schema-inspect.holes.md) | output: modified (2 paths) |
| [inspect.machinability](changes/schema-inspect.machinability.md) | output: modified (1 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | input: modified (1 paths), output: modified (5 paths) |
| [inspect.minimum\_radius](changes/schema-inspect.minimum_radius.md) | input: modified (1 paths), output: modified (2 paths) |
| [inspect.section](changes/schema-inspect.section.md) | input: modified (5 paths), output: modified (2 paths) |
| [inspect.section.list](changes/schema-inspect.section.list.md) | output: modified (4 paths) |
| [inspect.section.show](changes/schema-inspect.section.show.md) | input: modified (1 paths), output: modified (2 paths) |
| [joint.drive](changes/schema-joint.drive.md) | output: modified (4 paths) |
| [joint.dynamics](changes/schema-joint.dynamics.md) | input: modified (4 paths), output: modified (4 paths) |
| [joint.find\_limits](changes/schema-joint.find_limits.md) | output: modified (2 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | output: modified (4 paths) |
| [joint.list](changes/schema-joint.list.md) | output: modified (4 paths) |
| [joint.reach](changes/schema-joint.reach.md) | output: modified (4 paths) |
| [joint.sweep](changes/schema-joint.sweep.md) | output: modified (2 paths) |
| [library.entry.favorite](changes/schema-library.entry.favorite.md) | input: modified (1 paths) |
| [material.create](changes/schema-material.create.md) | input: modified (1 paths) |
| [material.edit](changes/schema-material.edit.md) | input: modified (1 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | input: modified (1 paths) |
| [motion.export](changes/schema-motion.export.md) | output: modified (1 paths) |
| [motion.export\_animation](changes/schema-motion.export_animation.md) | output: modified (2 paths) |
| [parameters.change](changes/schema-parameters.change.md) | output: modified (2 paths) |
| [parameters.users](changes/schema-parameters.users.md) | output: modified (1 paths) |
| [pointcloud.deviation](changes/schema-pointcloud.deviation.md) | input: modified (8 paths), output: modified (8 paths) |
| [route.check](changes/schema-route.check.md) | input: modified (5 paths), output: modified (6 paths) |
| [select.set](changes/schema-select.set.md) | input: modified (1 paths) |
| [selection.delete](changes/schema-selection.delete.md) | input: modified (1 paths), output: modified (1 paths) |
| [selection.get](changes/schema-selection.get.md) | output: modified (2 paths) |
| [sketch.arc.center\_point](changes/schema-sketch.arc.center_point.md) | output: modified (4 paths) |
| [sketch.delete](changes/schema-sketch.delete.md) | output: modified (1 paths) |
| [sketch.include\_3d](changes/schema-sketch.include_3d.md) | output: modified (1 paths) |
| [sketch.intersect](changes/schema-sketch.intersect.md) | output: modified (1 paths) |
| [sketch.offset](changes/schema-sketch.offset.md) | input: modified (1 paths) |
| [sketch.pattern.circular](changes/schema-sketch.pattern.circular.md) | output: modified (2 paths) |
| [sketch.pattern.rectangular](changes/schema-sketch.pattern.rectangular.md) | output: modified (2 paths) |
| [sketch.project](changes/schema-sketch.project.md) | output: modified (1 paths) |
| [solid.chamfer](changes/schema-solid.chamfer.md) | input: modified (1 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (2 paths) |
| [solid.parting\_draft](changes/schema-solid.parting_draft.md) | input: modified (3 paths) |
| [surface.boundary](changes/schema-surface.boundary.md) | input: modified (3 paths) |
| [surface.chamfer](changes/schema-surface.chamfer.md) | input: modified (6 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (1 paths) |
| [surface.fillet](changes/schema-surface.fillet.md) | input: modified (7 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (3 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (1 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (1 paths) |
| [view.normal\_to](changes/schema-view.normal_to.md) | input: modified (1 paths) |
