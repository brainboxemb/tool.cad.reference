{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.52.0",
  "title": "SolidCraft 0.52.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.52.0/changes-from-0.50.0.json)

## Registry changes from 0.50.0

64 added · 0 removed · 83 changed · 847 unchanged.

### Registry: added (64)

| Command | Change summary |
| --- | --- |
| [body.edge\_lines](changes/registry-body.edge_lines.md) | New native record |
| [component.activate.parent](changes/registry-component.activate.parent.md) | New native record |
| [document.close](changes/registry-document.close.md) | New native record |
| [drawing.hole\_callout.planned](changes/registry-drawing.hole_callout.planned.md) | New native record |
| [file.stl\_to\_step](changes/registry-file.stl_to_step.md) | New native record |
| [form.blend.export](changes/registry-form.blend.export.md) | New native record |
| [form.blend.import](changes/registry-form.blend.import.md) | New native record |
| [form.edit](changes/registry-form.edit.md) | New native record |
| [form.pipe](changes/registry-form.pipe.md) | New native record |
| [form.prototype.close](changes/registry-form.prototype.close.md) | New native record |
| [form.prototype.commit](changes/registry-form.prototype.commit.md) | New native record |
| [form.prototype.create](changes/registry-form.prototype.create.md) | New native record |
| [form.prototype.extrude\_drag](changes/registry-form.prototype.extrude_drag.md) | New native record |
| [form.prototype.finish\_options](changes/registry-form.prototype.finish_options.md) | New native record |
| [form.prototype.insert\_edge](changes/registry-form.prototype.insert_edge.md) | New native record |
| [form.prototype.insert\_loop](changes/registry-form.prototype.insert_loop.md) | New native record |
| [form.prototype.insert\_points](changes/registry-form.prototype.insert_points.md) | New native record |
| [form.prototype.inspect](changes/registry-form.prototype.inspect.md) | New native record |
| [form.prototype.match](changes/registry-form.prototype.match.md) | New native record |
| [form.prototype.parameters](changes/registry-form.prototype.parameters.md) | New native record |
| [form.prototype.project](changes/registry-form.prototype.project.md) | New native record |
| [form.prototype.quality](changes/registry-form.prototype.quality.md) | New native record |
| [form.prototype.redo](changes/registry-form.prototype.redo.md) | New native record |
| [form.prototype.refine](changes/registry-form.prototype.refine.md) | New native record |
| [form.prototype.set\_surface\_vertices](changes/registry-form.prototype.set_surface_vertices.md) | New native record |
| [form.prototype.set\_vertices](changes/registry-form.prototype.set_vertices.md) | New native record |
| [form.prototype.symmetry](changes/registry-form.prototype.symmetry.md) | New native record |
| [form.prototype.tool.apply](changes/registry-form.prototype.tool.apply.md) | New native record |
| [form.prototype.tool.begin](changes/registry-form.prototype.tool.begin.md) | New native record |
| [form.prototype.tool.cancel](changes/registry-form.prototype.tool.cancel.md) | New native record |
| [form.prototype.tool.preview](changes/registry-form.prototype.tool.preview.md) | New native record |
| [form.prototype.topology](changes/registry-form.prototype.topology.md) | New native record |
| [form.prototype.transform](changes/registry-form.prototype.transform.md) | New native record |
| [form.prototype.undo](changes/registry-form.prototype.undo.md) | New native record |
| [form.prototype.unweld](changes/registry-form.prototype.unweld.md) | New native record |
| [form.prototype.validate](changes/registry-form.prototype.validate.md) | New native record |
| [form.prototype.weld](changes/registry-form.prototype.weld.md) | New native record |
| [form.refined\_weld](changes/registry-form.refined_weld.md) | New native record |
| [form.refined\_weld.remove](changes/registry-form.refined_weld.remove.md) | New native record |
| [form.repair](changes/registry-form.repair.md) | New native record |
| [form.surface](changes/registry-form.surface.md) | New native record |
| [frame.cope](changes/registry-frame.cope.md) | New native record |
| [frame.export\_cope\_dxf](changes/registry-frame.export_cope_dxf.md) | New native record |
| [inspect.socket\_reach](changes/registry-inspect.socket_reach.md) | New native record |
| [mesh.section\_stack](changes/registry-mesh.section_stack.md) | New native record |
| [plugin.preview](changes/registry-plugin.preview.md) | New native record |
| [scan.align](changes/registry-scan.align.md) | New native record |
| [shaft\_spline.insert](changes/registry-shaft_spline.insert.md) | New native record |
| [sheet.corner\_join](changes/registry-sheet.corner_join.md) | New native record |
| [sheet.hardware](changes/registry-sheet.hardware.md) | New native record |
| [sketch.constraint.horizontal](changes/registry-sketch.constraint.horizontal.md) | New native record |
| [sketch.constraint.vertical](changes/registry-sketch.constraint.vertical.md) | New native record |
| [sketch.crosshairs](changes/registry-sketch.crosshairs.md) | New native record |
| [sketch.detach\_point](changes/registry-sketch.detach_point.md) | New native record |
| [sketch.unlink\_curve\_group](changes/registry-sketch.unlink_curve_group.md) | New native record |
| [solid.dogbone](changes/registry-solid.dogbone.md) | New native record |
| [solid.finger\_joint](changes/registry-solid.finger_joint.md) | New native record |
| [solid.transform\_face](changes/registry-solid.transform_face.md) | New native record |
| [surface.chamfer](changes/registry-surface.chamfer.md) | New native record |
| [surface.morph](changes/registry-surface.morph.md) | New native record |
| [tab.view.collapse](changes/registry-tab.view.collapse.md) | New native record |
| [view.frame](changes/registry-view.frame.md) | New native record |
| [weld.create](changes/registry-weld.create.md) | New native record |
| [weld.delete](changes/registry-weld.delete.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (83)

| Command | Change summary |
| --- | --- |
| [appearance.list](changes/registry-appearance.list.md) | params |
| [assembly.bom](changes/registry-assembly.bom.md) | params |
| [assembly.constraint.create](changes/registry-assembly.constraint.create.md) | params |
| [browser.visibility](changes/registry-browser.visibility.md) | params |
| [canvas.to\_sketch](changes/registry-canvas.to_sketch.md) | params |
| [component.links](changes/registry-component.links.md) | params |
| [component.list](changes/registry-component.list.md) | params |
| [component.metadata](changes/registry-component.metadata.md) | params |
| [component.metadata.set](changes/registry-component.metadata.set.md) | params |
| [component.relink](changes/registry-component.relink.md) | params |
| [component.update\_links](changes/registry-component.update_links.md) | params |
| [config.column](changes/registry-config.column.md) | params |
| [config.configure](changes/registry-config.configure.md) | params |
| [config.table](changes/registry-config.table.md) | params |
| [construct.axis.normal\_to\_face](changes/registry-construct.axis.normal_to_face.md) | label, params |
| [construct.plane.at\_angle](changes/registry-construct.plane.at_angle.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [drawing.balloon.add](changes/registry-drawing.balloon.add.md) | params |
| [drawing.balloon.inspect](changes/registry-drawing.balloon.inspect.md) | params |
| [drawing.create](changes/registry-drawing.create.md) | params |
| [drawing.export](changes/registry-drawing.export.md) | params |
| [drawing.hole\_callout](changes/registry-drawing.hole_callout.md) | disabled\_reason, enabled, icon, panel, params, planned, tab |
| [drawing.note.add](changes/registry-drawing.note.add.md) | params |
| [drawing.print](changes/registry-drawing.print.md) | params |
| [drawing.status](changes/registry-drawing.status.md) | params |
| [drawing.template.save](changes/registry-drawing.template.save.md) | params |
| [drawing.view.base](changes/registry-drawing.view.base.md) | params |
| [drawing.view.edit](changes/registry-drawing.view.edit.md) | params |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params |
| [drawing.view.section](changes/registry-drawing.view.section.md) | params |
| [drawing.view.snapshot](changes/registry-drawing.view.snapshot.md) | params |
| [edit.checkpoint](changes/registry-edit.checkpoint.md) | params |
| [expr.evaluate](changes/registry-expr.evaluate.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_view\_dxf](changes/registry-file.export_view_dxf.md) | params |
| [file.send\_to\_slicer](changes/registry-file.send_to_slicer.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [inspect.measure](changes/registry-inspect.measure.md) | params |
| [joint.create](changes/registry-joint.create.md) | params |
| [joint.origin](changes/registry-joint.origin.md) | params |
| [mesh.convert](changes/registry-mesh.convert.md) | params |
| [occurrence.properties](changes/registry-occurrence.properties.md) | params |
| [parameters.change](changes/registry-parameters.change.md) | params |
| [parameters.list](changes/registry-parameters.list.md) | params |
| [parts.seats](changes/registry-parts.seats.md) | params |
| [plugin.install](changes/registry-plugin.install.md) | params |
| [pointcloud.edit](changes/registry-pointcloud.edit.md) | params |
| [pointcloud.insert](changes/registry-pointcloud.insert.md) | params |
| [pointcloud.list](changes/registry-pointcloud.list.md) | params |
| [pointcloud.reload](changes/registry-pointcloud.reload.md) | params |
| [sheet.export\_dxf](changes/registry-sheet.export_dxf.md) | params |
| [sheet.flange](changes/registry-sheet.flange.md) | params |
| [sheet.manage\_rules](changes/registry-sheet.manage_rules.md) | params |
| [sketch.constraint.coincident](changes/registry-sketch.constraint.coincident.md) | params |
| [sketch.drawing\_bounds](changes/registry-sketch.drawing_bounds.md) | params |
| [sketch.edit\_text](changes/registry-sketch.edit_text.md) | params |
| [sketch.insert\_dxf](changes/registry-sketch.insert_dxf.md) | params |
| [sketch.insert\_svg](changes/registry-sketch.insert_svg.md) | params |
| [sketch.rectangle.center](changes/registry-sketch.rectangle.center.md) | params |
| [sketch.rectangle.two\_point](changes/registry-sketch.rectangle.two_point.md) | params |
| [sketch.text](changes/registry-sketch.text.md) | params |
| [solid.cell\_grid](changes/registry-solid.cell_grid.md) | params |
| [solid.coil](changes/registry-solid.coil.md) | params |
| [solid.emboss](changes/registry-solid.emboss.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.fillet](changes/registry-solid.fillet.md) | params |
| [solid.mirror](changes/registry-solid.mirror.md) | params |
| [solid.move](changes/registry-solid.move.md) | params |
| [solid.pattern.circular](changes/registry-solid.pattern.circular.md) | params |
| [solid.pattern.path](changes/registry-solid.pattern.path.md) | params |
| [solid.pattern.rectangular](changes/registry-solid.pattern.rectangular.md) | params |
| [solid.pipe](changes/registry-solid.pipe.md) | params |
| [solid.split\_body](changes/registry-solid.split_body.md) | params |
| [solid.split\_face](changes/registry-solid.split_face.md) | params |
| [solid.thread](changes/registry-solid.thread.md) | params |
| [surface.extend](changes/registry-surface.extend.md) | params |
| [surface.extrude](changes/registry-surface.extrude.md) | params |
| [surface.fillet](changes/registry-surface.fillet.md) | disabled\_reason, enabled, params, planned |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [tab.view.list](changes/registry-tab.view.list.md) | params |
| [timeline.move\_many](changes/registry-timeline.move_many.md) | params |
| [view.apply](changes/registry-view.apply.md) | params |
| [view.ground\_shadow](changes/registry-view.ground_shadow.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.52.0/schema-changes-from-0.50.0.json)

## Typed schema changes from 0.50.0

64 added · 0 removed · 151 changed · 779 unchanged.

### Typed schema: added (64)

| Command | Change summary |
| --- | --- |
| [body.edge\_lines](changes/schema-body.edge_lines.md) | New native record |
| [component.activate.parent](changes/schema-component.activate.parent.md) | New native record |
| [document.close](changes/schema-document.close.md) | New native record |
| [drawing.hole\_callout.planned](changes/schema-drawing.hole_callout.planned.md) | New native record |
| [file.stl\_to\_step](changes/schema-file.stl_to_step.md) | New native record |
| [form.blend.export](changes/schema-form.blend.export.md) | New native record |
| [form.blend.import](changes/schema-form.blend.import.md) | New native record |
| [form.edit](changes/schema-form.edit.md) | New native record |
| [form.pipe](changes/schema-form.pipe.md) | New native record |
| [form.prototype.close](changes/schema-form.prototype.close.md) | New native record |
| [form.prototype.commit](changes/schema-form.prototype.commit.md) | New native record |
| [form.prototype.create](changes/schema-form.prototype.create.md) | New native record |
| [form.prototype.extrude\_drag](changes/schema-form.prototype.extrude_drag.md) | New native record |
| [form.prototype.finish\_options](changes/schema-form.prototype.finish_options.md) | New native record |
| [form.prototype.insert\_edge](changes/schema-form.prototype.insert_edge.md) | New native record |
| [form.prototype.insert\_loop](changes/schema-form.prototype.insert_loop.md) | New native record |
| [form.prototype.insert\_points](changes/schema-form.prototype.insert_points.md) | New native record |
| [form.prototype.inspect](changes/schema-form.prototype.inspect.md) | New native record |
| [form.prototype.match](changes/schema-form.prototype.match.md) | New native record |
| [form.prototype.parameters](changes/schema-form.prototype.parameters.md) | New native record |
| [form.prototype.project](changes/schema-form.prototype.project.md) | New native record |
| [form.prototype.quality](changes/schema-form.prototype.quality.md) | New native record |
| [form.prototype.redo](changes/schema-form.prototype.redo.md) | New native record |
| [form.prototype.refine](changes/schema-form.prototype.refine.md) | New native record |
| [form.prototype.set\_surface\_vertices](changes/schema-form.prototype.set_surface_vertices.md) | New native record |
| [form.prototype.set\_vertices](changes/schema-form.prototype.set_vertices.md) | New native record |
| [form.prototype.symmetry](changes/schema-form.prototype.symmetry.md) | New native record |
| [form.prototype.tool.apply](changes/schema-form.prototype.tool.apply.md) | New native record |
| [form.prototype.tool.begin](changes/schema-form.prototype.tool.begin.md) | New native record |
| [form.prototype.tool.cancel](changes/schema-form.prototype.tool.cancel.md) | New native record |
| [form.prototype.tool.preview](changes/schema-form.prototype.tool.preview.md) | New native record |
| [form.prototype.topology](changes/schema-form.prototype.topology.md) | New native record |
| [form.prototype.transform](changes/schema-form.prototype.transform.md) | New native record |
| [form.prototype.undo](changes/schema-form.prototype.undo.md) | New native record |
| [form.prototype.unweld](changes/schema-form.prototype.unweld.md) | New native record |
| [form.prototype.validate](changes/schema-form.prototype.validate.md) | New native record |
| [form.prototype.weld](changes/schema-form.prototype.weld.md) | New native record |
| [form.refined\_weld](changes/schema-form.refined_weld.md) | New native record |
| [form.refined\_weld.remove](changes/schema-form.refined_weld.remove.md) | New native record |
| [form.repair](changes/schema-form.repair.md) | New native record |
| [form.surface](changes/schema-form.surface.md) | New native record |
| [frame.cope](changes/schema-frame.cope.md) | New native record |
| [frame.export\_cope\_dxf](changes/schema-frame.export_cope_dxf.md) | New native record |
| [inspect.socket\_reach](changes/schema-inspect.socket_reach.md) | New native record |
| [mesh.section\_stack](changes/schema-mesh.section_stack.md) | New native record |
| [plugin.preview](changes/schema-plugin.preview.md) | New native record |
| [scan.align](changes/schema-scan.align.md) | New native record |
| [shaft\_spline.insert](changes/schema-shaft_spline.insert.md) | New native record |
| [sheet.corner\_join](changes/schema-sheet.corner_join.md) | New native record |
| [sheet.hardware](changes/schema-sheet.hardware.md) | New native record |
| [sketch.constraint.horizontal](changes/schema-sketch.constraint.horizontal.md) | New native record |
| [sketch.constraint.vertical](changes/schema-sketch.constraint.vertical.md) | New native record |
| [sketch.crosshairs](changes/schema-sketch.crosshairs.md) | New native record |
| [sketch.detach\_point](changes/schema-sketch.detach_point.md) | New native record |
| [sketch.unlink\_curve\_group](changes/schema-sketch.unlink_curve_group.md) | New native record |
| [solid.dogbone](changes/schema-solid.dogbone.md) | New native record |
| [solid.finger\_joint](changes/schema-solid.finger_joint.md) | New native record |
| [solid.transform\_face](changes/schema-solid.transform_face.md) | New native record |
| [surface.chamfer](changes/schema-surface.chamfer.md) | New native record |
| [surface.morph](changes/schema-surface.morph.md) | New native record |
| [tab.view.collapse](changes/schema-tab.view.collapse.md) | New native record |
| [view.frame](changes/schema-view.frame.md) | New native record |
| [weld.create](changes/schema-weld.create.md) | New native record |
| [weld.delete](changes/schema-weld.delete.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (151)

| Command | Change summary |
| --- | --- |
| [appearance.assign](changes/schema-appearance.assign.md) | input: modified (3 paths) |
| [appearance.chain](changes/schema-appearance.chain.md) | input: modified (1 paths) |
| [appearance.copy](changes/schema-appearance.copy.md) | input: modified (1 paths) |
| [appearance.list](changes/schema-appearance.list.md) | input: modified (2 paths), output: modified (1 paths) |
| [appearance.paste](changes/schema-appearance.paste.md) | input: modified (3 paths) |
| [appearance.pick\_up](changes/schema-appearance.pick_up.md) | input: modified (1 paths) |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | input: modified (6 paths), output: modified (1 paths) |
| [assembly.constraint.edit](changes/schema-assembly.constraint.edit.md) | input: modified (1 paths), output: modified (3 paths) |
| [assembly.mass\_properties](changes/schema-assembly.mass_properties.md) | output: modified (1 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | input: modified (1 paths) |
| [canvas.to\_sketch](changes/schema-canvas.to_sketch.md) | input: modified (3 paths) |
| [component.activate](changes/schema-component.activate.md) | output: modified (1 paths) |
| [component.metadata](changes/schema-component.metadata.md) | output: modified (2 paths) |
| [component.metadata.set](changes/schema-component.metadata.set.md) | input: modified (1 paths), output: modified (2 paths) |
| [component.relink](changes/schema-component.relink.md) | output: modified (6 paths) |
| [config.activate](changes/schema-config.activate.md) | output: modified (1 paths) |
| [config.column](changes/schema-config.column.md) | input: modified (6 paths), output: modified (1 paths) |
| [config.configure](changes/schema-config.configure.md) | input: modified (5 paths), output: modified (1 paths) |
| [config.preview](changes/schema-config.preview.md) | output: modified (1 paths) |
| [config.row](changes/schema-config.row.md) | input: modified (1 paths), output: modified (1 paths) |
| [config.rule](changes/schema-config.rule.md) | output: modified (1 paths) |
| [config.rules](changes/schema-config.rules.md) | output: modified (1 paths) |
| [config.table](changes/schema-config.table.md) | output: modified (1 paths) |
| [config.update\_from\_design](changes/schema-config.update_from_design.md) | output: modified (2 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (5 paths) |
| [diagnostics.crash\_reports](changes/schema-diagnostics.crash_reports.md) | output: modified (4 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (1 paths) |
| [document.inspect](changes/schema-document.inspect.md) | output: modified (2 paths) |
| [drawing.balloon.add](changes/schema-drawing.balloon.add.md) | input: modified (2 paths) |
| [drawing.create](changes/schema-drawing.create.md) | input: modified (1 paths) |
| [drawing.export](changes/schema-drawing.export.md) | output: modified (5 paths) |
| [drawing.hole\_callout](changes/schema-drawing.hole_callout.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [drawing.note.add](changes/schema-drawing.note.add.md) | input: modified (2 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (5 paths) |
| [drawing.view.base](changes/schema-drawing.view.base.md) | input: modified (4 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (5 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (12 paths) |
| [drawing.view.section](changes/schema-drawing.view.section.md) | input: modified (1 paths) |
| [drawing.view.snapshot](changes/schema-drawing.view.snapshot.md) | input: modified (4 paths) |
| [edit.checkpoint](changes/schema-edit.checkpoint.md) | output: modified (1 paths) |
| [edit.restore\_checkpoint](changes/schema-edit.restore_checkpoint.md) | output: modified (1 paths) |
| [expr.evaluate](changes/schema-expr.evaluate.md) | input: modified (2 paths), output: modified (2 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (2 paths), output: modified (4 paths) |
| [file.export\_view\_dxf](changes/schema-file.export_view_dxf.md) | input: modified (4 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (1 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | output: modified (2 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | input: modified (3 paths), output: modified (4 paths) |
| [joint.as\_built](changes/schema-joint.as_built.md) | input: modified (4 paths), output: modified (1 paths) |
| [joint.cam](changes/schema-joint.cam.md) | input: modified (3 paths) |
| [joint.create](changes/schema-joint.create.md) | input: modified (4 paths), output: modified (1 paths) |
| [joint.edit](changes/schema-joint.edit.md) | input: modified (4 paths), output: modified (3 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | output: modified (14 paths) |
| [joint.origin](changes/schema-joint.origin.md) | input: modified (11 paths) |
| [model.threads](changes/schema-model.threads.md) | output: modified (3 paths) |
| [motion.trace.keep](changes/schema-motion.trace.keep.md) | input: modified (4 paths) |
| [occurrence.properties](changes/schema-occurrence.properties.md) | output: modified (3 paths) |
| [panel.list](changes/schema-panel.list.md) | output: modified (2 paths) |
| [parameters.add](changes/schema-parameters.add.md) | input: modified (1 paths), output: modified (1 paths) |
| [parameters.change](changes/schema-parameters.change.md) | input: modified (1 paths), output: modified (2 paths) |
| [parameters.list](changes/schema-parameters.list.md) | input: modified (1 paths), output: modified (5 paths) |
| [plugin.check](changes/schema-plugin.check.md) | output: modified (5 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (16 paths) |
| [plugin.install](changes/schema-plugin.install.md) | input: modified (6 paths), output: modified (18 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (14 paths) |
| [plugin.run](changes/schema-plugin.run.md) | input: modified (1 paths) |
| [pointcloud.edit](changes/schema-pointcloud.edit.md) | input: modified (3 paths) |
| [pointcloud.insert](changes/schema-pointcloud.insert.md) | input: modified (2 paths) |
| [pointcloud.list](changes/schema-pointcloud.list.md) | output: modified (2 paths) |
| [render.camera.fit](changes/schema-render.camera.fit.md) | output: modified (2 paths) |
| [render.camera.get](changes/schema-render.camera.get.md) | output: modified (2 paths) |
| [render.camera.set](changes/schema-render.camera.set.md) | input: modified (3 paths), output: modified (2 paths) |
| [render.coat.bind](changes/schema-render.coat.bind.md) | input: modified (2 paths) |
| [render.settings.apply](changes/schema-render.settings.apply.md) | output: modified (2 paths) |
| [sheet.export\_dxf](changes/schema-sheet.export_dxf.md) | input: modified (5 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (6 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | output: modified (3 paths) |
| [sheet.manage\_rules](changes/schema-sheet.manage_rules.md) | input: modified (3 paths), output: modified (5 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | input: modified (1 paths) |
| [sheet.rules](changes/schema-sheet.rules.md) | output: modified (5 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | input: modified (1 paths) |
| [sketch.constraint.coincident](changes/schema-sketch.constraint.coincident.md) | output: modified (1 paths) |
| [sketch.constraint.collinear](changes/schema-sketch.constraint.collinear.md) | output: modified (1 paths) |
| [sketch.constraint.concentric](changes/schema-sketch.constraint.concentric.md) | output: modified (1 paths) |
| [sketch.constraint.horizontal\_vertical](changes/schema-sketch.constraint.horizontal_vertical.md) | output: modified (1 paths) |
| [sketch.constraint.midpoint](changes/schema-sketch.constraint.midpoint.md) | output: modified (1 paths) |
| [sketch.constraint.parallel](changes/schema-sketch.constraint.parallel.md) | output: modified (1 paths) |
| [sketch.constraint.perpendicular](changes/schema-sketch.constraint.perpendicular.md) | output: modified (1 paths) |
| [sketch.dimension](changes/schema-sketch.dimension.md) | input: modified (2 paths) |
| [sketch.drawing\_bounds](changes/schema-sketch.drawing_bounds.md) | input: modified (2 paths), output: modified (3 paths) |
| [sketch.edit\_text](changes/schema-sketch.edit_text.md) | input: modified (20 paths), output: modified (2 paths) |
| [sketch.insert\_dxf](changes/schema-sketch.insert_dxf.md) | input: modified (4 paths) |
| [sketch.insert\_svg](changes/schema-sketch.insert_svg.md) | input: modified (3 paths) |
| [sketch.rectangle.center](changes/schema-sketch.rectangle.center.md) | input: modified (1 paths) |
| [sketch.rectangle.two\_point](changes/schema-sketch.rectangle.two_point.md) | input: modified (1 paths) |
| [sketch.text](changes/schema-sketch.text.md) | input: modified (10 paths), output: modified (2 paths) |
| [sketch.toggle\_driven](changes/schema-sketch.toggle_driven.md) | input: modified (2 paths), output: modified (1 paths) |
| [solid.align](changes/schema-solid.align.md) | input: modified (4 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | input: modified (17 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (8 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | input: modified (2 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (15 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (2 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | input: modified (2 paths) |
| [solid.move](changes/schema-solid.move.md) | input: modified (3 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (2 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: modified (8 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: modified (6 paths) |
| [solid.pipe](changes/schema-solid.pipe.md) | input: modified (8 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | input: modified (2 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (8 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | input: modified (3 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (1 paths) |
| [solid.thread](changes/schema-solid.thread.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [surface.extend](changes/schema-surface.extend.md) | input: modified (4 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (6 paths) |
| [surface.fillet](changes/schema-surface.fillet.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (1 paths) |
| [surface.patch](changes/schema-surface.patch.md) | input: modified (1 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (1 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (1 paths) |
| [tab.view.activate](changes/schema-tab.view.activate.md) | output: modified (1 paths) |
| [tab.view.beside](changes/schema-tab.view.beside.md) | output: modified (1 paths) |
| [tab.view.close](changes/schema-tab.view.close.md) | output: modified (1 paths) |
| [tab.view.close\_others](changes/schema-tab.view.close_others.md) | output: modified (1 paths) |
| [tab.view.close\_right](changes/schema-tab.view.close_right.md) | output: modified (1 paths) |
| [tab.view.duplicate](changes/schema-tab.view.duplicate.md) | output: modified (1 paths) |
| [tab.view.equal\_sizes](changes/schema-tab.view.equal_sizes.md) | output: modified (1 paths) |
| [tab.view.layout](changes/schema-tab.view.layout.md) | output: modified (1 paths) |
| [tab.view.list](changes/schema-tab.view.list.md) | output: modified (1 paths) |
| [tab.view.move](changes/schema-tab.view.move.md) | output: modified (1 paths) |
| [tab.view.open](changes/schema-tab.view.open.md) | output: modified (1 paths) |
| [tab.view.pop\_out](changes/schema-tab.view.pop_out.md) | output: modified (1 paths) |
| [tab.view.rename](changes/schema-tab.view.rename.md) | output: modified (1 paths) |
| [tab.view.reopen](changes/schema-tab.view.reopen.md) | output: modified (1 paths) |
| [tab.view.reset\_cameras](changes/schema-tab.view.reset_cameras.md) | output: modified (1 paths) |
| [timeline.inspect](changes/schema-timeline.inspect.md) | output: modified (2 paths) |
| [timeline.move\_many](changes/schema-timeline.move_many.md) | input: modified (2 paths), output: modified (2 paths) |
| [timeline.redefine](changes/schema-timeline.redefine.md) | input: modified (2 paths) |
| [view.apply](changes/schema-view.apply.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.back](changes/schema-view.back.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.bottom](changes/schema-view.bottom.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.front](changes/schema-view.front.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.ground\_shadow](changes/schema-view.ground_shadow.md) | input: modified (5 paths), output: modified (5 paths) |
| [view.isometric](changes/schema-view.isometric.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.left](changes/schema-view.left.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.navigate](changes/schema-view.navigate.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.normal\_to](changes/schema-view.normal_to.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.right](changes/schema-view.right.md) | input: modified (2 paths), output: modified (2 paths) |
| [view.save](changes/schema-view.save.md) | input: modified (2 paths) |
| [view.set\_home](changes/schema-view.set_home.md) | input: modified (2 paths) |
| [view.top](changes/schema-view.top.md) | input: modified (2 paths), output: modified (2 paths) |
