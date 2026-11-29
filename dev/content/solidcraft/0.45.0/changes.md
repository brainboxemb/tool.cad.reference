{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.45.0",
  "title": "SolidCraft 0.45.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.45.0/changes-from-0.43.0.json)

## Registry changes from 0.43.0

161 added · 0 removed · 76 changed · 582 unchanged.

### Registry: added (161)

| Command | Change summary |
| --- | --- |
| [assembly.bom.item.set](changes/registry-assembly.bom.item.set.md) | New native record |
| [assembly.bom.renumber](changes/registry-assembly.bom.renumber.md) | New native record |
| [browser.find](changes/registry-browser.find.md) | New native record |
| [browser.toggle\_planes](changes/registry-browser.toggle_planes.md) | New native record |
| [browser.toggle\_reference](changes/registry-browser.toggle_reference.md) | New native record |
| [canvas.frame\_sketch](changes/registry-canvas.frame_sketch.md) | New native record |
| [drawing.annotations.align](changes/registry-drawing.annotations.align.md) | New native record |
| [drawing.annotations.space](changes/registry-drawing.annotations.space.md) | New native record |
| [drawing.balloon](changes/registry-drawing.balloon.md) | New native record |
| [drawing.balloon.add](changes/registry-drawing.balloon.add.md) | New native record |
| [drawing.balloon.auto](changes/registry-drawing.balloon.auto.md) | New native record |
| [drawing.balloon.edit](changes/registry-drawing.balloon.edit.md) | New native record |
| [drawing.balloon.inspect](changes/registry-drawing.balloon.inspect.md) | New native record |
| [drawing.balloon.repair](changes/registry-drawing.balloon.repair.md) | New native record |
| [drawing.break.preview](changes/registry-drawing.break.preview.md) | New native record |
| [drawing.centre\_mark](changes/registry-drawing.centre_mark.md) | New native record |
| [drawing.check](changes/registry-drawing.check.md) | New native record |
| [drawing.check.planned](changes/registry-drawing.check.planned.md) | New native record |
| [drawing.close](changes/registry-drawing.close.md) | New native record |
| [drawing.create](changes/registry-drawing.create.md) | New native record |
| [drawing.datum](changes/registry-drawing.datum.md) | New native record |
| [drawing.delete](changes/registry-drawing.delete.md) | New native record |
| [drawing.dimension](changes/registry-drawing.dimension.md) | New native record |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | New native record |
| [drawing.dimension.chain](changes/registry-drawing.dimension.chain.md) | New native record |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | New native record |
| [drawing.dimension.from\_model](changes/registry-drawing.dimension.from_model.md) | New native record |
| [drawing.dimension.from\_model.planned](changes/registry-drawing.dimension.from_model.planned.md) | New native record |
| [drawing.dimension.inspect](changes/registry-drawing.dimension.inspect.md) | New native record |
| [drawing.dimension.repair](changes/registry-drawing.dimension.repair.md) | New native record |
| [drawing.dimension.suggest](changes/registry-drawing.dimension.suggest.md) | New native record |
| [drawing.dimension.tidy](changes/registry-drawing.dimension.tidy.md) | New native record |
| [drawing.export](changes/registry-drawing.export.md) | New native record |
| [drawing.export.planned](changes/registry-drawing.export.planned.md) | New native record |
| [drawing.fill.delete](changes/registry-drawing.fill.delete.md) | New native record |
| [drawing.fill.edit](changes/registry-drawing.fill.edit.md) | New native record |
| [drawing.fill.inspect](changes/registry-drawing.fill.inspect.md) | New native record |
| [drawing.fill.profiles](changes/registry-drawing.fill.profiles.md) | New native record |
| [drawing.gdt](changes/registry-drawing.gdt.md) | New native record |
| [drawing.hatch](changes/registry-drawing.hatch.md) | New native record |
| [drawing.hole\_callout](changes/registry-drawing.hole_callout.md) | New native record |
| [drawing.image](changes/registry-drawing.image.md) | New native record |
| [drawing.image.add](changes/registry-drawing.image.add.md) | New native record |
| [drawing.inspect](changes/registry-drawing.inspect.md) | New native record |
| [drawing.leader](changes/registry-drawing.leader.md) | New native record |
| [drawing.line](changes/registry-drawing.line.md) | New native record |
| [drawing.list](changes/registry-drawing.list.md) | New native record |
| [drawing.note](changes/registry-drawing.note.md) | New native record |
| [drawing.note.add](changes/registry-drawing.note.add.md) | New native record |
| [drawing.note.chamfer](changes/registry-drawing.note.chamfer.md) | New native record |
| [drawing.note.edit](changes/registry-drawing.note.edit.md) | New native record |
| [drawing.note.inspect](changes/registry-drawing.note.inspect.md) | New native record |
| [drawing.open](changes/registry-drawing.open.md) | New native record |
| [drawing.parts\_list](changes/registry-drawing.parts_list.md) | New native record |
| [drawing.parts\_list.renumber](changes/registry-drawing.parts_list.renumber.md) | New native record |
| [drawing.pattern.delete](changes/registry-drawing.pattern.delete.md) | New native record |
| [drawing.pattern.import](changes/registry-drawing.pattern.import.md) | New native record |
| [drawing.pattern.inspect](changes/registry-drawing.pattern.inspect.md) | New native record |
| [drawing.print](changes/registry-drawing.print.md) | New native record |
| [drawing.properties](changes/registry-drawing.properties.md) | New native record |
| [drawing.properties.remove](changes/registry-drawing.properties.remove.md) | New native record |
| [drawing.properties.set](changes/registry-drawing.properties.set.md) | New native record |
| [drawing.replace\_model](changes/registry-drawing.replace_model.md) | New native record |
| [drawing.resources](changes/registry-drawing.resources.md) | New native record |
| [drawing.revise](changes/registry-drawing.revise.md) | New native record |
| [drawing.revise.planned](changes/registry-drawing.revise.planned.md) | New native record |
| [drawing.revision](changes/registry-drawing.revision.md) | New native record |
| [drawing.revision.add](changes/registry-drawing.revision.add.md) | New native record |
| [drawing.revision.delete](changes/registry-drawing.revision.delete.md) | New native record |
| [drawing.revision.edit](changes/registry-drawing.revision.edit.md) | New native record |
| [drawing.revision.tag.add](changes/registry-drawing.revision.tag.add.md) | New native record |
| [drawing.revision.tag.add.planned](changes/registry-drawing.revision.tag.add.planned.md) | New native record |
| [drawing.revision.tag.delete](changes/registry-drawing.revision.tag.delete.md) | New native record |
| [drawing.revision.tag.edit](changes/registry-drawing.revision.tag.edit.md) | New native record |
| [drawing.revision\_table](changes/registry-drawing.revision_table.md) | New native record |
| [drawing.scene](changes/registry-drawing.scene.md) | New native record |
| [drawing.scene.hit](changes/registry-drawing.scene.hit.md) | New native record |
| [drawing.scene.line](changes/registry-drawing.scene.line.md) | New native record |
| [drawing.set](changes/registry-drawing.set.md) | New native record |
| [drawing.sheet.add](changes/registry-drawing.sheet.add.md) | New native record |
| [drawing.sheet.delete](changes/registry-drawing.sheet.delete.md) | New native record |
| [drawing.sheet.reorder](changes/registry-drawing.sheet.reorder.md) | New native record |
| [drawing.sheet.set](changes/registry-drawing.sheet.set.md) | New native record |
| [drawing.sheet\_sketch](changes/registry-drawing.sheet_sketch.md) | New native record |
| [drawing.sketch.create](changes/registry-drawing.sketch.create.md) | New native record |
| [drawing.sketch.edit](changes/registry-drawing.sketch.edit.md) | New native record |
| [drawing.sketch.fill](changes/registry-drawing.sketch.fill.md) | New native record |
| [drawing.sketch.inspect](changes/registry-drawing.sketch.inspect.md) | New native record |
| [drawing.status](changes/registry-drawing.status.md) | New native record |
| [drawing.surface\_texture](changes/registry-drawing.surface_texture.md) | New native record |
| [drawing.symbol.define](changes/registry-drawing.symbol.define.md) | New native record |
| [drawing.symbol.delete](changes/registry-drawing.symbol.delete.md) | New native record |
| [drawing.symbol.edit](changes/registry-drawing.symbol.edit.md) | New native record |
| [drawing.table.add](changes/registry-drawing.table.add.md) | New native record |
| [drawing.table.delete](changes/registry-drawing.table.delete.md) | New native record |
| [drawing.table.edit](changes/registry-drawing.table.edit.md) | New native record |
| [drawing.table.edit.planned](changes/registry-drawing.table.edit.planned.md) | New native record |
| [drawing.table.inspect](changes/registry-drawing.table.inspect.md) | New native record |
| [drawing.template.apply](changes/registry-drawing.template.apply.md) | New native record |
| [drawing.template.list](changes/registry-drawing.template.list.md) | New native record |
| [drawing.template.save](changes/registry-drawing.template.save.md) | New native record |
| [drawing.title\_block.logo](changes/registry-drawing.title_block.logo.md) | New native record |
| [drawing.update](changes/registry-drawing.update.md) | New native record |
| [drawing.update.planned](changes/registry-drawing.update.planned.md) | New native record |
| [drawing.view.auxiliary](changes/registry-drawing.view.auxiliary.md) | New native record |
| [drawing.view.auxiliary.planned](changes/registry-drawing.view.auxiliary.planned.md) | New native record |
| [drawing.view.base](changes/registry-drawing.view.base.md) | New native record |
| [drawing.view.base.planned](changes/registry-drawing.view.base.planned.md) | New native record |
| [drawing.view.break](changes/registry-drawing.view.break.md) | New native record |
| [drawing.view.copy\_to\_sheet](changes/registry-drawing.view.copy_to_sheet.md) | New native record |
| [drawing.view.copy\_to\_sheet.planned](changes/registry-drawing.view.copy_to_sheet.planned.md) | New native record |
| [drawing.view.detail](changes/registry-drawing.view.detail.md) | New native record |
| [drawing.view.draft](changes/registry-drawing.view.draft.md) | New native record |
| [drawing.view.edit](changes/registry-drawing.view.edit.md) | New native record |
| [drawing.view.flat](changes/registry-drawing.view.flat.md) | New native record |
| [drawing.view.flat\_pattern](changes/registry-drawing.view.flat_pattern.md) | New native record |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | New native record |
| [drawing.view.move](changes/registry-drawing.view.move.md) | New native record |
| [drawing.view.move\_to\_sheet](changes/registry-drawing.view.move_to_sheet.md) | New native record |
| [drawing.view.move\_to\_sheet.planned](changes/registry-drawing.view.move_to_sheet.planned.md) | New native record |
| [drawing.view.pictorial](changes/registry-drawing.view.pictorial.md) | New native record |
| [drawing.view.projected](changes/registry-drawing.view.projected.md) | New native record |
| [drawing.view.projected.planned](changes/registry-drawing.view.projected.planned.md) | New native record |
| [drawing.view.projection\_for](changes/registry-drawing.view.projection_for.md) | New native record |
| [drawing.view.section](changes/registry-drawing.view.section.md) | New native record |
| [drawing.view.section.planned](changes/registry-drawing.view.section.planned.md) | New native record |
| [drawing.view.snapshot](changes/registry-drawing.view.snapshot.md) | New native record |
| [drawing.view.standard](changes/registry-drawing.view.standard.md) | New native record |
| [drawing.views.align](changes/registry-drawing.views.align.md) | New native record |
| [drawing.weld](changes/registry-drawing.weld.md) | New native record |
| [file.copy](changes/registry-file.copy.md) | New native record |
| [file.export\_sdf](changes/registry-file.export_sdf.md) | New native record |
| [file.gerber\_files](changes/registry-file.gerber_files.md) | New native record |
| [file.import](changes/registry-file.import.md) | New native record |
| [file.insert\_gerber](changes/registry-file.insert_gerber.md) | New native record |
| [file.move](changes/registry-file.move.md) | New native record |
| [file.trash](changes/registry-file.trash.md) | New native record |
| [occurrence.bom\_type](changes/registry-occurrence.bom_type.md) | New native record |
| [parts.seats](changes/registry-parts.seats.md) | New native record |
| [plugin.check](changes/registry-plugin.check.md) | New native record |
| [plugin.grants](changes/registry-plugin.grants.md) | New native record |
| [plugin.revoke](changes/registry-plugin.revoke.md) | New native record |
| [plugin.tools](changes/registry-plugin.tools.md) | New native record |
| [pointcloud.deviation](changes/registry-pointcloud.deviation.md) | New native record |
| [select.all](changes/registry-select.all.md) | New native record |
| [select.sharp\_edges](changes/registry-select.sharp_edges.md) | New native record |
| [sheet.measure\_body](changes/registry-sheet.measure_body.md) | New native record |
| [sheet.recognize](changes/registry-sheet.recognize.md) | New native record |
| [sheet.rule\_library](changes/registry-sheet.rule_library.md) | New native record |
| [sketch.constraint.along\_axis](changes/registry-sketch.constraint.along_axis.md) | New native record |
| [sketch.constraint.on\_plane](changes/registry-sketch.constraint.on_plane.md) | New native record |
| [sketch.spline.control\_knots](changes/registry-sketch.spline.control_knots.md) | New native record |
| [storage.delete\_blob](changes/registry-storage.delete_blob.md) | New native record |
| [storage.get](changes/registry-storage.get.md) | New native record |
| [storage.get\_blob](changes/registry-storage.get_blob.md) | New native record |
| [storage.list](changes/registry-storage.list.md) | New native record |
| [storage.patch](changes/registry-storage.patch.md) | New native record |
| [storage.put\_blob](changes/registry-storage.put_blob.md) | New native record |
| [storage.set](changes/registry-storage.set.md) | New native record |
| [ui.dialog\_ok](changes/registry-ui.dialog_ok.md) | New native record |
| [view.pick](changes/registry-view.pick.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (76)

| Command | Change summary |
| --- | --- |
| [assembly.bom](changes/registry-assembly.bom.md) | params |
| [canvas.decal](changes/registry-canvas.decal.md) | params |
| [canvas.edit](changes/registry-canvas.edit.md) | params |
| [canvas.insert](changes/registry-canvas.insert.md) | params |
| [component.create](changes/registry-component.create.md) | params |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [component.metadata](changes/registry-component.metadata.md) | params |
| [component.metadata.set](changes/registry-component.metadata.set.md) | params |
| [component.properties](changes/registry-component.properties.md) | params |
| [component.update\_links](changes/registry-component.update_links.md) | params |
| [construct.plane.at\_angle](changes/registry-construct.plane.at_angle.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_obj](changes/registry-file.export_obj.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [inspect.interference](changes/registry-inspect.interference.md) | params |
| [inspect.section](changes/registry-inspect.section.md) | params |
| [joint.create](changes/registry-joint.create.md) | params |
| [joint.edit](changes/registry-joint.edit.md) | params |
| [joint.inspect](changes/registry-joint.inspect.md) | params |
| [joint.list](changes/registry-joint.list.md) | params |
| [joint.solve](changes/registry-joint.solve.md) | params |
| [model.faces](changes/registry-model.faces.md) | params |
| [occurrence.ground](changes/registry-occurrence.ground.md) | params |
| [occurrence.properties](changes/registry-occurrence.properties.md) | params |
| [plugin.install](changes/registry-plugin.install.md) | params |
| [plugin.run](changes/registry-plugin.run.md) | params |
| [pointcloud.insert](changes/registry-pointcloud.insert.md) | params |
| [select.set](changes/registry-select.set.md) | params |
| [selection.delete](changes/registry-selection.delete.md) | params |
| [sheet.convert](changes/registry-sheet.convert.md) | params |
| [sheet.export\_dxf](changes/registry-sheet.export_dxf.md) | params |
| [sheet.fold](changes/registry-sheet.fold.md) | params |
| [sheet.hem](changes/registry-sheet.hem.md) | params |
| [sheet.manage\_rules](changes/registry-sheet.manage_rules.md) | params |
| [sketch.arc3d](changes/registry-sketch.arc3d.md) | params |
| [sketch.break](changes/registry-sketch.break.md) | params |
| [sketch.circle.center](changes/registry-sketch.circle.center.md) | params |
| [sketch.constraint.coincident](changes/registry-sketch.constraint.coincident.md) | params |
| [sketch.constraint.collinear](changes/registry-sketch.constraint.collinear.md) | params |
| [sketch.constraint.equal](changes/registry-sketch.constraint.equal.md) | params |
| [sketch.constraint.fix](changes/registry-sketch.constraint.fix.md) | params |
| [sketch.constraint.parallel](changes/registry-sketch.constraint.parallel.md) | params |
| [sketch.constraint.perpendicular](changes/registry-sketch.constraint.perpendicular.md) | params |
| [sketch.constraint.tangent](changes/registry-sketch.constraint.tangent.md) | params |
| [sketch.dimension](changes/registry-sketch.dimension.md) | params |
| [sketch.ellipse](changes/registry-sketch.ellipse.md) | params |
| [sketch.line](changes/registry-sketch.line.md) | params |
| [sketch.line3d](changes/registry-sketch.line3d.md) | params |
| [sketch.move3d](changes/registry-sketch.move3d.md) | params |
| [sketch.point](changes/registry-sketch.point.md) | params |
| [sketch.point3d](changes/registry-sketch.point3d.md) | params |
| [sketch.rectangle.center](changes/registry-sketch.rectangle.center.md) | params |
| [sketch.rectangle.rounded](changes/registry-sketch.rectangle.rounded.md) | params |
| [sketch.rectangle.two\_point](changes/registry-sketch.rectangle.two_point.md) | params |
| [sketch.redefine](changes/registry-sketch.redefine.md) | params |
| [sketch.spline.control\_point](changes/registry-sketch.spline.control_point.md) | params |
| [sketch.spline.control\_point\_5](changes/registry-sketch.spline.control_point_5.md) | params |
| [sketch.spline3d](changes/registry-sketch.spline3d.md) | params |
| [sketch.transform](changes/registry-sketch.transform.md) | params |
| [sketch.trim](changes/registry-sketch.trim.md) | params |
| [sketch.trim.path](changes/registry-sketch.trim.path.md) | params |
| [solid.bounding\_solid](changes/registry-solid.bounding_solid.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.move](changes/registry-solid.move.md) | params |
| [solid.press\_pull](changes/registry-solid.press_pull.md) | params |
| [solid.rib](changes/registry-solid.rib.md) | params |
| [solid.split\_body](changes/registry-solid.split_body.md) | params |
| [solid.sweep](changes/registry-solid.sweep.md) | params |
| [solid.web](changes/registry-solid.web.md) | params |
| [timeline.export\_script](changes/registry-timeline.export_script.md) | params |
| [view.fit](changes/registry-view.fit.md) | params |
| [view.home](changes/registry-view.home.md) | params |
| [view.save](changes/registry-view.save.md) | params |
| [view.tool](changes/registry-view.tool.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.45.0/schema-changes-from-0.43.0.json)

## Typed schema changes from 0.43.0

161 added · 0 removed · 127 changed · 531 unchanged.

### Typed schema: added (161)

| Command | Change summary |
| --- | --- |
| [assembly.bom.item.set](changes/schema-assembly.bom.item.set.md) | New native record |
| [assembly.bom.renumber](changes/schema-assembly.bom.renumber.md) | New native record |
| [browser.find](changes/schema-browser.find.md) | New native record |
| [browser.toggle\_planes](changes/schema-browser.toggle_planes.md) | New native record |
| [browser.toggle\_reference](changes/schema-browser.toggle_reference.md) | New native record |
| [canvas.frame\_sketch](changes/schema-canvas.frame_sketch.md) | New native record |
| [drawing.annotations.align](changes/schema-drawing.annotations.align.md) | New native record |
| [drawing.annotations.space](changes/schema-drawing.annotations.space.md) | New native record |
| [drawing.balloon](changes/schema-drawing.balloon.md) | New native record |
| [drawing.balloon.add](changes/schema-drawing.balloon.add.md) | New native record |
| [drawing.balloon.auto](changes/schema-drawing.balloon.auto.md) | New native record |
| [drawing.balloon.edit](changes/schema-drawing.balloon.edit.md) | New native record |
| [drawing.balloon.inspect](changes/schema-drawing.balloon.inspect.md) | New native record |
| [drawing.balloon.repair](changes/schema-drawing.balloon.repair.md) | New native record |
| [drawing.break.preview](changes/schema-drawing.break.preview.md) | New native record |
| [drawing.centre\_mark](changes/schema-drawing.centre_mark.md) | New native record |
| [drawing.check](changes/schema-drawing.check.md) | New native record |
| [drawing.check.planned](changes/schema-drawing.check.planned.md) | New native record |
| [drawing.close](changes/schema-drawing.close.md) | New native record |
| [drawing.create](changes/schema-drawing.create.md) | New native record |
| [drawing.datum](changes/schema-drawing.datum.md) | New native record |
| [drawing.delete](changes/schema-drawing.delete.md) | New native record |
| [drawing.dimension](changes/schema-drawing.dimension.md) | New native record |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | New native record |
| [drawing.dimension.chain](changes/schema-drawing.dimension.chain.md) | New native record |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | New native record |
| [drawing.dimension.from\_model](changes/schema-drawing.dimension.from_model.md) | New native record |
| [drawing.dimension.from\_model.planned](changes/schema-drawing.dimension.from_model.planned.md) | New native record |
| [drawing.dimension.inspect](changes/schema-drawing.dimension.inspect.md) | New native record |
| [drawing.dimension.repair](changes/schema-drawing.dimension.repair.md) | New native record |
| [drawing.dimension.suggest](changes/schema-drawing.dimension.suggest.md) | New native record |
| [drawing.dimension.tidy](changes/schema-drawing.dimension.tidy.md) | New native record |
| [drawing.export](changes/schema-drawing.export.md) | New native record |
| [drawing.export.planned](changes/schema-drawing.export.planned.md) | New native record |
| [drawing.fill.delete](changes/schema-drawing.fill.delete.md) | New native record |
| [drawing.fill.edit](changes/schema-drawing.fill.edit.md) | New native record |
| [drawing.fill.inspect](changes/schema-drawing.fill.inspect.md) | New native record |
| [drawing.fill.profiles](changes/schema-drawing.fill.profiles.md) | New native record |
| [drawing.gdt](changes/schema-drawing.gdt.md) | New native record |
| [drawing.hatch](changes/schema-drawing.hatch.md) | New native record |
| [drawing.hole\_callout](changes/schema-drawing.hole_callout.md) | New native record |
| [drawing.image](changes/schema-drawing.image.md) | New native record |
| [drawing.image.add](changes/schema-drawing.image.add.md) | New native record |
| [drawing.inspect](changes/schema-drawing.inspect.md) | New native record |
| [drawing.leader](changes/schema-drawing.leader.md) | New native record |
| [drawing.line](changes/schema-drawing.line.md) | New native record |
| [drawing.list](changes/schema-drawing.list.md) | New native record |
| [drawing.note](changes/schema-drawing.note.md) | New native record |
| [drawing.note.add](changes/schema-drawing.note.add.md) | New native record |
| [drawing.note.chamfer](changes/schema-drawing.note.chamfer.md) | New native record |
| [drawing.note.edit](changes/schema-drawing.note.edit.md) | New native record |
| [drawing.note.inspect](changes/schema-drawing.note.inspect.md) | New native record |
| [drawing.open](changes/schema-drawing.open.md) | New native record |
| [drawing.parts\_list](changes/schema-drawing.parts_list.md) | New native record |
| [drawing.parts\_list.renumber](changes/schema-drawing.parts_list.renumber.md) | New native record |
| [drawing.pattern.delete](changes/schema-drawing.pattern.delete.md) | New native record |
| [drawing.pattern.import](changes/schema-drawing.pattern.import.md) | New native record |
| [drawing.pattern.inspect](changes/schema-drawing.pattern.inspect.md) | New native record |
| [drawing.print](changes/schema-drawing.print.md) | New native record |
| [drawing.properties](changes/schema-drawing.properties.md) | New native record |
| [drawing.properties.remove](changes/schema-drawing.properties.remove.md) | New native record |
| [drawing.properties.set](changes/schema-drawing.properties.set.md) | New native record |
| [drawing.replace\_model](changes/schema-drawing.replace_model.md) | New native record |
| [drawing.resources](changes/schema-drawing.resources.md) | New native record |
| [drawing.revise](changes/schema-drawing.revise.md) | New native record |
| [drawing.revise.planned](changes/schema-drawing.revise.planned.md) | New native record |
| [drawing.revision](changes/schema-drawing.revision.md) | New native record |
| [drawing.revision.add](changes/schema-drawing.revision.add.md) | New native record |
| [drawing.revision.delete](changes/schema-drawing.revision.delete.md) | New native record |
| [drawing.revision.edit](changes/schema-drawing.revision.edit.md) | New native record |
| [drawing.revision.tag.add](changes/schema-drawing.revision.tag.add.md) | New native record |
| [drawing.revision.tag.add.planned](changes/schema-drawing.revision.tag.add.planned.md) | New native record |
| [drawing.revision.tag.delete](changes/schema-drawing.revision.tag.delete.md) | New native record |
| [drawing.revision.tag.edit](changes/schema-drawing.revision.tag.edit.md) | New native record |
| [drawing.revision\_table](changes/schema-drawing.revision_table.md) | New native record |
| [drawing.scene](changes/schema-drawing.scene.md) | New native record |
| [drawing.scene.hit](changes/schema-drawing.scene.hit.md) | New native record |
| [drawing.scene.line](changes/schema-drawing.scene.line.md) | New native record |
| [drawing.set](changes/schema-drawing.set.md) | New native record |
| [drawing.sheet.add](changes/schema-drawing.sheet.add.md) | New native record |
| [drawing.sheet.delete](changes/schema-drawing.sheet.delete.md) | New native record |
| [drawing.sheet.reorder](changes/schema-drawing.sheet.reorder.md) | New native record |
| [drawing.sheet.set](changes/schema-drawing.sheet.set.md) | New native record |
| [drawing.sheet\_sketch](changes/schema-drawing.sheet_sketch.md) | New native record |
| [drawing.sketch.create](changes/schema-drawing.sketch.create.md) | New native record |
| [drawing.sketch.edit](changes/schema-drawing.sketch.edit.md) | New native record |
| [drawing.sketch.fill](changes/schema-drawing.sketch.fill.md) | New native record |
| [drawing.sketch.inspect](changes/schema-drawing.sketch.inspect.md) | New native record |
| [drawing.status](changes/schema-drawing.status.md) | New native record |
| [drawing.surface\_texture](changes/schema-drawing.surface_texture.md) | New native record |
| [drawing.symbol.define](changes/schema-drawing.symbol.define.md) | New native record |
| [drawing.symbol.delete](changes/schema-drawing.symbol.delete.md) | New native record |
| [drawing.symbol.edit](changes/schema-drawing.symbol.edit.md) | New native record |
| [drawing.table.add](changes/schema-drawing.table.add.md) | New native record |
| [drawing.table.delete](changes/schema-drawing.table.delete.md) | New native record |
| [drawing.table.edit](changes/schema-drawing.table.edit.md) | New native record |
| [drawing.table.edit.planned](changes/schema-drawing.table.edit.planned.md) | New native record |
| [drawing.table.inspect](changes/schema-drawing.table.inspect.md) | New native record |
| [drawing.template.apply](changes/schema-drawing.template.apply.md) | New native record |
| [drawing.template.list](changes/schema-drawing.template.list.md) | New native record |
| [drawing.template.save](changes/schema-drawing.template.save.md) | New native record |
| [drawing.title\_block.logo](changes/schema-drawing.title_block.logo.md) | New native record |
| [drawing.update](changes/schema-drawing.update.md) | New native record |
| [drawing.update.planned](changes/schema-drawing.update.planned.md) | New native record |
| [drawing.view.auxiliary](changes/schema-drawing.view.auxiliary.md) | New native record |
| [drawing.view.auxiliary.planned](changes/schema-drawing.view.auxiliary.planned.md) | New native record |
| [drawing.view.base](changes/schema-drawing.view.base.md) | New native record |
| [drawing.view.base.planned](changes/schema-drawing.view.base.planned.md) | New native record |
| [drawing.view.break](changes/schema-drawing.view.break.md) | New native record |
| [drawing.view.copy\_to\_sheet](changes/schema-drawing.view.copy_to_sheet.md) | New native record |
| [drawing.view.copy\_to\_sheet.planned](changes/schema-drawing.view.copy_to_sheet.planned.md) | New native record |
| [drawing.view.detail](changes/schema-drawing.view.detail.md) | New native record |
| [drawing.view.draft](changes/schema-drawing.view.draft.md) | New native record |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | New native record |
| [drawing.view.flat](changes/schema-drawing.view.flat.md) | New native record |
| [drawing.view.flat\_pattern](changes/schema-drawing.view.flat_pattern.md) | New native record |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | New native record |
| [drawing.view.move](changes/schema-drawing.view.move.md) | New native record |
| [drawing.view.move\_to\_sheet](changes/schema-drawing.view.move_to_sheet.md) | New native record |
| [drawing.view.move\_to\_sheet.planned](changes/schema-drawing.view.move_to_sheet.planned.md) | New native record |
| [drawing.view.pictorial](changes/schema-drawing.view.pictorial.md) | New native record |
| [drawing.view.projected](changes/schema-drawing.view.projected.md) | New native record |
| [drawing.view.projected.planned](changes/schema-drawing.view.projected.planned.md) | New native record |
| [drawing.view.projection\_for](changes/schema-drawing.view.projection_for.md) | New native record |
| [drawing.view.section](changes/schema-drawing.view.section.md) | New native record |
| [drawing.view.section.planned](changes/schema-drawing.view.section.planned.md) | New native record |
| [drawing.view.snapshot](changes/schema-drawing.view.snapshot.md) | New native record |
| [drawing.view.standard](changes/schema-drawing.view.standard.md) | New native record |
| [drawing.views.align](changes/schema-drawing.views.align.md) | New native record |
| [drawing.weld](changes/schema-drawing.weld.md) | New native record |
| [file.copy](changes/schema-file.copy.md) | New native record |
| [file.export\_sdf](changes/schema-file.export_sdf.md) | New native record |
| [file.gerber\_files](changes/schema-file.gerber_files.md) | New native record |
| [file.import](changes/schema-file.import.md) | New native record |
| [file.insert\_gerber](changes/schema-file.insert_gerber.md) | New native record |
| [file.move](changes/schema-file.move.md) | New native record |
| [file.trash](changes/schema-file.trash.md) | New native record |
| [occurrence.bom\_type](changes/schema-occurrence.bom_type.md) | New native record |
| [parts.seats](changes/schema-parts.seats.md) | New native record |
| [plugin.check](changes/schema-plugin.check.md) | New native record |
| [plugin.grants](changes/schema-plugin.grants.md) | New native record |
| [plugin.revoke](changes/schema-plugin.revoke.md) | New native record |
| [plugin.tools](changes/schema-plugin.tools.md) | New native record |
| [pointcloud.deviation](changes/schema-pointcloud.deviation.md) | New native record |
| [select.all](changes/schema-select.all.md) | New native record |
| [select.sharp\_edges](changes/schema-select.sharp_edges.md) | New native record |
| [sheet.measure\_body](changes/schema-sheet.measure_body.md) | New native record |
| [sheet.recognize](changes/schema-sheet.recognize.md) | New native record |
| [sheet.rule\_library](changes/schema-sheet.rule_library.md) | New native record |
| [sketch.constraint.along\_axis](changes/schema-sketch.constraint.along_axis.md) | New native record |
| [sketch.constraint.on\_plane](changes/schema-sketch.constraint.on_plane.md) | New native record |
| [sketch.spline.control\_knots](changes/schema-sketch.spline.control_knots.md) | New native record |
| [storage.delete\_blob](changes/schema-storage.delete_blob.md) | New native record |
| [storage.get](changes/schema-storage.get.md) | New native record |
| [storage.get\_blob](changes/schema-storage.get_blob.md) | New native record |
| [storage.list](changes/schema-storage.list.md) | New native record |
| [storage.patch](changes/schema-storage.patch.md) | New native record |
| [storage.put\_blob](changes/schema-storage.put_blob.md) | New native record |
| [storage.set](changes/schema-storage.set.md) | New native record |
| [ui.dialog\_ok](changes/schema-ui.dialog_ok.md) | New native record |
| [view.pick](changes/schema-view.pick.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (127)

| Command | Change summary |
| --- | --- |
| [assembly.bom](changes/schema-assembly.bom.md) | input: modified (6 paths), output: modified (31 paths) |
| [assembly.constraint.edit](changes/schema-assembly.constraint.edit.md) | input: modified (1 paths) |
| [body.rename](changes/schema-body.rename.md) | input: modified (1 paths) |
| [body.repair](changes/schema-body.repair.md) | output: modified (2 paths) |
| [browser.group](changes/schema-browser.group.md) | input: modified (2 paths) |
| [browser.rename\_group](changes/schema-browser.rename_group.md) | input: modified (1 paths) |
| [canvas.decal](changes/schema-canvas.decal.md) | input: modified (7 paths), output: modified (2 paths) |
| [canvas.edit](changes/schema-canvas.edit.md) | input: modified (2 paths) |
| [canvas.insert](changes/schema-canvas.insert.md) | input: modified (7 paths), output: modified (2 paths) |
| [canvas.to\_sketch](changes/schema-canvas.to_sketch.md) | output: modified (3 paths) |
| [component.create](changes/schema-component.create.md) | input: modified (2 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (12 paths) |
| [component.list](changes/schema-component.list.md) | output: modified (4 paths) |
| [component.metadata](changes/schema-component.metadata.md) | output: modified (3 paths) |
| [component.metadata.set](changes/schema-component.metadata.set.md) | input: modified (3 paths) |
| [component.rename](changes/schema-component.rename.md) | input: modified (1 paths) |
| [component.unlock](changes/schema-component.unlock.md) | output: modified (2 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (2 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (5 paths), output: modified (7 paths) |
| [document.inspect](changes/schema-document.inspect.md) | output: modified (7 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (6 paths), output: modified (4 paths) |
| [file.export\_3mf](changes/schema-file.export_3mf.md) | output: modified (2 paths) |
| [file.export\_obj](changes/schema-file.export_obj.md) | output: modified (2 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | output: modified (2 paths) |
| [file.export\_stl](changes/schema-file.export_stl.md) | output: modified (2 paths) |
| [file.export\_urdf](changes/schema-file.export_urdf.md) | input: modified (1 paths) |
| [file.insert\_mesh](changes/schema-file.insert_mesh.md) | input: modified (6 paths), output: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (7 paths), output: modified (4 paths) |
| [file.save](changes/schema-file.save.md) | output: modified (2 paths) |
| [file.save\_as](changes/schema-file.save_as.md) | output: modified (2 paths) |
| [file.save\_mesh](changes/schema-file.save_mesh.md) | output: modified (1 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (2 paths) |
| [frame.profile.insert](changes/schema-frame.profile.insert.md) | output: modified (3 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | input: modified (1 paths) |
| [inspect.interference](changes/schema-inspect.interference.md) | input: modified (1 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | output: modified (4 paths) |
| [inspect.section](changes/schema-inspect.section.md) | input: modified (8 paths), output: modified (6 paths) |
| [joint.create](changes/schema-joint.create.md) | input: modified (2 paths) |
| [joint.edit](changes/schema-joint.edit.md) | input: modified (3 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | input: modified (8 paths), output: modified (5 paths) |
| [joint.limits](changes/schema-joint.limits.md) | output: modified (2 paths) |
| [joint.list](changes/schema-joint.list.md) | input: modified (9 paths), output: modified (11 paths) |
| [joint.solve](changes/schema-joint.solve.md) | input: modified (1 paths), output: modified (2 paths) |
| [model.faces](changes/schema-model.faces.md) | output: modified (1 paths) |
| [occurrence.ground](changes/schema-occurrence.ground.md) | output: modified (8 paths) |
| [parameters.users](changes/schema-parameters.users.md) | output: modified (1 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (12 paths) |
| [plugin.install](changes/schema-plugin.install.md) | input: modified (1 paths), output: modified (11 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (14 paths) |
| [plugin.run](changes/schema-plugin.run.md) | input: modified (1 paths), output: modified (2 paths) |
| [pointcloud.insert](changes/schema-pointcloud.insert.md) | input: modified (2 paths) |
| [render.aging.describe](changes/schema-render.aging.describe.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [render.backends](changes/schema-render.backends.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [render.effects.describe](changes/schema-render.effects.describe.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [render.library.targets](changes/schema-render.library.targets.md) | input: modified (1 paths) |
| [render.scene](changes/schema-render.scene.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [sheet.convert](changes/schema-sheet.convert.md) | input: modified (13 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | input: modified (3 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | input: modified (1 paths) |
| [sheet.manage\_rules](changes/schema-sheet.manage_rules.md) | input: modified (3 paths), output: modified (2 paths) |
| [sheet.rules](changes/schema-sheet.rules.md) | output: modified (1 paths) |
| [sketch.arc.center\_point](changes/schema-sketch.arc.center_point.md) | input: modified (1 paths) |
| [sketch.arc.tangent](changes/schema-sketch.arc.tangent.md) | input: modified (2 paths) |
| [sketch.arc.three\_point](changes/schema-sketch.arc.three_point.md) | input: modified (1 paths) |
| [sketch.arc3d](changes/schema-sketch.arc3d.md) | input: modified (6 paths), output: modified (2 paths) |
| [sketch.blend\_curve](changes/schema-sketch.blend_curve.md) | input: modified (2 paths) |
| [sketch.break](changes/schema-sketch.break.md) | input: modified (2 paths) |
| [sketch.cancel](changes/schema-sketch.cancel.md) | output: modified (6 paths) |
| [sketch.circle.center](changes/schema-sketch.circle.center.md) | input: modified (1 paths) |
| [sketch.circle.three\_point](changes/schema-sketch.circle.three_point.md) | input: modified (1 paths) |
| [sketch.conic](changes/schema-sketch.conic.md) | input: modified (1 paths) |
| [sketch.constraint.coincident](changes/schema-sketch.constraint.coincident.md) | input: modified (4 paths), output: modified (1 paths) |
| [sketch.construction](changes/schema-sketch.construction.md) | output: modified (3 paths) |
| [sketch.delete](changes/schema-sketch.delete.md) | output: modified (3 paths) |
| [sketch.dimension](changes/schema-sketch.dimension.md) | output: modified (2 paths) |
| [sketch.dimension\_text](changes/schema-sketch.dimension_text.md) | output: modified (3 paths) |
| [sketch.drag](changes/schema-sketch.drag.md) | output: modified (3 paths) |
| [sketch.drag\_end](changes/schema-sketch.drag_end.md) | output: modified (3 paths) |
| [sketch.ellipse](changes/schema-sketch.ellipse.md) | input: modified (1 paths) |
| [sketch.fillet](changes/schema-sketch.fillet.md) | output: modified (2 paths) |
| [sketch.finish](changes/schema-sketch.finish.md) | output: modified (6 paths) |
| [sketch.glyphs](changes/schema-sketch.glyphs.md) | output: modified (2 paths) |
| [sketch.insert\_dxf](changes/schema-sketch.insert_dxf.md) | output: modified (1 paths) |
| [sketch.insert\_svg](changes/schema-sketch.insert_svg.md) | output: modified (1 paths) |
| [sketch.inspect](changes/schema-sketch.inspect.md) | output: modified (10 paths) |
| [sketch.line](changes/schema-sketch.line.md) | input: modified (1 paths) |
| [sketch.line.midpoint](changes/schema-sketch.line.midpoint.md) | input: modified (1 paths) |
| [sketch.line3d](changes/schema-sketch.line3d.md) | input: modified (5 paths), output: modified (2 paths) |
| [sketch.move\_point](changes/schema-sketch.move_point.md) | output: modified (3 paths) |
| [sketch.move\_points](changes/schema-sketch.move_points.md) | output: modified (3 paths) |
| [sketch.offset](changes/schema-sketch.offset.md) | output: modified (3 paths) |
| [sketch.options](changes/schema-sketch.options.md) | output: modified (3 paths) |
| [sketch.point](changes/schema-sketch.point.md) | input: modified (1 paths) |
| [sketch.point3d](changes/schema-sketch.point3d.md) | input: modified (4 paths), output: modified (2 paths) |
| [sketch.rectangle.center](changes/schema-sketch.rectangle.center.md) | input: modified (1 paths) |
| [sketch.rectangle.rounded](changes/schema-sketch.rectangle.rounded.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.rectangle.two\_point](changes/schema-sketch.rectangle.two_point.md) | input: modified (1 paths) |
| [sketch.redefine](changes/schema-sketch.redefine.md) | input: modified (3 paths), output: modified (2 paths) |
| [sketch.solve](changes/schema-sketch.solve.md) | output: modified (3 paths) |
| [sketch.spline.control\_point](changes/schema-sketch.spline.control_point.md) | input: modified (5 paths) |
| [sketch.spline.control\_point\_5](changes/schema-sketch.spline.control_point_5.md) | input: modified (5 paths) |
| [sketch.spline.fit\_point](changes/schema-sketch.spline.fit_point.md) | input: modified (4 paths) |
| [sketch.spline3d](changes/schema-sketch.spline3d.md) | input: modified (5 paths), output: modified (2 paths) |
| [sketch.transform](changes/schema-sketch.transform.md) | output: modified (2 paths) |
| [sketch.trim](changes/schema-sketch.trim.md) | input: modified (1 paths) |
| [solid.bounding\_solid](changes/schema-solid.bounding_solid.md) | input: modified (3 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (1 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (1 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.move](changes/schema-solid.move.md) | input: modified (4 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (1 paths), output: modified (2 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.press\_pull](changes/schema-solid.press_pull.md) | input: modified (1 paths) |
| [solid.rib](changes/schema-solid.rib.md) | input: modified (1 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (1 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (3 paths) |
| [solid.web](changes/schema-solid.web.md) | input: modified (1 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [timeline.export\_script](changes/schema-timeline.export_script.md) | output: modified (4 paths) |
| [timeline.group](changes/schema-timeline.group.md) | input: modified (1 paths) |
| [timeline.rename](changes/schema-timeline.rename.md) | input: modified (1 paths) |
| [timeline.rename\_group](changes/schema-timeline.rename_group.md) | input: modified (1 paths) |
| [view.list](changes/schema-view.list.md) | output: modified (3 paths) |
| [view.rename](changes/schema-view.rename.md) | input: modified (1 paths) |
| [view.save](changes/schema-view.save.md) | input: modified (5 paths) |
