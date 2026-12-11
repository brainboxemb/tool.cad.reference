{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.61.0",
  "title": "SolidCraft 0.61.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.61.0/changes-from-0.57.0.json)

## Registry changes from 0.57.0

54 added · 0 removed · 93 changed · 997 unchanged.

### Registry: added (54)

| Command | Change summary |
| --- | --- |
| [annotation.begin](changes/registry-annotation.begin.md) | New native record |
| [annotation.cancel](changes/registry-annotation.cancel.md) | New native record |
| [annotation.check](changes/registry-annotation.check.md) | New native record |
| [annotation.choices](changes/registry-annotation.choices.md) | New native record |
| [annotation.datum.add](changes/registry-annotation.datum.add.md) | New native record |
| [annotation.datum.delete](changes/registry-annotation.datum.delete.md) | New native record |
| [annotation.datum.edit](changes/registry-annotation.datum.edit.md) | New native record |
| [annotation.datum.inspect](changes/registry-annotation.datum.inspect.md) | New native record |
| [annotation.finish](changes/registry-annotation.finish.md) | New native record |
| [annotation.frame.add](changes/registry-annotation.frame.add.md) | New native record |
| [annotation.frame.delete](changes/registry-annotation.frame.delete.md) | New native record |
| [annotation.frame.edit](changes/registry-annotation.frame.edit.md) | New native record |
| [annotation.frame.inspect](changes/registry-annotation.frame.inspect.md) | New native record |
| [annotation.list](changes/registry-annotation.list.md) | New native record |
| [annotation.plane.add](changes/registry-annotation.plane.add.md) | New native record |
| [annotation.plane.delete](changes/registry-annotation.plane.delete.md) | New native record |
| [annotation.plane.edit](changes/registry-annotation.plane.edit.md) | New native record |
| [annotation.plane.list](changes/registry-annotation.plane.list.md) | New native record |
| [annotation.standard](changes/registry-annotation.standard.md) | New native record |
| [assemble.begin](changes/registry-assemble.begin.md) | New native record |
| [assemble.cancel](changes/registry-assemble.cancel.md) | New native record |
| [assemble.finish](changes/registry-assemble.finish.md) | New native record |
| [bend\_note.delete](changes/registry-bend_note.delete.md) | New native record |
| [bend\_note.list](changes/registry-bend_note.list.md) | New native record |
| [bend\_note.place](changes/registry-bend_note.place.md) | New native record |
| [body.triangle\_edges](changes/registry-body.triangle_edges.md) | New native record |
| [component.mirror](changes/registry-component.mirror.md) | New native record |
| [drawing.template.import](changes/registry-drawing.template.import.md) | New native record |
| [file.apps](changes/registry-file.apps.md) | New native record |
| [file.send\_to\_app](changes/registry-file.send_to_app.md) | New native record |
| [form.prototype.make\_symmetric](changes/registry-form.prototype.make_symmetric.md) | New native record |
| [inspect.face\_kernel\_info](changes/registry-inspect.face_kernel_info.md) | New native record |
| [inspect.surface\_types](changes/registry-inspect.surface_types.md) | New native record |
| [markup.add](changes/registry-markup.add.md) | New native record |
| [markup.delete](changes/registry-markup.delete.md) | New native record |
| [markup.edit](changes/registry-markup.edit.md) | New native record |
| [markup.image](changes/registry-markup.image.md) | New native record |
| [markup.list](changes/registry-markup.list.md) | New native record |
| [markup.reject](changes/registry-markup.reject.md) | New native record |
| [markup.reopen](changes/registry-markup.reopen.md) | New native record |
| [markup.reply](changes/registry-markup.reply.md) | New native record |
| [markup.resolve](changes/registry-markup.resolve.md) | New native record |
| [route.accept](changes/registry-route.accept.md) | New native record |
| [route.body](changes/registry-route.body.md) | New native record |
| [sheet.bend\_notes.add](changes/registry-sheet.bend_notes.add.md) | New native record |
| [sketch.dimension\_tolerance](changes/registry-sketch.dimension_tolerance.md) | New native record |
| [solid.wedge](changes/registry-solid.wedge.md) | New native record |
| [view.review](changes/registry-view.review.md) | New native record |
| [weld.execution\_class](changes/registry-weld.execution_class.md) | New native record |
| [weld.export](changes/registry-weld.export.md) | New native record |
| [weld.import\_points](changes/registry-weld.import_points.md) | New native record |
| [weld.size\_up\_to](changes/registry-weld.size_up_to.md) | New native record |
| [weld.status](changes/registry-weld.status.md) | New native record |
| [weld.symbol.place](changes/registry-weld.symbol.place.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (93)

| Command | Change summary |
| --- | --- |
| [appearance.assign](changes/registry-appearance.assign.md) | params |
| [appearance.list](changes/registry-appearance.list.md) | params |
| [assembly.mass\_properties](changes/registry-assembly.mass_properties.md) | params |
| [browser.visibility](changes/registry-browser.visibility.md) | params |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [component.properties](changes/registry-component.properties.md) | params |
| [config.configure](changes/registry-config.configure.md) | params |
| [config.row](changes/registry-config.row.md) | params |
| [construct.plane.along\_path](changes/registry-construct.plane.along_path.md) | params |
| [construct.plane.at\_angle](changes/registry-construct.plane.at_angle.md) | params |
| [construct.plane.offset](changes/registry-construct.plane.offset.md) | params |
| [construct.point.along\_path](changes/registry-construct.point.along_path.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [document.close](changes/registry-document.close.md) | params |
| [drawing.auto\_center\_mark.exclude](changes/registry-drawing.auto_center_mark.exclude.md) | params |
| [drawing.auto\_center\_mark.set](changes/registry-drawing.auto_center_mark.set.md) | params |
| [drawing.balloon.edit](changes/registry-drawing.balloon.edit.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | params |
| [drawing.dimension.from\_model](changes/registry-drawing.dimension.from_model.md) | params |
| [drawing.export](changes/registry-drawing.export.md) | params |
| [drawing.revision.delete](changes/registry-drawing.revision.delete.md) | params |
| [drawing.scene](changes/registry-drawing.scene.md) | params |
| [drawing.sheet.set](changes/registry-drawing.sheet.set.md) | params |
| [drawing.template.apply](changes/registry-drawing.template.apply.md) | params |
| [drawing.view.break](changes/registry-drawing.view.break.md) | disabled\_reason, params, planned |
| [drawing.view.edit](changes/registry-drawing.view.edit.md) | params |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params |
| [drawing.view.snapshot](changes/registry-drawing.view.snapshot.md) | params |
| [drawing.view.standard](changes/registry-drawing.view.standard.md) | params |
| [edit.restore\_checkpoint](changes/registry-edit.restore_checkpoint.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_sdf](changes/registry-file.export_sdf.md) | params |
| [file.import\_cache\_clear](changes/registry-file.import_cache_clear.md) | params |
| [file.send\_to\_slicer](changes/registry-file.send_to_slicer.md) | params |
| [form.prototype.commit](changes/registry-form.prototype.commit.md) | params |
| [form.prototype.finish\_options](changes/registry-form.prototype.finish_options.md) | params |
| [frame.end\_plate](changes/registry-frame.end_plate.md) | params |
| [frame.member](changes/registry-frame.member.md) | params |
| [inspect.section](changes/registry-inspect.section.md) | params |
| [motion.play](changes/registry-motion.play.md) | params |
| [note.add](changes/registry-note.add.md) | params |
| [note.list](changes/registry-note.list.md) | params |
| [occurrence.drag](changes/registry-occurrence.drag.md) | params |
| [parts.fastener](changes/registry-parts.fastener.md) | params |
| [parts.insert](changes/registry-parts.insert.md) | params |
| [render.library.preview](changes/registry-render.library.preview.md) | label |
| [route.check](changes/registry-route.check.md) | params |
| [route.create](changes/registry-route.create.md) | params |
| [route.edit](changes/registry-route.edit.md) | params |
| [route.list](changes/registry-route.list.md) | params |
| [scan.align](changes/registry-scan.align.md) | params |
| [sheet.flange](changes/registry-sheet.flange.md) | params |
| [sketch.blend\_curve](changes/registry-sketch.blend_curve.md) | params |
| [sketch.break](changes/registry-sketch.break.md) | params |
| [sketch.circle.two\_point](changes/registry-sketch.circle.two_point.md) | params |
| [sketch.dimension](changes/registry-sketch.dimension.md) | params |
| [sketch.export\_dxf](changes/registry-sketch.export_dxf.md) | params |
| [sketch.fillet](changes/registry-sketch.fillet.md) | params |
| [sketch.offset](changes/registry-sketch.offset.md) | params |
| [sketch.polygon.circumscribed](changes/registry-sketch.polygon.circumscribed.md) | params |
| [sketch.polygon.inscribed](changes/registry-sketch.polygon.inscribed.md) | params |
| [sketch.project\_to\_surface](changes/registry-sketch.project_to_surface.md) | params |
| [sketch.slot.center\_point](changes/registry-sketch.slot.center_point.md) | params |
| [sketch.slot.center\_to\_center](changes/registry-sketch.slot.center_to_center.md) | params |
| [sketch.slot.overall](changes/registry-sketch.slot.overall.md) | params |
| [solid.boundary\_fill](changes/registry-solid.boundary_fill.md) | params |
| [solid.box](changes/registry-solid.box.md) | params |
| [solid.coil](changes/registry-solid.coil.md) | params |
| [solid.cone](changes/registry-solid.cone.md) | params |
| [solid.cylinder](changes/registry-solid.cylinder.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.loft](changes/registry-solid.loft.md) | params |
| [solid.mirror](changes/registry-solid.mirror.md) | params |
| [solid.pipe](changes/registry-solid.pipe.md) | params |
| [solid.revolve](changes/registry-solid.revolve.md) | params |
| [solid.rib](changes/registry-solid.rib.md) | params |
| [solid.sphere](changes/registry-solid.sphere.md) | params |
| [solid.split\_body](changes/registry-solid.split_body.md) | params |
| [solid.sweep](changes/registry-solid.sweep.md) | params |
| [solid.thread](changes/registry-solid.thread.md) | params |
| [solid.torus](changes/registry-solid.torus.md) | params |
| [solid.web](changes/registry-solid.web.md) | params |
| [surface.extrude](changes/registry-surface.extrude.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [surface.revolve](changes/registry-surface.revolve.md) | params |
| [surface.stitch](changes/registry-surface.stitch.md) | params |
| [surface.sweep](changes/registry-surface.sweep.md) | params |
| [surface.thicken](changes/registry-surface.thicken.md) | params |
| [view.pick](changes/registry-view.pick.md) | params |
| [weld.create](changes/registry-weld.create.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.61.0/schema-changes-from-0.57.0.json)

## Typed schema changes from 0.57.0

54 added · 0 removed · 332 changed · 758 unchanged.

### Typed schema: added (54)

| Command | Change summary |
| --- | --- |
| [annotation.begin](changes/schema-annotation.begin.md) | New native record |
| [annotation.cancel](changes/schema-annotation.cancel.md) | New native record |
| [annotation.check](changes/schema-annotation.check.md) | New native record |
| [annotation.choices](changes/schema-annotation.choices.md) | New native record |
| [annotation.datum.add](changes/schema-annotation.datum.add.md) | New native record |
| [annotation.datum.delete](changes/schema-annotation.datum.delete.md) | New native record |
| [annotation.datum.edit](changes/schema-annotation.datum.edit.md) | New native record |
| [annotation.datum.inspect](changes/schema-annotation.datum.inspect.md) | New native record |
| [annotation.finish](changes/schema-annotation.finish.md) | New native record |
| [annotation.frame.add](changes/schema-annotation.frame.add.md) | New native record |
| [annotation.frame.delete](changes/schema-annotation.frame.delete.md) | New native record |
| [annotation.frame.edit](changes/schema-annotation.frame.edit.md) | New native record |
| [annotation.frame.inspect](changes/schema-annotation.frame.inspect.md) | New native record |
| [annotation.list](changes/schema-annotation.list.md) | New native record |
| [annotation.plane.add](changes/schema-annotation.plane.add.md) | New native record |
| [annotation.plane.delete](changes/schema-annotation.plane.delete.md) | New native record |
| [annotation.plane.edit](changes/schema-annotation.plane.edit.md) | New native record |
| [annotation.plane.list](changes/schema-annotation.plane.list.md) | New native record |
| [annotation.standard](changes/schema-annotation.standard.md) | New native record |
| [assemble.begin](changes/schema-assemble.begin.md) | New native record |
| [assemble.cancel](changes/schema-assemble.cancel.md) | New native record |
| [assemble.finish](changes/schema-assemble.finish.md) | New native record |
| [bend\_note.delete](changes/schema-bend_note.delete.md) | New native record |
| [bend\_note.list](changes/schema-bend_note.list.md) | New native record |
| [bend\_note.place](changes/schema-bend_note.place.md) | New native record |
| [body.triangle\_edges](changes/schema-body.triangle_edges.md) | New native record |
| [component.mirror](changes/schema-component.mirror.md) | New native record |
| [drawing.template.import](changes/schema-drawing.template.import.md) | New native record |
| [file.apps](changes/schema-file.apps.md) | New native record |
| [file.send\_to\_app](changes/schema-file.send_to_app.md) | New native record |
| [form.prototype.make\_symmetric](changes/schema-form.prototype.make_symmetric.md) | New native record |
| [inspect.face\_kernel\_info](changes/schema-inspect.face_kernel_info.md) | New native record |
| [inspect.surface\_types](changes/schema-inspect.surface_types.md) | New native record |
| [markup.add](changes/schema-markup.add.md) | New native record |
| [markup.delete](changes/schema-markup.delete.md) | New native record |
| [markup.edit](changes/schema-markup.edit.md) | New native record |
| [markup.image](changes/schema-markup.image.md) | New native record |
| [markup.list](changes/schema-markup.list.md) | New native record |
| [markup.reject](changes/schema-markup.reject.md) | New native record |
| [markup.reopen](changes/schema-markup.reopen.md) | New native record |
| [markup.reply](changes/schema-markup.reply.md) | New native record |
| [markup.resolve](changes/schema-markup.resolve.md) | New native record |
| [route.accept](changes/schema-route.accept.md) | New native record |
| [route.body](changes/schema-route.body.md) | New native record |
| [sheet.bend\_notes.add](changes/schema-sheet.bend_notes.add.md) | New native record |
| [sketch.dimension\_tolerance](changes/schema-sketch.dimension_tolerance.md) | New native record |
| [solid.wedge](changes/schema-solid.wedge.md) | New native record |
| [view.review](changes/schema-view.review.md) | New native record |
| [weld.execution\_class](changes/schema-weld.execution_class.md) | New native record |
| [weld.export](changes/schema-weld.export.md) | New native record |
| [weld.import\_points](changes/schema-weld.import_points.md) | New native record |
| [weld.size\_up\_to](changes/schema-weld.size_up_to.md) | New native record |
| [weld.status](changes/schema-weld.status.md) | New native record |
| [weld.symbol.place](changes/schema-weld.symbol.place.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (332)

| Command | Change summary |
| --- | --- |
| [appearance.list](changes/schema-appearance.list.md) | output: modified (11 paths) |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | output: modified (1 paths) |
| [assembly.mass\_properties](changes/schema-assembly.mass_properties.md) | output: modified (2 paths) |
| [body.rename](changes/schema-body.rename.md) | input: modified (1 paths) |
| [body.repair](changes/schema-body.repair.md) | output: modified (3 paths) |
| [browser.find](changes/schema-browser.find.md) | output: modified (1 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | input: modified (1 paths) |
| [canvas.decal](changes/schema-canvas.decal.md) | output: modified (1 paths) |
| [canvas.insert](changes/schema-canvas.insert.md) | output: modified (1 paths) |
| [canvas.to\_sketch](changes/schema-canvas.to_sketch.md) | output: modified (1 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (2 paths) |
| [component.relink](changes/schema-component.relink.md) | input: modified (2 paths) |
| [config.column](changes/schema-config.column.md) | input: modified (4 paths) |
| [config.configure](changes/schema-config.configure.md) | input: modified (3 paths) |
| [config.row](changes/schema-config.row.md) | input: modified (2 paths), output: modified (8 paths) |
| [construct.axis](changes/schema-construct.axis.md) | output: modified (2 paths) |
| [construct.axis.edge](changes/schema-construct.axis.edge.md) | output: modified (2 paths) |
| [construct.axis.normal\_to\_face](changes/schema-construct.axis.normal_to_face.md) | output: modified (2 paths) |
| [construct.axis.through\_cylinder](changes/schema-construct.axis.through_cylinder.md) | output: modified (2 paths) |
| [construct.axis.two\_planes](changes/schema-construct.axis.two_planes.md) | output: modified (2 paths) |
| [construct.axis.two\_points](changes/schema-construct.axis.two_points.md) | output: modified (2 paths) |
| [construct.plane](changes/schema-construct.plane.md) | output: modified (2 paths) |
| [construct.plane.along\_path](changes/schema-construct.plane.along_path.md) | input: modified (1 paths), output: modified (2 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (1 paths), output: modified (2 paths) |
| [construct.plane.axis\_point](changes/schema-construct.plane.axis_point.md) | output: modified (2 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | output: modified (2 paths) |
| [construct.plane.offset](changes/schema-construct.plane.offset.md) | input: modified (4 paths), output: modified (2 paths) |
| [construct.plane.perpendicular](changes/schema-construct.plane.perpendicular.md) | output: modified (2 paths) |
| [construct.plane.square\_to\_line](changes/schema-construct.plane.square_to_line.md) | output: modified (2 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | output: modified (2 paths) |
| [construct.plane.three\_points](changes/schema-construct.plane.three_points.md) | output: modified (2 paths) |
| [construct.plane.two\_edges](changes/schema-construct.plane.two_edges.md) | output: modified (2 paths) |
| [construct.point](changes/schema-construct.point.md) | output: modified (2 paths) |
| [construct.point.along\_path](changes/schema-construct.point.along_path.md) | input: modified (1 paths), output: modified (2 paths) |
| [construct.point.average](changes/schema-construct.point.average.md) | output: modified (2 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | output: modified (2 paths) |
| [construct.point.edge\_plane](changes/schema-construct.point.edge_plane.md) | output: modified (2 paths) |
| [construct.point.three\_planes](changes/schema-construct.point.three_planes.md) | output: modified (2 paths) |
| [construct.point.two\_edges](changes/schema-construct.point.two_edges.md) | output: modified (2 paths) |
| [construct.point.vertex](changes/schema-construct.point.vertex.md) | output: modified (2 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (2 paths) |
| [document.close](changes/schema-document.close.md) | input: modified (1 paths), output: modified (2 paths) |
| [drawing.balloon.edit](changes/schema-drawing.balloon.edit.md) | input: modified (3 paths) |
| [drawing.center\_line.add](changes/schema-drawing.center_line.add.md) | input: modified (1 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (5 paths) |
| [drawing.create](changes/schema-drawing.create.md) | input: modified (1 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (1 paths), output: modified (2 paths) |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | input: modified (2 paths) |
| [drawing.dimension.inspect](changes/schema-drawing.dimension.inspect.md) | output: modified (2 paths) |
| [drawing.dimension.repair](changes/schema-drawing.dimension.repair.md) | output: modified (2 paths) |
| [drawing.export](changes/schema-drawing.export.md) | input: modified (1 paths), output: modified (1 paths) |
| [drawing.hardware\_callout.add](changes/schema-drawing.hardware_callout.add.md) | input: modified (1 paths) |
| [drawing.image.add](changes/schema-drawing.image.add.md) | output: modified (1 paths) |
| [drawing.note.add](changes/schema-drawing.note.add.md) | input: modified (1 paths) |
| [drawing.note.edit](changes/schema-drawing.note.edit.md) | input: modified (1 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (1 paths) |
| [drawing.scene](changes/schema-drawing.scene.md) | output: modified (2 paths) |
| [drawing.sheet.add](changes/schema-drawing.sheet.add.md) | input: modified (2 paths) |
| [drawing.sheet.set](changes/schema-drawing.sheet.set.md) | input: modified (2 paths) |
| [drawing.symbol.place](changes/schema-drawing.symbol.place.md) | input: modified (1 paths) |
| [drawing.template.apply](changes/schema-drawing.template.apply.md) | output: modified (1 paths) |
| [drawing.view.base](changes/schema-drawing.view.base.md) | input: modified (2 paths) |
| [drawing.view.break](changes/schema-drawing.view.break.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (7 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (6 paths) |
| [drawing.view.snapshot](changes/schema-drawing.view.snapshot.md) | input: modified (3 paths), output: modified (1 paths) |
| [edit.redo](changes/schema-edit.redo.md) | output: modified (1 paths) |
| [edit.restore\_checkpoint](changes/schema-edit.restore_checkpoint.md) | input: modified (2 paths) |
| [edit.undo](changes/schema-edit.undo.md) | output: modified (1 paths) |
| [face.delete](changes/schema-face.delete.md) | output: modified (2 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (3 paths), output: modified (2 paths) |
| [file.export\_3mf](changes/schema-file.export_3mf.md) | input: modified (2 paths), output: modified (2 paths) |
| [file.export\_obj](changes/schema-file.export_obj.md) | input: modified (2 paths), output: modified (2 paths) |
| [file.export\_sdf](changes/schema-file.export_sdf.md) | input: modified (2 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (1 paths), output: modified (2 paths) |
| [file.export\_stl](changes/schema-file.export_stl.md) | input: modified (2 paths), output: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (1 paths), output: modified (2 paths) |
| [file.save](changes/schema-file.save.md) | output: modified (1 paths) |
| [file.save\_all](changes/schema-file.save_all.md) | output: modified (1 paths) |
| [file.save\_as](changes/schema-file.save_as.md) | output: modified (1 paths) |
| [file.save\_mesh](changes/schema-file.save_mesh.md) | input: modified (2 paths) |
| [form.edit](changes/schema-form.edit.md) | output: modified (4 paths) |
| [form.pipe](changes/schema-form.pipe.md) | output: modified (4 paths) |
| [form.prototype.close](changes/schema-form.prototype.close.md) | output: modified (4 paths) |
| [form.prototype.commit](changes/schema-form.prototype.commit.md) | input: modified (2 paths) |
| [form.prototype.create](changes/schema-form.prototype.create.md) | output: modified (4 paths) |
| [form.prototype.extrude\_drag](changes/schema-form.prototype.extrude_drag.md) | output: modified (4 paths) |
| [form.prototype.insert\_edge](changes/schema-form.prototype.insert_edge.md) | output: modified (4 paths) |
| [form.prototype.insert\_loop](changes/schema-form.prototype.insert_loop.md) | output: modified (4 paths) |
| [form.prototype.insert\_points](changes/schema-form.prototype.insert_points.md) | output: modified (4 paths) |
| [form.prototype.inspect](changes/schema-form.prototype.inspect.md) | output: modified (4 paths) |
| [form.prototype.match](changes/schema-form.prototype.match.md) | input: modified (6 paths), output: modified (4 paths) |
| [form.prototype.parameters](changes/schema-form.prototype.parameters.md) | output: modified (4 paths) |
| [form.prototype.project](changes/schema-form.prototype.project.md) | output: modified (4 paths) |
| [form.prototype.quality](changes/schema-form.prototype.quality.md) | output: modified (4 paths) |
| [form.prototype.redo](changes/schema-form.prototype.redo.md) | output: modified (4 paths) |
| [form.prototype.refine](changes/schema-form.prototype.refine.md) | output: modified (4 paths) |
| [form.prototype.set\_surface\_vertices](changes/schema-form.prototype.set_surface_vertices.md) | output: modified (4 paths) |
| [form.prototype.set\_vertices](changes/schema-form.prototype.set_vertices.md) | output: modified (4 paths) |
| [form.prototype.symmetry](changes/schema-form.prototype.symmetry.md) | output: modified (4 paths) |
| [form.prototype.tool.apply](changes/schema-form.prototype.tool.apply.md) | output: modified (4 paths) |
| [form.prototype.tool.begin](changes/schema-form.prototype.tool.begin.md) | output: modified (4 paths) |
| [form.prototype.tool.cancel](changes/schema-form.prototype.tool.cancel.md) | output: modified (4 paths) |
| [form.prototype.tool.preview](changes/schema-form.prototype.tool.preview.md) | input: modified (20 paths), output: modified (4 paths) |
| [form.prototype.topology](changes/schema-form.prototype.topology.md) | output: modified (4 paths) |
| [form.prototype.transform](changes/schema-form.prototype.transform.md) | output: modified (4 paths) |
| [form.prototype.undo](changes/schema-form.prototype.undo.md) | output: modified (4 paths) |
| [form.prototype.unweld](changes/schema-form.prototype.unweld.md) | output: modified (4 paths) |
| [form.prototype.weld](changes/schema-form.prototype.weld.md) | output: modified (4 paths) |
| [form.refined\_weld](changes/schema-form.refined_weld.md) | output: modified (2 paths) |
| [form.surface](changes/schema-form.surface.md) | input: modified (6 paths), output: modified (4 paths) |
| [frame.cope](changes/schema-frame.cope.md) | output: modified (2 paths) |
| [frame.end\_cap](changes/schema-frame.end_cap.md) | output: modified (2 paths) |
| [frame.end\_plate](changes/schema-frame.end_plate.md) | input: modified (4 paths), output: modified (2 paths) |
| [frame.end\_plate.inspect](changes/schema-frame.end_plate.inspect.md) | output: modified (3 paths) |
| [frame.gusset](changes/schema-frame.gusset.md) | output: modified (2 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (4 paths), output: modified (2 paths) |
| [frame.multi\_trim](changes/schema-frame.multi_trim.md) | output: modified (2 paths) |
| [frame.plate](changes/schema-frame.plate.md) | output: modified (2 paths) |
| [frame.profile.insert](changes/schema-frame.profile.insert.md) | output: modified (1 paths) |
| [frame.remove\_member](changes/schema-frame.remove_member.md) | output: modified (2 paths) |
| [frame.rotate\_member](changes/schema-frame.rotate_member.md) | output: modified (2 paths) |
| [frame.trim](changes/schema-frame.trim.md) | output: modified (2 paths) |
| [inspect.holes](changes/schema-inspect.holes.md) | output: modified (3 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | output: modified (1 paths) |
| [joint.as\_built](changes/schema-joint.as_built.md) | output: modified (1 paths) |
| [joint.create](changes/schema-joint.create.md) | input: modified (1 paths), output: modified (1 paths) |
| [library.apply](changes/schema-library.apply.md) | output: modified (1 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | output: modified (2 paths) |
| [mesh.reduce](changes/schema-mesh.reduce.md) | output: modified (2 paths) |
| [model.threads](changes/schema-model.threads.md) | output: modified (1 paths) |
| [motion.interference](changes/schema-motion.interference.md) | input: modified (1 paths), output: modified (4 paths) |
| [motion.play](changes/schema-motion.play.md) | input: modified (2 paths), output: modified (1 paths) |
| [note.add](changes/schema-note.add.md) | input: modified (2 paths) |
| [note.list](changes/schema-note.list.md) | output: modified (3 paths) |
| [occurrence.drag](changes/schema-occurrence.drag.md) | input: modified (5 paths), output: modified (3 paths) |
| [parameters.users](changes/schema-parameters.users.md) | output: modified (1 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (3 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (3 paths) |
| [plastic.boss](changes/schema-plastic.boss.md) | output: modified (2 paths) |
| [plastic.lip](changes/schema-plastic.lip.md) | output: modified (2 paths) |
| [plastic.rest](changes/schema-plastic.rest.md) | output: modified (2 paths) |
| [plastic.snap\_fit](changes/schema-plastic.snap_fit.md) | output: modified (2 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (1 paths) |
| [plugin.install](changes/schema-plugin.install.md) | output: modified (1 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (1 paths) |
| [render.library.preview](changes/schema-render.library.preview.md) | input: modified (2 paths), output: modified (3 paths) |
| [render.preflight](changes/schema-render.preflight.md) | input: modified (2 paths) |
| [render.start](changes/schema-render.start.md) | input: modified (2 paths) |
| [route.check](changes/schema-route.check.md) | input: modified (8 paths), output: modified (12 paths) |
| [route.create](changes/schema-route.create.md) | input: modified (4 paths) |
| [route.edit](changes/schema-route.edit.md) | input: modified (4 paths) |
| [route.list](changes/schema-route.list.md) | output: modified (5 paths) |
| [shaft\_spline.insert](changes/schema-shaft_spline.insert.md) | output: modified (2 paths) |
| [sheet.bead](changes/schema-sheet.bead.md) | output: modified (2 paths) |
| [sheet.convert](changes/schema-sheet.convert.md) | output: modified (2 paths) |
| [sheet.corner\_join](changes/schema-sheet.corner_join.md) | output: modified (2 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (4 paths), output: modified (2 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | output: modified (9 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | output: modified (2 paths) |
| [sheet.hardware](changes/schema-sheet.hardware.md) | output: modified (2 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | output: modified (2 paths) |
| [sheet.jog](changes/schema-sheet.jog.md) | output: modified (2 paths) |
| [sheet.path\_flange](changes/schema-sheet.path_flange.md) | output: modified (2 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | input: modified (2 paths), output: modified (2 paths) |
| [sheet.recognize](changes/schema-sheet.recognize.md) | output: modified (2 paths) |
| [sheet.refold](changes/schema-sheet.refold.md) | output: modified (2 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | input: modified (2 paths), output: modified (2 paths) |
| [sheet.unfold](changes/schema-sheet.unfold.md) | output: modified (2 paths) |
| [sketch.blend\_curve](changes/schema-sketch.blend_curve.md) | input: modified (1 paths) |
| [sketch.break](changes/schema-sketch.break.md) | input: modified (1 paths), output: modified (1 paths) |
| [sketch.cancel](changes/schema-sketch.cancel.md) | output: modified (2 paths) |
| [sketch.chain](changes/schema-sketch.chain.md) | output: modified (1 paths) |
| [sketch.circle.two\_point](changes/schema-sketch.circle.two_point.md) | input: modified (6 paths) |
| [sketch.constraint.along\_axis](changes/schema-sketch.constraint.along_axis.md) | output: modified (1 paths) |
| [sketch.constraint.coincident](changes/schema-sketch.constraint.coincident.md) | output: modified (3 paths) |
| [sketch.constraint.collinear](changes/schema-sketch.constraint.collinear.md) | output: modified (1 paths) |
| [sketch.constraint.concentric](changes/schema-sketch.constraint.concentric.md) | output: modified (1 paths) |
| [sketch.constraint.equal](changes/schema-sketch.constraint.equal.md) | output: modified (3 paths) |
| [sketch.constraint.fix](changes/schema-sketch.constraint.fix.md) | output: modified (1 paths) |
| [sketch.constraint.horizontal](changes/schema-sketch.constraint.horizontal.md) | output: modified (1 paths) |
| [sketch.constraint.horizontal\_vertical](changes/schema-sketch.constraint.horizontal_vertical.md) | output: modified (1 paths) |
| [sketch.constraint.midpoint](changes/schema-sketch.constraint.midpoint.md) | output: modified (1 paths) |
| [sketch.constraint.on\_plane](changes/schema-sketch.constraint.on_plane.md) | output: modified (1 paths) |
| [sketch.constraint.parallel](changes/schema-sketch.constraint.parallel.md) | output: modified (1 paths) |
| [sketch.constraint.perpendicular](changes/schema-sketch.constraint.perpendicular.md) | output: modified (1 paths) |
| [sketch.constraint.pierce](changes/schema-sketch.constraint.pierce.md) | output: modified (1 paths) |
| [sketch.constraint.symmetry](changes/schema-sketch.constraint.symmetry.md) | output: modified (1 paths) |
| [sketch.constraint.tangent](changes/schema-sketch.constraint.tangent.md) | output: modified (3 paths) |
| [sketch.constraint.vertical](changes/schema-sketch.constraint.vertical.md) | output: modified (1 paths) |
| [sketch.construction](changes/schema-sketch.construction.md) | output: modified (2 paths) |
| [sketch.copy](changes/schema-sketch.copy.md) | output: modified (1 paths) |
| [sketch.create](changes/schema-sketch.create.md) | output: modified (1 paths) |
| [sketch.create3d](changes/schema-sketch.create3d.md) | output: modified (1 paths) |
| [sketch.cut](changes/schema-sketch.cut.md) | output: modified (1 paths) |
| [sketch.delete](changes/schema-sketch.delete.md) | output: modified (2 paths) |
| [sketch.detach\_point](changes/schema-sketch.detach_point.md) | output: modified (2 paths) |
| [sketch.dimension](changes/schema-sketch.dimension.md) | input: modified (6 paths) |
| [sketch.dimension\_text](changes/schema-sketch.dimension_text.md) | output: modified (2 paths) |
| [sketch.drag](changes/schema-sketch.drag.md) | output: modified (2 paths) |
| [sketch.drag\_end](changes/schema-sketch.drag_end.md) | output: modified (2 paths) |
| [sketch.draw.dimensioned](changes/schema-sketch.draw.dimensioned.md) | input: modified (1 paths) |
| [sketch.drawing\_bounds](changes/schema-sketch.drawing_bounds.md) | output: modified (1 paths) |
| [sketch.edit](changes/schema-sketch.edit.md) | output: modified (1 paths) |
| [sketch.edit\_ink](changes/schema-sketch.edit_ink.md) | output: modified (1 paths) |
| [sketch.edit\_text](changes/schema-sketch.edit_text.md) | input: modified (2 paths) |
| [sketch.erase\_ink](changes/schema-sketch.erase_ink.md) | output: modified (1 paths) |
| [sketch.export\_dxf](changes/schema-sketch.export_dxf.md) | input: modified (3 paths), output: modified (2 paths) |
| [sketch.export\_svg](changes/schema-sketch.export_svg.md) | output: modified (2 paths) |
| [sketch.extend](changes/schema-sketch.extend.md) | output: modified (2 paths) |
| [sketch.fillet](changes/schema-sketch.fillet.md) | input: modified (1 paths) |
| [sketch.finish](changes/schema-sketch.finish.md) | output: modified (2 paths) |
| [sketch.freeze\_link](changes/schema-sketch.freeze_link.md) | output: modified (1 paths) |
| [sketch.glyphs](changes/schema-sketch.glyphs.md) | output: modified (2 paths) |
| [sketch.group.close](changes/schema-sketch.group.close.md) | output: modified (1 paths) |
| [sketch.group.make](changes/schema-sketch.group.make.md) | output: modified (1 paths) |
| [sketch.group.open](changes/schema-sketch.group.open.md) | output: modified (1 paths) |
| [sketch.group.properties](changes/schema-sketch.group.properties.md) | output: modified (1 paths) |
| [sketch.group.ungroup](changes/schema-sketch.group.ungroup.md) | output: modified (1 paths) |
| [sketch.inspect](changes/schema-sketch.inspect.md) | output: modified (2 paths) |
| [sketch.link\_visibility](changes/schema-sketch.link_visibility.md) | output: modified (1 paths) |
| [sketch.loose\_ends](changes/schema-sketch.loose_ends.md) | output: modified (1 paths) |
| [sketch.loose\_ends.tie](changes/schema-sketch.loose_ends.tie.md) | output: modified (1 paths) |
| [sketch.move3d](changes/schema-sketch.move3d.md) | output: modified (1 paths) |
| [sketch.move\_ink](changes/schema-sketch.move_ink.md) | output: modified (1 paths) |
| [sketch.move\_point](changes/schema-sketch.move_point.md) | output: modified (2 paths) |
| [sketch.move\_points](changes/schema-sketch.move_points.md) | output: modified (2 paths) |
| [sketch.offset](changes/schema-sketch.offset.md) | input: modified (3 paths) |
| [sketch.offset.break](changes/schema-sketch.offset.break.md) | output: modified (1 paths) |
| [sketch.options](changes/schema-sketch.options.md) | output: modified (3 paths) |
| [sketch.paste](changes/schema-sketch.paste.md) | output: modified (1 paths) |
| [sketch.paste\_ink](changes/schema-sketch.paste_ink.md) | output: modified (1 paths) |
| [sketch.pattern.circular](changes/schema-sketch.pattern.circular.md) | output: modified (2 paths) |
| [sketch.pattern.rectangular](changes/schema-sketch.pattern.rectangular.md) | output: modified (2 paths) |
| [sketch.polygon.circumscribed](changes/schema-sketch.polygon.circumscribed.md) | input: modified (3 paths) |
| [sketch.polygon.inscribed](changes/schema-sketch.polygon.inscribed.md) | input: modified (4 paths) |
| [sketch.project](changes/schema-sketch.project.md) | input: modified (2 paths) |
| [sketch.project\_to\_surface](changes/schema-sketch.project_to_surface.md) | input: modified (2 paths) |
| [sketch.references](changes/schema-sketch.references.md) | output: modified (1 paths) |
| [sketch.remove\_link](changes/schema-sketch.remove_link.md) | output: modified (1 paths) |
| [sketch.repair\_link](changes/schema-sketch.repair_link.md) | output: modified (1 paths) |
| [sketch.replace](changes/schema-sketch.replace.md) | output: modified (1 paths) |
| [sketch.resume\_link](changes/schema-sketch.resume_link.md) | output: modified (1 paths) |
| [sketch.scale](changes/schema-sketch.scale.md) | output: modified (1 paths) |
| [sketch.scale\_ink](changes/schema-sketch.scale_ink.md) | output: modified (1 paths) |
| [sketch.set\_color](changes/schema-sketch.set_color.md) | output: modified (1 paths) |
| [sketch.slot.center\_point](changes/schema-sketch.slot.center_point.md) | input: modified (5 paths) |
| [sketch.slot.center\_to\_center](changes/schema-sketch.slot.center_to_center.md) | input: modified (5 paths) |
| [sketch.slot.overall](changes/schema-sketch.slot.overall.md) | input: modified (5 paths) |
| [sketch.snap](changes/schema-sketch.snap.md) | output: modified (1 paths) |
| [sketch.solve](changes/schema-sketch.solve.md) | output: modified (2 paths) |
| [sketch.spline.handles](changes/schema-sketch.spline.handles.md) | output: modified (1 paths) |
| [sketch.spline.insert\_point](changes/schema-sketch.spline.insert_point.md) | output: modified (1 paths) |
| [sketch.spline.remove\_point](changes/schema-sketch.spline.remove_point.md) | output: modified (1 paths) |
| [sketch.spline.reset\_handles](changes/schema-sketch.spline.reset_handles.md) | output: modified (1 paths) |
| [sketch.spline.reverse](changes/schema-sketch.spline.reverse.md) | output: modified (1 paths) |
| [sketch.text](changes/schema-sketch.text.md) | input: modified (1 paths) |
| [sketch.toggle\_diameter](changes/schema-sketch.toggle_diameter.md) | output: modified (1 paths) |
| [sketch.transform](changes/schema-sketch.transform.md) | output: modified (1 paths) |
| [sketch.trim](changes/schema-sketch.trim.md) | output: modified (1 paths) |
| [sketch.trim.path](changes/schema-sketch.trim.path.md) | output: modified (1 paths) |
| [sketch.unlink\_curve\_group](changes/schema-sketch.unlink_curve_group.md) | output: modified (2 paths) |
| [sketch.update\_references](changes/schema-sketch.update_references.md) | output: modified (1 paths) |
| [solid.align](changes/schema-solid.align.md) | output: modified (2 paths) |
| [solid.boundary\_fill](changes/schema-solid.boundary_fill.md) | input: modified (2 paths), output: modified (2 paths) |
| [solid.bounding\_solid](changes/schema-solid.bounding_solid.md) | output: modified (2 paths) |
| [solid.box](changes/schema-solid.box.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | input: modified (2 paths), output: modified (2 paths) |
| [solid.chamfer](changes/schema-solid.chamfer.md) | input: modified (1 paths), output: modified (2 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (5 paths), output: modified (2 paths) |
| [solid.combine](changes/schema-solid.combine.md) | output: modified (1 paths) |
| [solid.cone](changes/schema-solid.cone.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.dogbone](changes/schema-solid.dogbone.md) | output: modified (2 paths) |
| [solid.dome](changes/schema-solid.dome.md) | output: modified (2 paths) |
| [solid.draft](changes/schema-solid.draft.md) | output: modified (2 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | input: modified (2 paths), output: modified (2 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (17 paths), output: modified (2 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | output: modified (2 paths) |
| [solid.finger\_joint](changes/schema-solid.finger_joint.md) | output: modified (2 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | input: modified (7 paths), output: modified (9 paths) |
| [solid.move](changes/schema-solid.move.md) | output: modified (3 paths) |
| [solid.offset\_face](changes/schema-solid.offset_face.md) | output: modified (2 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.pipe](changes/schema-solid.pipe.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.press\_pull](changes/schema-solid.press_pull.md) | output: modified (2 paths) |
| [solid.remove](changes/schema-solid.remove.md) | output: modified (2 paths) |
| [solid.replace\_face](changes/schema-solid.replace_face.md) | output: modified (2 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | input: modified (10 paths), output: modified (2 paths) |
| [solid.rib](changes/schema-solid.rib.md) | input: modified (2 paths), output: modified (2 paths) |
| [solid.scale](changes/schema-solid.scale.md) | output: modified (2 paths) |
| [solid.shell](changes/schema-solid.shell.md) | output: modified (2 paths) |
| [solid.sphere](changes/schema-solid.sphere.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (1 paths), output: modified (2 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | output: modified (2 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (6 paths), output: modified (2 paths) |
| [solid.tab\_slot](changes/schema-solid.tab_slot.md) | input: modified (2 paths), output: modified (2 paths) |
| [solid.thread](changes/schema-solid.thread.md) | input: modified (4 paths), output: modified (1 paths) |
| [solid.torus](changes/schema-solid.torus.md) | input: modified (3 paths), output: modified (2 paths) |
| [solid.transform\_face](changes/schema-solid.transform_face.md) | output: modified (2 paths) |
| [solid.vertex\_chamfer](changes/schema-solid.vertex_chamfer.md) | output: modified (2 paths) |
| [solid.web](changes/schema-solid.web.md) | input: modified (2 paths), output: modified (2 paths) |
| [surface.blend](changes/schema-surface.blend.md) | output: modified (2 paths) |
| [surface.boundary](changes/schema-surface.boundary.md) | input: modified (2 paths), output: modified (2 paths) |
| [surface.chamfer](changes/schema-surface.chamfer.md) | output: modified (2 paths) |
| [surface.extend](changes/schema-surface.extend.md) | output: modified (2 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (3 paths), output: modified (2 paths) |
| [surface.fair](changes/schema-surface.fair.md) | output: modified (2 paths) |
| [surface.fillet](changes/schema-surface.fillet.md) | output: modified (2 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (4 paths), output: modified (2 paths) |
| [surface.match](changes/schema-surface.match.md) | output: modified (2 paths) |
| [surface.midsurface](changes/schema-surface.midsurface.md) | output: modified (2 paths) |
| [surface.morph](changes/schema-surface.morph.md) | output: modified (2 paths) |
| [surface.offset](changes/schema-surface.offset.md) | output: modified (2 paths) |
| [surface.patch](changes/schema-surface.patch.md) | input: modified (2 paths), output: modified (2 paths) |
| [surface.reverse\_normal](changes/schema-surface.reverse_normal.md) | output: modified (2 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (3 paths), output: modified (2 paths) |
| [surface.ruled](changes/schema-surface.ruled.md) | output: modified (2 paths) |
| [surface.stitch](changes/schema-surface.stitch.md) | input: modified (1 paths), output: modified (2 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (3 paths), output: modified (2 paths) |
| [surface.thicken](changes/schema-surface.thicken.md) | input: modified (3 paths), output: modified (2 paths) |
| [surface.trim](changes/schema-surface.trim.md) | output: modified (2 paths) |
| [surface.unstitch](changes/schema-surface.unstitch.md) | output: modified (2 paths) |
| [surface.untrim](changes/schema-surface.untrim.md) | output: modified (2 paths) |
| [timeline.delete](changes/schema-timeline.delete.md) | input: modified (1 paths) |
| [view.list](changes/schema-view.list.md) | output: modified (2 paths) |
| [view.pick](changes/schema-view.pick.md) | input: modified (1 paths) |
| [view.reset\_home](changes/schema-view.reset_home.md) | output: modified (2 paths) |
| [view.set\_home](changes/schema-view.set_home.md) | output: modified (2 paths) |
| [weld.create](changes/schema-weld.create.md) | input: modified (6 paths) |
