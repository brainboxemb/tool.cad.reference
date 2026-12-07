{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.57.0",
  "title": "SolidCraft 0.57.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.57.0/changes-from-0.56.0.json)

## Registry changes from 0.56.0

12 added · 0 removed · 1078 changed · 0 unchanged.

### Registry: added (12)

| Command | Change summary |
| --- | --- |
| [component.save\_part](changes/registry-component.save_part.md) | New native record |
| [component.split\_all](changes/registry-component.split_all.md) | New native record |
| [drawing.open\_file](changes/registry-drawing.open_file.md) | New native record |
| [drawing.save\_file](changes/registry-drawing.save_file.md) | New native record |
| [inspect.control\_net](changes/registry-inspect.control_net.md) | New native record |
| [inspect.control\_net\_check](changes/registry-inspect.control_net_check.md) | New native record |
| [model.control\_net](changes/registry-model.control_net.md) | New native record |
| [route.create](changes/registry-route.create.md) | New native record |
| [route.delete](changes/registry-route.delete.md) | New native record |
| [route.edit](changes/registry-route.edit.md) | New native record |
| [route.list](changes/registry-route.list.md) | New native record |
| [sketch.set\_color](changes/registry-sketch.set_color.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (1078)

| Command | Change summary |
| --- | --- |
| [appearance.assign](changes/registry-appearance.assign.md) | state |
| [appearance.chain](changes/registry-appearance.chain.md) | state |
| [appearance.copy](changes/registry-appearance.copy.md) | state |
| [appearance.favorite](changes/registry-appearance.favorite.md) | state |
| [appearance.library](changes/registry-appearance.library.md) | state |
| [appearance.list](changes/registry-appearance.list.md) | state |
| [appearance.paint](changes/registry-appearance.paint.md) | state |
| [appearance.paste](changes/registry-appearance.paste.md) | state |
| [appearance.pick\_up](changes/registry-appearance.pick_up.md) | state |
| [appearance.replace](changes/registry-appearance.replace.md) | state |
| [assembly.bom](changes/registry-assembly.bom.md) | state |
| [assembly.bom.item.set](changes/registry-assembly.bom.item.set.md) | state |
| [assembly.bom.renumber](changes/registry-assembly.bom.renumber.md) | state |
| [assembly.constraint.create](changes/registry-assembly.constraint.create.md) | state |
| [assembly.constraint.edit](changes/registry-assembly.constraint.edit.md) | state |
| [assembly.mass\_properties](changes/registry-assembly.mass_properties.md) | state |
| [assembly.propagate](changes/registry-assembly.propagate.md) | state |
| [assembly.stability](changes/registry-assembly.stability.md) | state |
| [body.collision](changes/registry-body.collision.md) | state |
| [body.edge\_lines](changes/registry-body.edge_lines.md) | state |
| [body.print\_face](changes/registry-body.print_face.md) | state |
| [body.print\_faces](changes/registry-body.print_faces.md) | state |
| [body.remove\_history](changes/registry-body.remove_history.md) | state |
| [body.rename](changes/registry-body.rename.md) | state |
| [body.repair](changes/registry-body.repair.md) | state |
| [browser.collapse\_all](changes/registry-browser.collapse_all.md) | state |
| [browser.expand\_all](changes/registry-browser.expand_all.md) | state |
| [browser.find](changes/registry-browser.find.md) | state |
| [browser.group](changes/registry-browser.group.md) | state |
| [browser.isolate](changes/registry-browser.isolate.md) | state |
| [browser.move](changes/registry-browser.move.md) | state |
| [browser.opacity](changes/registry-browser.opacity.md) | state |
| [browser.order](changes/registry-browser.order.md) | state |
| [browser.rename\_group](changes/registry-browser.rename_group.md) | state |
| [browser.reparent](changes/registry-browser.reparent.md) | state |
| [browser.show\_hidden\_at](changes/registry-browser.show_hidden_at.md) | state |
| [browser.toggle\_planes](changes/registry-browser.toggle_planes.md) | state |
| [browser.toggle\_reference](changes/registry-browser.toggle_reference.md) | state |
| [browser.ungroup](changes/registry-browser.ungroup.md) | state |
| [browser.unisolate](changes/registry-browser.unisolate.md) | state |
| [browser.visibility](changes/registry-browser.visibility.md) | state |
| [canvas.calibrate](changes/registry-canvas.calibrate.md) | state |
| [canvas.decal](changes/registry-canvas.decal.md) | state |
| [canvas.delete](changes/registry-canvas.delete.md) | state |
| [canvas.edit](changes/registry-canvas.edit.md) | state |
| [canvas.frame\_sketch](changes/registry-canvas.frame_sketch.md) | state |
| [canvas.insert](changes/registry-canvas.insert.md) | state |
| [canvas.straighten](changes/registry-canvas.straighten.md) | state |
| [canvas.to\_sketch](changes/registry-canvas.to_sketch.md) | params, state |
| [component.activate](changes/registry-component.activate.md) | state |
| [component.activate.parent](changes/registry-component.activate.parent.md) | state |
| [component.break\_link](changes/registry-component.break_link.md) | state |
| [component.capture\_position](changes/registry-component.capture_position.md) | state |
| [component.copies](changes/registry-component.copies.md) | state |
| [component.copy\_bodies](changes/registry-component.copy_bodies.md) | state |
| [component.create](changes/registry-component.create.md) | state |
| [component.cycle\_color](changes/registry-component.cycle_color.md) | state |
| [component.delete](changes/registry-component.delete.md) | state |
| [component.edit\_in\_place](changes/registry-component.edit_in_place.md) | state |
| [component.extract](changes/registry-component.extract.md) | params, state |
| [component.finish\_edit](changes/registry-component.finish_edit.md) | state |
| [component.from\_bodies](changes/registry-component.from_bodies.md) | state |
| [component.hide\_history](changes/registry-component.hide_history.md) | state |
| [component.insert\_design](changes/registry-component.insert_design.md) | state |
| [component.link\_mode](changes/registry-component.link_mode.md) | state |
| [component.links](changes/registry-component.links.md) | state |
| [component.list](changes/registry-component.list.md) | state |
| [component.metadata](changes/registry-component.metadata.md) | state |
| [component.metadata.set](changes/registry-component.metadata.set.md) | state |
| [component.move\_bodies](changes/registry-component.move_bodies.md) | state |
| [component.move\_features](changes/registry-component.move_features.md) | state |
| [component.move\_sketches](changes/registry-component.move_sketches.md) | state |
| [component.move\_sketches.to\_parts](changes/registry-component.move_sketches.to_parts.md) | state |
| [component.paste\_from\_design](changes/registry-component.paste_from_design.md) | state |
| [component.paste\_new](changes/registry-component.paste_new.md) | state |
| [component.physical\_override](changes/registry-component.physical_override.md) | state |
| [component.properties](changes/registry-component.properties.md) | state |
| [component.relink](changes/registry-component.relink.md) | state |
| [component.rename](changes/registry-component.rename.md) | state |
| [component.replace\_with\_link](changes/registry-component.replace_with_link.md) | state |
| [component.revert\_position](changes/registry-component.revert_position.md) | state |
| [component.set\_color](changes/registry-component.set_color.md) | state |
| [component.set\_link\_parameters](changes/registry-component.set_link_parameters.md) | state |
| [component.show\_history](changes/registry-component.show_history.md) | state |
| [component.unlock](changes/registry-component.unlock.md) | state |
| [component.update\_links](changes/registry-component.update_links.md) | state |
| [config.activate](changes/registry-config.activate.md) | state |
| [config.column](changes/registry-config.column.md) | state |
| [config.configure](changes/registry-config.configure.md) | state |
| [config.preview](changes/registry-config.preview.md) | state |
| [config.row](changes/registry-config.row.md) | state |
| [config.rule](changes/registry-config.rule.md) | state |
| [config.rules](changes/registry-config.rules.md) | state |
| [config.table](changes/registry-config.table.md) | state |
| [config.update\_from\_design](changes/registry-config.update_from_design.md) | state |
| [construct.axis](changes/registry-construct.axis.md) | state |
| [construct.axis.edge](changes/registry-construct.axis.edge.md) | state |
| [construct.axis.normal\_to\_face](changes/registry-construct.axis.normal_to_face.md) | state |
| [construct.axis.through\_cylinder](changes/registry-construct.axis.through_cylinder.md) | state |
| [construct.axis.two\_planes](changes/registry-construct.axis.two_planes.md) | state |
| [construct.axis.two\_points](changes/registry-construct.axis.two_points.md) | state |
| [construct.plane](changes/registry-construct.plane.md) | state |
| [construct.plane.along\_path](changes/registry-construct.plane.along_path.md) | params, state |
| [construct.plane.at\_angle](changes/registry-construct.plane.at_angle.md) | state |
| [construct.plane.axis\_point](changes/registry-construct.plane.axis_point.md) | state |
| [construct.plane.midplane](changes/registry-construct.plane.midplane.md) | state |
| [construct.plane.offset](changes/registry-construct.plane.offset.md) | state |
| [construct.plane.perpendicular](changes/registry-construct.plane.perpendicular.md) | state |
| [construct.plane.square\_to\_line](changes/registry-construct.plane.square_to_line.md) | state |
| [construct.plane.tangent](changes/registry-construct.plane.tangent.md) | state |
| [construct.plane.three\_points](changes/registry-construct.plane.three_points.md) | state |
| [construct.plane.two\_edges](changes/registry-construct.plane.two_edges.md) | state |
| [construct.point](changes/registry-construct.point.md) | state |
| [construct.point.along\_path](changes/registry-construct.point.along_path.md) | params, state |
| [construct.point.average](changes/registry-construct.point.average.md) | state |
| [construct.point.center](changes/registry-construct.point.center.md) | state |
| [construct.point.edge\_plane](changes/registry-construct.point.edge_plane.md) | state |
| [construct.point.three\_planes](changes/registry-construct.point.three_planes.md) | state |
| [construct.point.two\_edges](changes/registry-construct.point.two_edges.md) | state |
| [construct.point.vertex](changes/registry-construct.point.vertex.md) | state |
| [contact.check](changes/registry-contact.check.md) | state |
| [contact.create](changes/registry-contact.create.md) | state |
| [contact.disable\_all](changes/registry-contact.disable_all.md) | state |
| [contact.edit](changes/registry-contact.edit.md) | state |
| [contact.enable\_all](changes/registry-contact.enable_all.md) | state |
| [contact.enable\_sets](changes/registry-contact.enable_sets.md) | state |
| [contact.list](changes/registry-contact.list.md) | state |
| [diagnostics.crash\_report](changes/registry-diagnostics.crash_report.md) | state |
| [diagnostics.crash\_reports](changes/registry-diagnostics.crash_reports.md) | state |
| [diagnostics.crash\_reports.clear](changes/registry-diagnostics.crash_reports.clear.md) | state |
| [diagnostics.crash\_test](changes/registry-diagnostics.crash_test.md) | state |
| [diagnostics.profile](changes/registry-diagnostics.profile.md) | state |
| [diagnostics.report\_issue](changes/registry-diagnostics.report_issue.md) | state |
| [diagnostics.report\_issue\_status](changes/registry-diagnostics.report_issue_status.md) | state |
| [diagnostics.validation](changes/registry-diagnostics.validation.md) | state |
| [doc.info](changes/registry-doc.info.md) | state |
| [doc.open](changes/registry-doc.open.md) | params, state |
| [doc.recover](changes/registry-doc.recover.md) | state |
| [doc.recovery\_discard](changes/registry-doc.recovery_discard.md) | state |
| [doc.recovery\_list](changes/registry-doc.recovery_list.md) | state |
| [document.activate](changes/registry-document.activate.md) | state |
| [document.certify\_geometry](changes/registry-document.certify_geometry.md) | state |
| [document.close](changes/registry-document.close.md) | state |
| [document.inspect](changes/registry-document.inspect.md) | state |
| [document.list](changes/registry-document.list.md) | state |
| [document.metadata](changes/registry-document.metadata.md) | state |
| [document.metadata.remove](changes/registry-document.metadata.remove.md) | state |
| [document.metadata.set](changes/registry-document.metadata.set.md) | state |
| [document.revision](changes/registry-document.revision.md) | state |
| [document.units](changes/registry-document.units.md) | state |
| [drawing.annotations.align](changes/registry-drawing.annotations.align.md) | state |
| [drawing.annotations.space](changes/registry-drawing.annotations.space.md) | state |
| [drawing.auto\_center\_mark.exclude](changes/registry-drawing.auto_center_mark.exclude.md) | state |
| [drawing.auto\_center\_mark.include](changes/registry-drawing.auto_center_mark.include.md) | state |
| [drawing.auto\_center\_mark.inspect](changes/registry-drawing.auto_center_mark.inspect.md) | params, state |
| [drawing.auto\_center\_mark.set](changes/registry-drawing.auto_center_mark.set.md) | params, state |
| [drawing.balloon](changes/registry-drawing.balloon.md) | state |
| [drawing.balloon.add](changes/registry-drawing.balloon.add.md) | state |
| [drawing.balloon.auto](changes/registry-drawing.balloon.auto.md) | state |
| [drawing.balloon.delete](changes/registry-drawing.balloon.delete.md) | state |
| [drawing.balloon.edit](changes/registry-drawing.balloon.edit.md) | state |
| [drawing.balloon.inspect](changes/registry-drawing.balloon.inspect.md) | state |
| [drawing.balloon.repair](changes/registry-drawing.balloon.repair.md) | state |
| [drawing.break.preview](changes/registry-drawing.break.preview.md) | state |
| [drawing.center\_line.add](changes/registry-drawing.center_line.add.md) | state |
| [drawing.center\_line.edit](changes/registry-drawing.center_line.edit.md) | state |
| [drawing.center\_line.inspect](changes/registry-drawing.center_line.inspect.md) | state |
| [drawing.center\_line.remove](changes/registry-drawing.center_line.remove.md) | state |
| [drawing.center\_mark.add](changes/registry-drawing.center_mark.add.md) | state |
| [drawing.center\_mark.edit](changes/registry-drawing.center_mark.edit.md) | state |
| [drawing.center\_mark.inspect](changes/registry-drawing.center_mark.inspect.md) | state |
| [drawing.center\_mark.remove](changes/registry-drawing.center_mark.remove.md) | state |
| [drawing.centre\_mark](changes/registry-drawing.centre_mark.md) | state |
| [drawing.check](changes/registry-drawing.check.md) | state |
| [drawing.check.planned](changes/registry-drawing.check.planned.md) | state |
| [drawing.close](changes/registry-drawing.close.md) | state |
| [drawing.create](changes/registry-drawing.create.md) | params, state |
| [drawing.datum](changes/registry-drawing.datum.md) | state |
| [drawing.delete](changes/registry-drawing.delete.md) | state |
| [drawing.dimension](changes/registry-drawing.dimension.md) | state |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params, state |
| [drawing.dimension.chain](changes/registry-drawing.dimension.chain.md) | state |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | params, state |
| [drawing.dimension.from\_model](changes/registry-drawing.dimension.from_model.md) | state |
| [drawing.dimension.from\_model.planned](changes/registry-drawing.dimension.from_model.planned.md) | state |
| [drawing.dimension.inspect](changes/registry-drawing.dimension.inspect.md) | state |
| [drawing.dimension.repair](changes/registry-drawing.dimension.repair.md) | state |
| [drawing.dimension.suggest](changes/registry-drawing.dimension.suggest.md) | state |
| [drawing.dimension.tidy](changes/registry-drawing.dimension.tidy.md) | state |
| [drawing.export](changes/registry-drawing.export.md) | state |
| [drawing.fill.delete](changes/registry-drawing.fill.delete.md) | state |
| [drawing.fill.edit](changes/registry-drawing.fill.edit.md) | state |
| [drawing.fill.inspect](changes/registry-drawing.fill.inspect.md) | state |
| [drawing.fill.profiles](changes/registry-drawing.fill.profiles.md) | state |
| [drawing.gdt](changes/registry-drawing.gdt.md) | state |
| [drawing.gdt.choices](changes/registry-drawing.gdt.choices.md) | state |
| [drawing.gdt.datum.add](changes/registry-drawing.gdt.datum.add.md) | state |
| [drawing.gdt.datum.edit](changes/registry-drawing.gdt.datum.edit.md) | state |
| [drawing.gdt.datum.inspect](changes/registry-drawing.gdt.datum.inspect.md) | state |
| [drawing.gdt.datum.remove](changes/registry-drawing.gdt.datum.remove.md) | state |
| [drawing.gdt.frame.add](changes/registry-drawing.gdt.frame.add.md) | state |
| [drawing.gdt.frame.edit](changes/registry-drawing.gdt.frame.edit.md) | state |
| [drawing.gdt.frame.inspect](changes/registry-drawing.gdt.frame.inspect.md) | state |
| [drawing.gdt.frame.remove](changes/registry-drawing.gdt.frame.remove.md) | state |
| [drawing.gdt.standard](changes/registry-drawing.gdt.standard.md) | state |
| [drawing.hardware\_callout.add](changes/registry-drawing.hardware_callout.add.md) | state |
| [drawing.hatch](changes/registry-drawing.hatch.md) | state |
| [drawing.hole\_callout](changes/registry-drawing.hole_callout.md) | state |
| [drawing.hole\_callout.planned](changes/registry-drawing.hole_callout.planned.md) | state |
| [drawing.image](changes/registry-drawing.image.md) | state |
| [drawing.image.add](changes/registry-drawing.image.add.md) | state |
| [drawing.inspect](changes/registry-drawing.inspect.md) | params, state |
| [drawing.leader](changes/registry-drawing.leader.md) | state |
| [drawing.line](changes/registry-drawing.line.md) | state |
| [drawing.list](changes/registry-drawing.list.md) | state |
| [drawing.note](changes/registry-drawing.note.md) | state |
| [drawing.note.add](changes/registry-drawing.note.add.md) | state |
| [drawing.note.chamfer](changes/registry-drawing.note.chamfer.md) | state |
| [drawing.note.delete](changes/registry-drawing.note.delete.md) | state |
| [drawing.note.edit](changes/registry-drawing.note.edit.md) | state |
| [drawing.note.inspect](changes/registry-drawing.note.inspect.md) | state |
| [drawing.object.move](changes/registry-drawing.object.move.md) | state |
| [drawing.open](changes/registry-drawing.open.md) | state |
| [drawing.parts\_list](changes/registry-drawing.parts_list.md) | state |
| [drawing.parts\_list.renumber](changes/registry-drawing.parts_list.renumber.md) | state |
| [drawing.pattern.delete](changes/registry-drawing.pattern.delete.md) | state |
| [drawing.pattern.import](changes/registry-drawing.pattern.import.md) | state |
| [drawing.pattern.inspect](changes/registry-drawing.pattern.inspect.md) | state |
| [drawing.print](changes/registry-drawing.print.md) | state |
| [drawing.properties](changes/registry-drawing.properties.md) | state |
| [drawing.properties.remove](changes/registry-drawing.properties.remove.md) | state |
| [drawing.properties.set](changes/registry-drawing.properties.set.md) | state |
| [drawing.replace\_model](changes/registry-drawing.replace_model.md) | state |
| [drawing.resources](changes/registry-drawing.resources.md) | state |
| [drawing.revise](changes/registry-drawing.revise.md) | state |
| [drawing.revise.planned](changes/registry-drawing.revise.planned.md) | state |
| [drawing.revision](changes/registry-drawing.revision.md) | state |
| [drawing.revision.add](changes/registry-drawing.revision.add.md) | state |
| [drawing.revision.delete](changes/registry-drawing.revision.delete.md) | state |
| [drawing.revision.edit](changes/registry-drawing.revision.edit.md) | state |
| [drawing.revision.tag.add](changes/registry-drawing.revision.tag.add.md) | state |
| [drawing.revision.tag.add.planned](changes/registry-drawing.revision.tag.add.planned.md) | state |
| [drawing.revision.tag.delete](changes/registry-drawing.revision.tag.delete.md) | state |
| [drawing.revision.tag.edit](changes/registry-drawing.revision.tag.edit.md) | state |
| [drawing.revision\_table](changes/registry-drawing.revision_table.md) | state |
| [drawing.scene](changes/registry-drawing.scene.md) | state |
| [drawing.scene.hit](changes/registry-drawing.scene.hit.md) | state |
| [drawing.scene.line](changes/registry-drawing.scene.line.md) | state |
| [drawing.set](changes/registry-drawing.set.md) | params, state |
| [drawing.sheet.add](changes/registry-drawing.sheet.add.md) | state |
| [drawing.sheet.delete](changes/registry-drawing.sheet.delete.md) | state |
| [drawing.sheet.reorder](changes/registry-drawing.sheet.reorder.md) | state |
| [drawing.sheet.set](changes/registry-drawing.sheet.set.md) | state |
| [drawing.sheet\_sketch](changes/registry-drawing.sheet_sketch.md) | state |
| [drawing.sketch.create](changes/registry-drawing.sketch.create.md) | state |
| [drawing.sketch.edit](changes/registry-drawing.sketch.edit.md) | state |
| [drawing.sketch.fill](changes/registry-drawing.sketch.fill.md) | state |
| [drawing.sketch.inspect](changes/registry-drawing.sketch.inspect.md) | state |
| [drawing.status](changes/registry-drawing.status.md) | state |
| [drawing.surface\_texture](changes/registry-drawing.surface_texture.md) | state |
| [drawing.symbol.define](changes/registry-drawing.symbol.define.md) | state |
| [drawing.symbol.delete](changes/registry-drawing.symbol.delete.md) | state |
| [drawing.symbol.edit](changes/registry-drawing.symbol.edit.md) | state |
| [drawing.symbol.place](changes/registry-drawing.symbol.place.md) | state |
| [drawing.symbol.placed.delete](changes/registry-drawing.symbol.placed.delete.md) | state |
| [drawing.symbol.placed.edit](changes/registry-drawing.symbol.placed.edit.md) | state |
| [drawing.symbol.placed.inspect](changes/registry-drawing.symbol.placed.inspect.md) | state |
| [drawing.table.add](changes/registry-drawing.table.add.md) | state |
| [drawing.table.delete](changes/registry-drawing.table.delete.md) | state |
| [drawing.table.edit](changes/registry-drawing.table.edit.md) | state |
| [drawing.table.edit.planned](changes/registry-drawing.table.edit.planned.md) | state |
| [drawing.table.inspect](changes/registry-drawing.table.inspect.md) | state |
| [drawing.template.apply](changes/registry-drawing.template.apply.md) | params, state |
| [drawing.template.list](changes/registry-drawing.template.list.md) | state |
| [drawing.template.save](changes/registry-drawing.template.save.md) | params, state |
| [drawing.title\_block.logo](changes/registry-drawing.title_block.logo.md) | state |
| [drawing.update](changes/registry-drawing.update.md) | state |
| [drawing.update.planned](changes/registry-drawing.update.planned.md) | state |
| [drawing.view.auxiliary](changes/registry-drawing.view.auxiliary.md) | params, state |
| [drawing.view.auxiliary.planned](changes/registry-drawing.view.auxiliary.planned.md) | state |
| [drawing.view.base](changes/registry-drawing.view.base.md) | params, state |
| [drawing.view.base.planned](changes/registry-drawing.view.base.planned.md) | state |
| [drawing.view.break](changes/registry-drawing.view.break.md) | state |
| [drawing.view.copy\_to\_sheet](changes/registry-drawing.view.copy_to_sheet.md) | state |
| [drawing.view.copy\_to\_sheet.planned](changes/registry-drawing.view.copy_to_sheet.planned.md) | state |
| [drawing.view.detail](changes/registry-drawing.view.detail.md) | state |
| [drawing.view.detail.planned](changes/registry-drawing.view.detail.planned.md) | state |
| [drawing.view.draft](changes/registry-drawing.view.draft.md) | state |
| [drawing.view.edit](changes/registry-drawing.view.edit.md) | params, state |
| [drawing.view.flat](changes/registry-drawing.view.flat.md) | state |
| [drawing.view.flat\_pattern](changes/registry-drawing.view.flat_pattern.md) | state |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params, state |
| [drawing.view.move](changes/registry-drawing.view.move.md) | state |
| [drawing.view.move\_to\_sheet](changes/registry-drawing.view.move_to_sheet.md) | state |
| [drawing.view.move\_to\_sheet.planned](changes/registry-drawing.view.move_to_sheet.planned.md) | state |
| [drawing.view.pictorial](changes/registry-drawing.view.pictorial.md) | state |
| [drawing.view.projected](changes/registry-drawing.view.projected.md) | state |
| [drawing.view.projected.planned](changes/registry-drawing.view.projected.planned.md) | state |
| [drawing.view.projection\_for](changes/registry-drawing.view.projection_for.md) | state |
| [drawing.view.section](changes/registry-drawing.view.section.md) | params, state |
| [drawing.view.section.planned](changes/registry-drawing.view.section.planned.md) | state |
| [drawing.view.snapshot](changes/registry-drawing.view.snapshot.md) | state |
| [drawing.view.standard](changes/registry-drawing.view.standard.md) | state |
| [drawing.views.align](changes/registry-drawing.views.align.md) | state |
| [drawing.weld](changes/registry-drawing.weld.md) | state |
| [edit.checkpoint](changes/registry-edit.checkpoint.md) | state |
| [edit.redo](changes/registry-edit.redo.md) | state |
| [edit.repeat](changes/registry-edit.repeat.md) | state |
| [edit.restore\_checkpoint](changes/registry-edit.restore_checkpoint.md) | state |
| [edit.undo](changes/registry-edit.undo.md) | state |
| [engine.commands](changes/registry-engine.commands.md) | state |
| [engine.describe](changes/registry-engine.describe.md) | state |
| [explode.create](changes/registry-explode.create.md) | state |
| [explode.delete](changes/registry-explode.delete.md) | state |
| [explode.list](changes/registry-explode.list.md) | state |
| [explode.show](changes/registry-explode.show.md) | state |
| [expr.evaluate](changes/registry-expr.evaluate.md) | params, state |
| [face.delete](changes/registry-face.delete.md) | state |
| [file.copy](changes/registry-file.copy.md) | state |
| [file.export](changes/registry-file.export.md) | state |
| [file.export\_3mf](changes/registry-file.export_3mf.md) | state |
| [file.export\_mjcf](changes/registry-file.export_mjcf.md) | state |
| [file.export\_obj](changes/registry-file.export_obj.md) | state |
| [file.export\_sdf](changes/registry-file.export_sdf.md) | state |
| [file.export\_step](changes/registry-file.export_step.md) | state |
| [file.export\_stl](changes/registry-file.export_stl.md) | state |
| [file.export\_urdf](changes/registry-file.export_urdf.md) | state |
| [file.export\_urdf\_options](changes/registry-file.export_urdf_options.md) | state |
| [file.export\_view\_dxf](changes/registry-file.export_view_dxf.md) | state |
| [file.gerber\_files](changes/registry-file.gerber_files.md) | state |
| [file.gpg\_keys](changes/registry-file.gpg_keys.md) | state |
| [file.import](changes/registry-file.import.md) | state |
| [file.import\_cache\_clear](changes/registry-file.import_cache_clear.md) | state |
| [file.insert\_gerber](changes/registry-file.insert_gerber.md) | label, params, state |
| [file.insert\_mesh](changes/registry-file.insert_mesh.md) | state |
| [file.insert\_step](changes/registry-file.insert_step.md) | params, state |
| [file.locks](changes/registry-file.locks.md) | state |
| [file.move](changes/registry-file.move.md) | state |
| [file.new](changes/registry-file.new.md) | state |
| [file.open\_in\_easyprint](changes/registry-file.open_in_easyprint.md) | state |
| [file.package](changes/registry-file.package.md) | state |
| [file.revert\_saved](changes/registry-file.revert_saved.md) | state |
| [file.save](changes/registry-file.save.md) | state |
| [file.save\_all](changes/registry-file.save_all.md) | state |
| [file.save\_as](changes/registry-file.save_as.md) | state |
| [file.save\_mesh](changes/registry-file.save_mesh.md) | state |
| [file.send\_to\_slicer](changes/registry-file.send_to_slicer.md) | state |
| [file.slicers](changes/registry-file.slicers.md) | state |
| [file.stl\_to\_step](changes/registry-file.stl_to_step.md) | state |
| [file.trash](changes/registry-file.trash.md) | state |
| [file.verify](changes/registry-file.verify.md) | state |
| [file.verify\_export](changes/registry-file.verify_export.md) | state |
| [form.blend.export](changes/registry-form.blend.export.md) | state |
| [form.blend.import](changes/registry-form.blend.import.md) | state |
| [form.edit](changes/registry-form.edit.md) | state |
| [form.pipe](changes/registry-form.pipe.md) | state |
| [form.prototype.close](changes/registry-form.prototype.close.md) | state |
| [form.prototype.commit](changes/registry-form.prototype.commit.md) | state |
| [form.prototype.create](changes/registry-form.prototype.create.md) | state |
| [form.prototype.extrude\_drag](changes/registry-form.prototype.extrude_drag.md) | state |
| [form.prototype.finish\_options](changes/registry-form.prototype.finish_options.md) | state |
| [form.prototype.insert\_edge](changes/registry-form.prototype.insert_edge.md) | state |
| [form.prototype.insert\_loop](changes/registry-form.prototype.insert_loop.md) | state |
| [form.prototype.insert\_points](changes/registry-form.prototype.insert_points.md) | state |
| [form.prototype.inspect](changes/registry-form.prototype.inspect.md) | state |
| [form.prototype.match](changes/registry-form.prototype.match.md) | state |
| [form.prototype.parameters](changes/registry-form.prototype.parameters.md) | state |
| [form.prototype.project](changes/registry-form.prototype.project.md) | state |
| [form.prototype.quality](changes/registry-form.prototype.quality.md) | state |
| [form.prototype.redo](changes/registry-form.prototype.redo.md) | state |
| [form.prototype.refine](changes/registry-form.prototype.refine.md) | state |
| [form.prototype.set\_surface\_vertices](changes/registry-form.prototype.set_surface_vertices.md) | state |
| [form.prototype.set\_vertices](changes/registry-form.prototype.set_vertices.md) | state |
| [form.prototype.symmetry](changes/registry-form.prototype.symmetry.md) | state |
| [form.prototype.tool.apply](changes/registry-form.prototype.tool.apply.md) | state |
| [form.prototype.tool.begin](changes/registry-form.prototype.tool.begin.md) | state |
| [form.prototype.tool.cancel](changes/registry-form.prototype.tool.cancel.md) | state |
| [form.prototype.tool.preview](changes/registry-form.prototype.tool.preview.md) | state |
| [form.prototype.topology](changes/registry-form.prototype.topology.md) | state |
| [form.prototype.transform](changes/registry-form.prototype.transform.md) | state |
| [form.prototype.undo](changes/registry-form.prototype.undo.md) | state |
| [form.prototype.unweld](changes/registry-form.prototype.unweld.md) | state |
| [form.prototype.validate](changes/registry-form.prototype.validate.md) | state |
| [form.prototype.weld](changes/registry-form.prototype.weld.md) | state |
| [form.refined\_weld](changes/registry-form.refined_weld.md) | state |
| [form.refined\_weld.remove](changes/registry-form.refined_weld.remove.md) | state |
| [form.repair](changes/registry-form.repair.md) | state |
| [form.surface](changes/registry-form.surface.md) | state |
| [frame.cope](changes/registry-frame.cope.md) | state |
| [frame.end\_cap](changes/registry-frame.end_cap.md) | state |
| [frame.end\_plate](changes/registry-frame.end_plate.md) | state |
| [frame.end\_plate.inspect](changes/registry-frame.end_plate.inspect.md) | state |
| [frame.export\_cope\_dxf](changes/registry-frame.export_cope_dxf.md) | state |
| [frame.gusset](changes/registry-frame.gusset.md) | state |
| [frame.member](changes/registry-frame.member.md) | state |
| [frame.multi\_trim](changes/registry-frame.multi_trim.md) | state |
| [frame.plate](changes/registry-frame.plate.md) | state |
| [frame.profile.insert](changes/registry-frame.profile.insert.md) | state |
| [frame.profile.list](changes/registry-frame.profile.list.md) | state |
| [frame.profile.properties](changes/registry-frame.profile.properties.md) | state |
| [frame.remove\_member](changes/registry-frame.remove_member.md) | state |
| [frame.rotate\_member](changes/registry-frame.rotate_member.md) | state |
| [frame.trim](changes/registry-frame.trim.md) | state |
| [gear.edit](changes/registry-gear.edit.md) | state |
| [gear.insert](changes/registry-gear.insert.md) | state |
| [generator.check](changes/registry-generator.check.md) | state |
| [generator.code](changes/registry-generator.code.md) | state |
| [generator.insert](changes/registry-generator.insert.md) | state |
| [generator.list](changes/registry-generator.list.md) | state |
| [generator.parse](changes/registry-generator.parse.md) | state |
| [generator.template](changes/registry-generator.template.md) | state |
| [inspect.accessibility](changes/registry-inspect.accessibility.md) | state |
| [inspect.analysis](changes/registry-inspect.analysis.md) | state |
| [inspect.center\_of\_mass](changes/registry-inspect.center_of_mass.md) | state |
| [inspect.classify\_points](changes/registry-inspect.classify_points.md) | state |
| [inspect.clearance](changes/registry-inspect.clearance.md) | state |
| [inspect.colored\_components](changes/registry-inspect.colored_components.md) | state |
| [inspect.compare](changes/registry-inspect.compare.md) | params, state |
| [inspect.compare\_picture](changes/registry-inspect.compare_picture.md) | state |
| [inspect.continuity](changes/registry-inspect.continuity.md) | state |
| [inspect.curvature\_comb](changes/registry-inspect.curvature_comb.md) | state |
| [inspect.curvature\_map](changes/registry-inspect.curvature_map.md) | state |
| [inspect.draft](changes/registry-inspect.draft.md) | state |
| [inspect.environment\_map](changes/registry-inspect.environment_map.md) | state |
| [inspect.fastener\_rationalize](changes/registry-inspect.fastener_rationalize.md) | state |
| [inspect.free\_occurrences](changes/registry-inspect.free_occurrences.md) | params, state |
| [inspect.hole\_stacks](changes/registry-inspect.hole_stacks.md) | state |
| [inspect.holes](changes/registry-inspect.holes.md) | state |
| [inspect.interference](changes/registry-inspect.interference.md) | state |
| [inspect.isocurve](changes/registry-inspect.isocurve.md) | state |
| [inspect.machinability](changes/registry-inspect.machinability.md) | state |
| [inspect.measure](changes/registry-inspect.measure.md) | state |
| [inspect.minimum\_radius](changes/registry-inspect.minimum_radius.md) | state |
| [inspect.overhang](changes/registry-inspect.overhang.md) | state |
| [inspect.overhang.report](changes/registry-inspect.overhang.report.md) | state |
| [inspect.parameter\_sweep](changes/registry-inspect.parameter_sweep.md) | state |
| [inspect.parameter\_variants](changes/registry-inspect.parameter_variants.md) | state |
| [inspect.section](changes/registry-inspect.section.md) | state |
| [inspect.section.delete](changes/registry-inspect.section.delete.md) | state |
| [inspect.section.list](changes/registry-inspect.section.list.md) | state |
| [inspect.section.rename](changes/registry-inspect.section.rename.md) | state |
| [inspect.section.save](changes/registry-inspect.section.save.md) | state |
| [inspect.section.show](changes/registry-inspect.section.show.md) | state |
| [inspect.silhouette](changes/registry-inspect.silhouette.md) | state |
| [inspect.socket\_reach](changes/registry-inspect.socket_reach.md) | state |
| [inspect.sweep\_clearance](changes/registry-inspect.sweep_clearance.md) | state |
| [inspect.thickness](changes/registry-inspect.thickness.md) | params, state |
| [inspect.tolerance\_stack](changes/registry-inspect.tolerance_stack.md) | state |
| [inspect.where\_used](changes/registry-inspect.where_used.md) | state |
| [inspect.zebra](changes/registry-inspect.zebra.md) | state |
| [joint.as\_built](changes/registry-joint.as_built.md) | state |
| [joint.cam](changes/registry-joint.cam.md) | state |
| [joint.create](changes/registry-joint.create.md) | state |
| [joint.delete](changes/registry-joint.delete.md) | state |
| [joint.drive](changes/registry-joint.drive.md) | state |
| [joint.dynamics](changes/registry-joint.dynamics.md) | state |
| [joint.edit](changes/registry-joint.edit.md) | state |
| [joint.find\_limits](changes/registry-joint.find_limits.md) | state |
| [joint.gear](changes/registry-joint.gear.md) | state |
| [joint.inspect](changes/registry-joint.inspect.md) | state |
| [joint.limits](changes/registry-joint.limits.md) | state |
| [joint.list](changes/registry-joint.list.md) | params, state |
| [joint.motion\_link](changes/registry-joint.motion_link.md) | state |
| [joint.origin](changes/registry-joint.origin.md) | state |
| [joint.origin\_frame](changes/registry-joint.origin_frame.md) | state |
| [joint.rack\_pinion](changes/registry-joint.rack_pinion.md) | state |
| [joint.reach](changes/registry-joint.reach.md) | state |
| [joint.rigid\_group](changes/registry-joint.rigid_group.md) | state |
| [joint.screw](changes/registry-joint.screw.md) | state |
| [joint.solve](changes/registry-joint.solve.md) | state |
| [joint.sweep](changes/registry-joint.sweep.md) | state |
| [layout.apply](changes/registry-layout.apply.md) | state |
| [layout.delete](changes/registry-layout.delete.md) | state |
| [layout.get](changes/registry-layout.get.md) | state |
| [layout.reset](changes/registry-layout.reset.md) | state |
| [layout.save](changes/registry-layout.save.md) | state |
| [layout.workspace.select](changes/registry-layout.workspace.select.md) | state |
| [library.apply](changes/registry-library.apply.md) | state |
| [library.export](changes/registry-library.export.md) | state |
| [library.inspect](changes/registry-library.inspect.md) | state |
| [material.assign](changes/registry-material.assign.md) | state |
| [material.create](changes/registry-material.create.md) | state |
| [material.delete](changes/registry-material.delete.md) | state |
| [material.edit](changes/registry-material.edit.md) | state |
| [material.inspect](changes/registry-material.inspect.md) | state |
| [material.list](changes/registry-material.list.md) | state |
| [material.properties.directional](changes/registry-material.properties.directional.md) | state |
| [material.properties.validate](changes/registry-material.properties.validate.md) | state |
| [mesh.convert](changes/registry-mesh.convert.md) | state |
| [mesh.reduce](changes/registry-mesh.reduce.md) | state |
| [mesh.section\_stack](changes/registry-mesh.section_stack.md) | state |
| [model.body\_features](changes/registry-model.body_features.md) | state |
| [model.edges](changes/registry-model.edges.md) | state |
| [model.faces](changes/registry-model.faces.md) | state |
| [model.mesh](changes/registry-model.mesh.md) | state |
| [model.threads](changes/registry-model.threads.md) | state |
| [motion.delete](changes/registry-motion.delete.md) | state |
| [motion.export](changes/registry-motion.export.md) | state |
| [motion.export\_animation](changes/registry-motion.export_animation.md) | state |
| [motion.interference](changes/registry-motion.interference.md) | state |
| [motion.list](changes/registry-motion.list.md) | state |
| [motion.load\_case](changes/registry-motion.load_case.md) | state |
| [motion.play](changes/registry-motion.play.md) | state |
| [motion.plot](changes/registry-motion.plot.md) | state |
| [motion.simulate](changes/registry-motion.simulate.md) | state |
| [motion.study](changes/registry-motion.study.md) | state |
| [motion.trace](changes/registry-motion.trace.md) | state |
| [motion.trace.edit](changes/registry-motion.trace.edit.md) | state |
| [motion.trace.keep](changes/registry-motion.trace.keep.md) | state |
| [named\_selection.apply](changes/registry-named_selection.apply.md) | state |
| [named\_selection.delete](changes/registry-named_selection.delete.md) | state |
| [named\_selection.list](changes/registry-named_selection.list.md) | state |
| [named\_selection.rename](changes/registry-named_selection.rename.md) | state |
| [named\_selection.save](changes/registry-named_selection.save.md) | state |
| [named\_selection.update](changes/registry-named_selection.update.md) | state |
| [note.add](changes/registry-note.add.md) | icon, panel, state, tab |
| [note.delete](changes/registry-note.delete.md) | state |
| [note.list](changes/registry-note.list.md) | state |
| [note.update](changes/registry-note.update.md) | state |
| [occurrence.align](changes/registry-occurrence.align.md) | state |
| [occurrence.bom\_type](changes/registry-occurrence.bom_type.md) | state |
| [occurrence.copy](changes/registry-occurrence.copy.md) | state |
| [occurrence.drag](changes/registry-occurrence.drag.md) | state |
| [occurrence.enable](changes/registry-occurrence.enable.md) | state |
| [occurrence.ground](changes/registry-occurrence.ground.md) | state |
| [occurrence.move](changes/registry-occurrence.move.md) | state |
| [occurrence.properties](changes/registry-occurrence.properties.md) | state |
| [occurrence.reparent](changes/registry-occurrence.reparent.md) | state |
| [panel.action](changes/registry-panel.action.md) | state |
| [panel.activate](changes/registry-panel.activate.md) | state |
| [panel.close](changes/registry-panel.close.md) | state |
| [panel.collapse](changes/registry-panel.collapse.md) | state |
| [panel.dismiss](changes/registry-panel.dismiss.md) | state |
| [panel.float](changes/registry-panel.float.md) | state |
| [panel.focus](changes/registry-panel.focus.md) | state |
| [panel.focus.next](changes/registry-panel.focus.next.md) | state |
| [panel.focus.previous](changes/registry-panel.focus.previous.md) | state |
| [panel.list](changes/registry-panel.list.md) | state |
| [panel.move](changes/registry-panel.move.md) | state |
| [panel.move.next\_zone](changes/registry-panel.move.next_zone.md) | state |
| [panel.native\_close](changes/registry-panel.native_close.md) | state |
| [panel.open](changes/registry-panel.open.md) | state |
| [panel.peek](changes/registry-panel.peek.md) | state |
| [panel.popout](changes/registry-panel.popout.md) | state |
| [panel.reset\_pair](changes/registry-panel.reset_pair.md) | state |
| [panel.resize](changes/registry-panel.resize.md) | state |
| [panel.resize\_pair](changes/registry-panel.resize_pair.md) | state |
| [panel.sash.down](changes/registry-panel.sash.down.md) | state |
| [panel.sash.left](changes/registry-panel.sash.left.md) | state |
| [panel.sash.reset](changes/registry-panel.sash.reset.md) | state |
| [panel.sash.right](changes/registry-panel.sash.right.md) | state |
| [panel.sash.up](changes/registry-panel.sash.up.md) | state |
| [panel.toggle](changes/registry-panel.toggle.md) | state |
| [parameters.add](changes/registry-parameters.add.md) | state |
| [parameters.change](changes/registry-parameters.change.md) | params, state |
| [parameters.comment](changes/registry-parameters.comment.md) | state |
| [parameters.complete](changes/registry-parameters.complete.md) | state |
| [parameters.delete](changes/registry-parameters.delete.md) | state |
| [parameters.export](changes/registry-parameters.export.md) | state |
| [parameters.favorite](changes/registry-parameters.favorite.md) | state |
| [parameters.graph](changes/registry-parameters.graph.md) | state |
| [parameters.import](changes/registry-parameters.import.md) | state |
| [parameters.list](changes/registry-parameters.list.md) | state |
| [parameters.move](changes/registry-parameters.move.md) | state |
| [parameters.name\_driven](changes/registry-parameters.name_driven.md) | state |
| [parameters.rename](changes/registry-parameters.rename.md) | state |
| [parameters.users](changes/registry-parameters.users.md) | state |
| [parts.fastener](changes/registry-parts.fastener.md) | state |
| [parts.insert](changes/registry-parts.insert.md) | state |
| [parts.library](changes/registry-parts.library.md) | state |
| [parts.resize](changes/registry-parts.resize.md) | state |
| [parts.seats](changes/registry-parts.seats.md) | state |
| [plastic.assign\_rule](changes/registry-plastic.assign_rule.md) | state |
| [plastic.boss](changes/registry-plastic.boss.md) | state |
| [plastic.lip](changes/registry-plastic.lip.md) | state |
| [plastic.manage\_rules](changes/registry-plastic.manage_rules.md) | state |
| [plastic.rest](changes/registry-plastic.rest.md) | state |
| [plastic.rules](changes/registry-plastic.rules.md) | state |
| [plastic.snap\_fit](changes/registry-plastic.snap_fit.md) | state |
| [plugin.check](changes/registry-plugin.check.md) | state |
| [plugin.edit](changes/registry-plugin.edit.md) | state |
| [plugin.grants](changes/registry-plugin.grants.md) | state |
| [plugin.inspect](changes/registry-plugin.inspect.md) | state |
| [plugin.install](changes/registry-plugin.install.md) | state |
| [plugin.list](changes/registry-plugin.list.md) | state |
| [plugin.precompile](changes/registry-plugin.precompile.md) | state |
| [plugin.preview](changes/registry-plugin.preview.md) | state |
| [plugin.remove](changes/registry-plugin.remove.md) | state |
| [plugin.revoke](changes/registry-plugin.revoke.md) | state |
| [plugin.run](changes/registry-plugin.run.md) | state |
| [plugin.screen](changes/registry-plugin.screen.md) | state |
| [plugin.screen\_run](changes/registry-plugin.screen_run.md) | state |
| [plugin.screens](changes/registry-plugin.screens.md) | state |
| [plugin.tools](changes/registry-plugin.tools.md) | state |
| [pointcloud.delete](changes/registry-pointcloud.delete.md) | state |
| [pointcloud.deviation](changes/registry-pointcloud.deviation.md) | state |
| [pointcloud.edit](changes/registry-pointcloud.edit.md) | state |
| [pointcloud.insert](changes/registry-pointcloud.insert.md) | state |
| [pointcloud.list](changes/registry-pointcloud.list.md) | state |
| [pointcloud.reload](changes/registry-pointcloud.reload.md) | state |
| [pulley.insert](changes/registry-pulley.insert.md) | state |
| [render.aging.describe](changes/registry-render.aging.describe.md) | state |
| [render.backends](changes/registry-render.backends.md) | state |
| [render.batch](changes/registry-render.batch.md) | state |
| [render.camera.fit](changes/registry-render.camera.fit.md) | state |
| [render.camera.get](changes/registry-render.camera.get.md) | state |
| [render.camera.set](changes/registry-render.camera.set.md) | state |
| [render.cancel](changes/registry-render.cancel.md) | state |
| [render.coat.bind](changes/registry-render.coat.bind.md) | state |
| [render.coat.unbind](changes/registry-render.coat.unbind.md) | state |
| [render.compare](changes/registry-render.compare.md) | state |
| [render.compare.divider](changes/registry-render.compare.divider.md) | state |
| [render.effects.describe](changes/registry-render.effects.describe.md) | state |
| [render.environment.set](changes/registry-render.environment.set.md) | state |
| [render.export](changes/registry-render.export.md) | state |
| [render.hdr.inspect](changes/registry-render.hdr.inspect.md) | state |
| [render.library.appearance.apply](changes/registry-render.library.appearance.apply.md) | state |
| [render.library.describe](changes/registry-render.library.describe.md) | state |
| [render.library.environment.apply](changes/registry-render.library.environment.apply.md) | state |
| [render.library.list](changes/registry-render.library.list.md) | state |
| [render.library.physical.prepare](changes/registry-render.library.physical.prepare.md) | state |
| [render.library.preview](changes/registry-render.library.preview.md) | state |
| [render.library.studio.apply](changes/registry-render.library.studio.apply.md) | state |
| [render.library.studio.prepare](changes/registry-render.library.studio.prepare.md) | state |
| [render.library.surface.bind](changes/registry-render.library.surface.bind.md) | state |
| [render.library.surface.prepare](changes/registry-render.library.surface.prepare.md) | state |
| [render.library.surface.unbind](changes/registry-render.library.surface.unbind.md) | state |
| [render.library.targets](changes/registry-render.library.targets.md) | state |
| [render.lights.add](changes/registry-render.lights.add.md) | state |
| [render.lights.duplicate](changes/registry-render.lights.duplicate.md) | state |
| [render.lights.list](changes/registry-render.lights.list.md) | state |
| [render.lights.mute](changes/registry-render.lights.mute.md) | state |
| [render.lights.remove](changes/registry-render.lights.remove.md) | state |
| [render.lights.set](changes/registry-render.lights.set.md) | state |
| [render.lights.solo](changes/registry-render.lights.solo.md) | state |
| [render.optics.bind](changes/registry-render.optics.bind.md) | state |
| [render.optics.unbind](changes/registry-render.optics.unbind.md) | state |
| [render.output.size](changes/registry-render.output.size.md) | state |
| [render.preflight](changes/registry-render.preflight.md) | state |
| [render.preflight.copy](changes/registry-render.preflight.copy.md) | state |
| [render.preset.apply](changes/registry-render.preset.apply.md) | state |
| [render.preset.resolve](changes/registry-render.preset.resolve.md) | state |
| [render.quality.prepare](changes/registry-render.quality.prepare.md) | state |
| [render.result.close](changes/registry-render.result.close.md) | state |
| [render.result.copy](changes/registry-render.result.copy.md) | state |
| [render.result.discard](changes/registry-render.result.discard.md) | state |
| [render.result.pin](changes/registry-render.result.pin.md) | state |
| [render.result.regrade](changes/registry-render.result.regrade.md) | state |
| [render.result.select](changes/registry-render.result.select.md) | state |
| [render.result.view](changes/registry-render.result.view.md) | state |
| [render.scene](changes/registry-render.scene.md) | state |
| [render.settings.apply](changes/registry-render.settings.apply.md) | state |
| [render.settings.capture\_hdr](changes/registry-render.settings.capture_hdr.md) | state |
| [render.settings.get](changes/registry-render.settings.get.md) | state |
| [render.settings.set](changes/registry-render.settings.set.md) | state |
| [render.shot.duplicate](changes/registry-render.shot.duplicate.md) | state |
| [render.shot.remove](changes/registry-render.shot.remove.md) | state |
| [render.shot.rename](changes/registry-render.shot.rename.md) | state |
| [render.stage.backdrop](changes/registry-render.stage.backdrop.md) | state |
| [render.stage.clear](changes/registry-render.stage.clear.md) | state |
| [render.stage.ground](changes/registry-render.stage.ground.md) | state |
| [render.start](changes/registry-render.start.md) | state |
| [render.status](changes/registry-render.status.md) | state |
| [render.surface.import](changes/registry-render.surface.import.md) | state |
| [render.texture.list](changes/registry-render.texture.list.md) | state |
| [render.texture.remove](changes/registry-render.texture.remove.md) | state |
| [route.check](changes/registry-route.check.md) | params, state |
| [scan.align](changes/registry-scan.align.md) | state |
| [select.all](changes/registry-select.all.md) | state |
| [select.boundary](changes/registry-select.boundary.md) | state |
| [select.clear](changes/registry-select.clear.md) | state |
| [select.edge\_loop](changes/registry-select.edge_loop.md) | state |
| [select.filter](changes/registry-select.filter.md) | state |
| [select.invert](changes/registry-select.invert.md) | state |
| [select.mode](changes/registry-select.mode.md) | state |
| [select.parallel\_edges](changes/registry-select.parallel_edges.md) | state |
| [select.same\_look](changes/registry-select.same_look.md) | state |
| [select.set](changes/registry-select.set.md) | state |
| [select.sharp\_edges](changes/registry-select.sharp_edges.md) | state |
| [selection.delete](changes/registry-selection.delete.md) | state |
| [selection.get](changes/registry-selection.get.md) | state |
| [settings.profile.apply](changes/registry-settings.profile.apply.md) | state |
| [settings.profile.delete](changes/registry-settings.profile.delete.md) | state |
| [settings.profile.export](changes/registry-settings.profile.export.md) | state |
| [settings.profile.import](changes/registry-settings.profile.import.md) | state |
| [settings.profile.list](changes/registry-settings.profile.list.md) | state |
| [settings.profile.rename](changes/registry-settings.profile.rename.md) | state |
| [settings.profile.save](changes/registry-settings.profile.save.md) | state |
| [shaft\_spline.insert](changes/registry-shaft_spline.insert.md) | state |
| [sheet.bead](changes/registry-sheet.bead.md) | state |
| [sheet.convert](changes/registry-sheet.convert.md) | state |
| [sheet.corner\_join](changes/registry-sheet.corner_join.md) | state |
| [sheet.export\_bend\_table](changes/registry-sheet.export_bend_table.md) | state |
| [sheet.export\_dxf](changes/registry-sheet.export_dxf.md) | state |
| [sheet.flange](changes/registry-sheet.flange.md) | state |
| [sheet.flat\_pattern](changes/registry-sheet.flat_pattern.md) | state |
| [sheet.fold](changes/registry-sheet.fold.md) | state |
| [sheet.hardware](changes/registry-sheet.hardware.md) | state |
| [sheet.hem](changes/registry-sheet.hem.md) | state |
| [sheet.jog](changes/registry-sheet.jog.md) | state |
| [sheet.manage\_rules](changes/registry-sheet.manage_rules.md) | state |
| [sheet.measure\_body](changes/registry-sheet.measure_body.md) | state |
| [sheet.path\_flange](changes/registry-sheet.path_flange.md) | state |
| [sheet.perforate](changes/registry-sheet.perforate.md) | state |
| [sheet.recognize](changes/registry-sheet.recognize.md) | state |
| [sheet.refold](changes/registry-sheet.refold.md) | state |
| [sheet.rule\_library](changes/registry-sheet.rule_library.md) | state |
| [sheet.rules](changes/registry-sheet.rules.md) | state |
| [sheet.tab](changes/registry-sheet.tab.md) | state |
| [sheet.unfold](changes/registry-sheet.unfold.md) | state |
| [sketch.arc.center\_point](changes/registry-sketch.arc.center_point.md) | state |
| [sketch.arc.tangent](changes/registry-sketch.arc.tangent.md) | state |
| [sketch.arc.three\_point](changes/registry-sketch.arc.three_point.md) | state |
| [sketch.arc3d](changes/registry-sketch.arc3d.md) | state |
| [sketch.auto\_constrain](changes/registry-sketch.auto_constrain.md) | state |
| [sketch.auto\_constrain\_from\_datum](changes/registry-sketch.auto_constrain_from_datum.md) | state |
| [sketch.auto\_project](changes/registry-sketch.auto_project.md) | state |
| [sketch.blend\_curve](changes/registry-sketch.blend_curve.md) | state |
| [sketch.blend\_curve3d](changes/registry-sketch.blend_curve3d.md) | state |
| [sketch.break](changes/registry-sketch.break.md) | state |
| [sketch.break\_link](changes/registry-sketch.break_link.md) | state |
| [sketch.brush\_3d](changes/registry-sketch.brush_3d.md) | state |
| [sketch.cancel](changes/registry-sketch.cancel.md) | state |
| [sketch.centerline](changes/registry-sketch.centerline.md) | state |
| [sketch.chain](changes/registry-sketch.chain.md) | state |
| [sketch.chamfer.distance\_angle](changes/registry-sketch.chamfer.distance_angle.md) | state |
| [sketch.chamfer.equal\_distance](changes/registry-sketch.chamfer.equal_distance.md) | state |
| [sketch.chamfer.two\_distance](changes/registry-sketch.chamfer.two_distance.md) | state |
| [sketch.circle.center](changes/registry-sketch.circle.center.md) | state |
| [sketch.circle.three\_point](changes/registry-sketch.circle.three_point.md) | state |
| [sketch.circle.three\_tangent](changes/registry-sketch.circle.three_tangent.md) | state |
| [sketch.circle.two\_point](changes/registry-sketch.circle.two_point.md) | state |
| [sketch.circle.two\_tangent](changes/registry-sketch.circle.two_tangent.md) | state |
| [sketch.conic](changes/registry-sketch.conic.md) | state |
| [sketch.constrainer](changes/registry-sketch.constrainer.md) | state |
| [sketch.constraint.along\_axis](changes/registry-sketch.constraint.along_axis.md) | state |
| [sketch.constraint.coincident](changes/registry-sketch.constraint.coincident.md) | state |
| [sketch.constraint.collinear](changes/registry-sketch.constraint.collinear.md) | state |
| [sketch.constraint.concentric](changes/registry-sketch.constraint.concentric.md) | state |
| [sketch.constraint.curvature](changes/registry-sketch.constraint.curvature.md) | state |
| [sketch.constraint.equal](changes/registry-sketch.constraint.equal.md) | state |
| [sketch.constraint.fix](changes/registry-sketch.constraint.fix.md) | state |
| [sketch.constraint.horizontal](changes/registry-sketch.constraint.horizontal.md) | state |
| [sketch.constraint.horizontal\_vertical](changes/registry-sketch.constraint.horizontal_vertical.md) | state |
| [sketch.constraint.midpoint](changes/registry-sketch.constraint.midpoint.md) | state |
| [sketch.constraint.on\_plane](changes/registry-sketch.constraint.on_plane.md) | state |
| [sketch.constraint.parallel](changes/registry-sketch.constraint.parallel.md) | state |
| [sketch.constraint.perpendicular](changes/registry-sketch.constraint.perpendicular.md) | state |
| [sketch.constraint.pierce](changes/registry-sketch.constraint.pierce.md) | state |
| [sketch.constraint.polygon](changes/registry-sketch.constraint.polygon.md) | state |
| [sketch.constraint.symmetry](changes/registry-sketch.constraint.symmetry.md) | state |
| [sketch.constraint.tangent](changes/registry-sketch.constraint.tangent.md) | state |
| [sketch.constraint.vertical](changes/registry-sketch.constraint.vertical.md) | state |
| [sketch.construction](changes/registry-sketch.construction.md) | state |
| [sketch.construction\_line](changes/registry-sketch.construction_line.md) | state |
| [sketch.construction\_line.angle](changes/registry-sketch.construction_line.angle.md) | state |
| [sketch.construction\_line.bisector](changes/registry-sketch.construction_line.bisector.md) | state |
| [sketch.construction\_line.horizontal](changes/registry-sketch.construction_line.horizontal.md) | state |
| [sketch.construction\_line.parallel](changes/registry-sketch.construction_line.parallel.md) | state |
| [sketch.construction\_line.perpendicular](changes/registry-sketch.construction_line.perpendicular.md) | state |
| [sketch.construction\_line.tangent\_at](changes/registry-sketch.construction_line.tangent_at.md) | state |
| [sketch.construction\_line.tangent\_external](changes/registry-sketch.construction_line.tangent_external.md) | state |
| [sketch.construction\_line.tangent\_two](changes/registry-sketch.construction_line.tangent_two.md) | state |
| [sketch.construction\_line.vertical](changes/registry-sketch.construction_line.vertical.md) | state |
| [sketch.copy](changes/registry-sketch.copy.md) | state |
| [sketch.create](changes/registry-sketch.create.md) | state |
| [sketch.create3d](changes/registry-sketch.create3d.md) | state |
| [sketch.crosshairs](changes/registry-sketch.crosshairs.md) | state |
| [sketch.cut](changes/registry-sketch.cut.md) | state |
| [sketch.delete](changes/registry-sketch.delete.md) | state |
| [sketch.detach\_point](changes/registry-sketch.detach_point.md) | state |
| [sketch.dimension](changes/registry-sketch.dimension.md) | state |
| [sketch.dimension\_text](changes/registry-sketch.dimension_text.md) | state |
| [sketch.drag](changes/registry-sketch.drag.md) | state |
| [sketch.drag\_end](changes/registry-sketch.drag_end.md) | state |
| [sketch.draw.dimensioned](changes/registry-sketch.draw.dimensioned.md) | state |
| [sketch.drawing\_bounds](changes/registry-sketch.drawing_bounds.md) | state |
| [sketch.edit](changes/registry-sketch.edit.md) | state |
| [sketch.edit\_ink](changes/registry-sketch.edit_ink.md) | state |
| [sketch.edit\_text](changes/registry-sketch.edit_text.md) | state |
| [sketch.ellipse](changes/registry-sketch.ellipse.md) | state |
| [sketch.equation\_curve](changes/registry-sketch.equation_curve.md) | state |
| [sketch.equation\_curve.edit](changes/registry-sketch.equation_curve.edit.md) | state |
| [sketch.erase\_ink](changes/registry-sketch.erase_ink.md) | state |
| [sketch.export\_dxf](changes/registry-sketch.export_dxf.md) | state |
| [sketch.export\_svg](changes/registry-sketch.export_svg.md) | state |
| [sketch.extend](changes/registry-sketch.extend.md) | state |
| [sketch.fillet](changes/registry-sketch.fillet.md) | state |
| [sketch.finish](changes/registry-sketch.finish.md) | state |
| [sketch.finish\_auto\_constrain](changes/registry-sketch.finish_auto_constrain.md) | state |
| [sketch.fit\_curves\_to\_section](changes/registry-sketch.fit_curves_to_section.md) | state |
| [sketch.freeze\_link](changes/registry-sketch.freeze_link.md) | state |
| [sketch.glyphs](changes/registry-sketch.glyphs.md) | state |
| [sketch.group.close](changes/registry-sketch.group.close.md) | state |
| [sketch.group.make](changes/registry-sketch.group.make.md) | state |
| [sketch.group.open](changes/registry-sketch.group.open.md) | state |
| [sketch.group.properties](changes/registry-sketch.group.properties.md) | state |
| [sketch.group.ungroup](changes/registry-sketch.group.ungroup.md) | state |
| [sketch.include\_3d](changes/registry-sketch.include_3d.md) | state |
| [sketch.infinite](changes/registry-sketch.infinite.md) | state |
| [sketch.insert\_airfoil](changes/registry-sketch.insert_airfoil.md) | state |
| [sketch.insert\_dxf](changes/registry-sketch.insert_dxf.md) | state |
| [sketch.insert\_svg](changes/registry-sketch.insert_svg.md) | state |
| [sketch.inspect](changes/registry-sketch.inspect.md) | state |
| [sketch.intersect](changes/registry-sketch.intersect.md) | state |
| [sketch.intersection\_curve](changes/registry-sketch.intersection_curve.md) | state |
| [sketch.isoparametric\_curve](changes/registry-sketch.isoparametric_curve.md) | state |
| [sketch.line](changes/registry-sketch.line.md) | state |
| [sketch.line.midpoint](changes/registry-sketch.line.midpoint.md) | state |
| [sketch.line3d](changes/registry-sketch.line3d.md) | state |
| [sketch.link\_visibility](changes/registry-sketch.link_visibility.md) | state |
| [sketch.loose\_ends](changes/registry-sketch.loose_ends.md) | state |
| [sketch.loose\_ends.tie](changes/registry-sketch.loose_ends.tie.md) | state |
| [sketch.merge\_lines](changes/registry-sketch.merge_lines.md) | state |
| [sketch.mirror](changes/registry-sketch.mirror.md) | state |
| [sketch.move](changes/registry-sketch.move.md) | params, state |
| [sketch.move3d](changes/registry-sketch.move3d.md) | params, state |
| [sketch.move\_ink](changes/registry-sketch.move_ink.md) | state |
| [sketch.move\_point](changes/registry-sketch.move_point.md) | state |
| [sketch.move\_points](changes/registry-sketch.move_points.md) | state |
| [sketch.offset](changes/registry-sketch.offset.md) | state |
| [sketch.offset.break](changes/registry-sketch.offset.break.md) | state |
| [sketch.options](changes/registry-sketch.options.md) | state |
| [sketch.paste](changes/registry-sketch.paste.md) | state |
| [sketch.paste\_ink](changes/registry-sketch.paste_ink.md) | state |
| [sketch.pattern.circular](changes/registry-sketch.pattern.circular.md) | state |
| [sketch.pattern.rectangular](changes/registry-sketch.pattern.rectangular.md) | state |
| [sketch.point](changes/registry-sketch.point.md) | state |
| [sketch.point.divide](changes/registry-sketch.point.divide.md) | state |
| [sketch.point3d](changes/registry-sketch.point3d.md) | state |
| [sketch.polygon.circumscribed](changes/registry-sketch.polygon.circumscribed.md) | state |
| [sketch.polygon.edge](changes/registry-sketch.polygon.edge.md) | state |
| [sketch.polygon.inscribed](changes/registry-sketch.polygon.inscribed.md) | state |
| [sketch.project](changes/registry-sketch.project.md) | state |
| [sketch.project\_to\_surface](changes/registry-sketch.project_to_surface.md) | state |
| [sketch.rectangle.center](changes/registry-sketch.rectangle.center.md) | state |
| [sketch.rectangle.edge\_center](changes/registry-sketch.rectangle.edge_center.md) | state |
| [sketch.rectangle.rounded](changes/registry-sketch.rectangle.rounded.md) | state |
| [sketch.rectangle.three\_point](changes/registry-sketch.rectangle.three_point.md) | state |
| [sketch.rectangle.two\_point](changes/registry-sketch.rectangle.two_point.md) | state |
| [sketch.redefine](changes/registry-sketch.redefine.md) | state |
| [sketch.references](changes/registry-sketch.references.md) | state |
| [sketch.remove\_link](changes/registry-sketch.remove_link.md) | state |
| [sketch.repair\_link](changes/registry-sketch.repair_link.md) | state |
| [sketch.replace](changes/registry-sketch.replace.md) | state |
| [sketch.resume\_link](changes/registry-sketch.resume_link.md) | state |
| [sketch.scale](changes/registry-sketch.scale.md) | state |
| [sketch.scale\_ink](changes/registry-sketch.scale_ink.md) | state |
| [sketch.slot.arc\_center](changes/registry-sketch.slot.arc_center.md) | state |
| [sketch.slot.arc\_three\_point](changes/registry-sketch.slot.arc_three_point.md) | state |
| [sketch.slot.center\_point](changes/registry-sketch.slot.center_point.md) | state |
| [sketch.slot.center\_to\_center](changes/registry-sketch.slot.center_to_center.md) | state |
| [sketch.slot.overall](changes/registry-sketch.slot.overall.md) | state |
| [sketch.snap](changes/registry-sketch.snap.md) | state |
| [sketch.solve](changes/registry-sketch.solve.md) | state |
| [sketch.spline.control\_knots](changes/registry-sketch.spline.control_knots.md) | state |
| [sketch.spline.control\_point](changes/registry-sketch.spline.control_point.md) | state |
| [sketch.spline.control\_point\_5](changes/registry-sketch.spline.control_point_5.md) | state |
| [sketch.spline.control\_polygon](changes/registry-sketch.spline.control_polygon.md) | state |
| [sketch.spline.fit\_point](changes/registry-sketch.spline.fit_point.md) | state |
| [sketch.spline.fit\_tolerance](changes/registry-sketch.spline.fit_tolerance.md) | state |
| [sketch.spline.handles](changes/registry-sketch.spline.handles.md) | state |
| [sketch.spline.insert\_point](changes/registry-sketch.spline.insert_point.md) | state |
| [sketch.spline.remove\_point](changes/registry-sketch.spline.remove_point.md) | state |
| [sketch.spline.reset\_handles](changes/registry-sketch.spline.reset_handles.md) | state |
| [sketch.spline.reverse](changes/registry-sketch.spline.reverse.md) | state |
| [sketch.spline3d](changes/registry-sketch.spline3d.md) | state |
| [sketch.spline3d.control\_point](changes/registry-sketch.spline3d.control_point.md) | state |
| [sketch.spun\_profile](changes/registry-sketch.spun_profile.md) | state |
| [sketch.text](changes/registry-sketch.text.md) | state |
| [sketch.toggle\_diameter](changes/registry-sketch.toggle_diameter.md) | state |
| [sketch.toggle\_driven](changes/registry-sketch.toggle_driven.md) | state |
| [sketch.transform](changes/registry-sketch.transform.md) | state |
| [sketch.trim](changes/registry-sketch.trim.md) | state |
| [sketch.trim.path](changes/registry-sketch.trim.path.md) | state |
| [sketch.unlink\_curve\_group](changes/registry-sketch.unlink_curve_group.md) | state |
| [sketch.update\_references](changes/registry-sketch.update_references.md) | state |
| [solid.align](changes/registry-solid.align.md) | state |
| [solid.boundary\_fill](changes/registry-solid.boundary_fill.md) | state |
| [solid.bounding\_solid](changes/registry-solid.bounding_solid.md) | state |
| [solid.box](changes/registry-solid.box.md) | state |
| [solid.cam](changes/registry-solid.cam.md) | state |
| [solid.cell\_grid](changes/registry-solid.cell_grid.md) | state |
| [solid.chamfer](changes/registry-solid.chamfer.md) | state |
| [solid.coil](changes/registry-solid.coil.md) | state |
| [solid.combine](changes/registry-solid.combine.md) | state |
| [solid.cone](changes/registry-solid.cone.md) | state |
| [solid.cylinder](changes/registry-solid.cylinder.md) | state |
| [solid.dogbone](changes/registry-solid.dogbone.md) | state |
| [solid.dome](changes/registry-solid.dome.md) | state |
| [solid.draft](changes/registry-solid.draft.md) | state |
| [solid.emboss](changes/registry-solid.emboss.md) | state |
| [solid.extrude](changes/registry-solid.extrude.md) | params, state |
| [solid.fillet](changes/registry-solid.fillet.md) | state |
| [solid.finger\_joint](changes/registry-solid.finger_joint.md) | state |
| [solid.hole](changes/registry-solid.hole.md) | state |
| [solid.loft](changes/registry-solid.loft.md) | state |
| [solid.loft.handles](changes/registry-solid.loft.handles.md) | state |
| [solid.mirror](changes/registry-solid.mirror.md) | state |
| [solid.move](changes/registry-solid.move.md) | state |
| [solid.offset\_face](changes/registry-solid.offset_face.md) | state |
| [solid.pattern.circular](changes/registry-solid.pattern.circular.md) | state |
| [solid.pattern.path](changes/registry-solid.pattern.path.md) | state |
| [solid.pattern.rectangular](changes/registry-solid.pattern.rectangular.md) | state |
| [solid.pipe](changes/registry-solid.pipe.md) | state |
| [solid.press\_pull](changes/registry-solid.press_pull.md) | state |
| [solid.remove](changes/registry-solid.remove.md) | state |
| [solid.replace\_face](changes/registry-solid.replace_face.md) | state |
| [solid.revolve](changes/registry-solid.revolve.md) | state |
| [solid.rib](changes/registry-solid.rib.md) | state |
| [solid.scale](changes/registry-solid.scale.md) | state |
| [solid.shell](changes/registry-solid.shell.md) | state |
| [solid.sphere](changes/registry-solid.sphere.md) | state |
| [solid.split\_body](changes/registry-solid.split_body.md) | state |
| [solid.split\_face](changes/registry-solid.split_face.md) | state |
| [solid.sweep](changes/registry-solid.sweep.md) | state |
| [solid.tab\_slot](changes/registry-solid.tab_slot.md) | state |
| [solid.thread](changes/registry-solid.thread.md) | state |
| [solid.torus](changes/registry-solid.torus.md) | state |
| [solid.transform\_face](changes/registry-solid.transform_face.md) | state |
| [solid.vertex\_chamfer](changes/registry-solid.vertex_chamfer.md) | state |
| [solid.web](changes/registry-solid.web.md) | state |
| [storage.delete\_blob](changes/registry-storage.delete_blob.md) | state |
| [storage.get](changes/registry-storage.get.md) | state |
| [storage.list](changes/registry-storage.list.md) | state |
| [storage.patch](changes/registry-storage.patch.md) | state |
| [storage.set](changes/registry-storage.set.md) | state |
| [surface.blend](changes/registry-surface.blend.md) | state |
| [surface.boundary](changes/registry-surface.boundary.md) | state |
| [surface.chamfer](changes/registry-surface.chamfer.md) | state |
| [surface.extend](changes/registry-surface.extend.md) | state |
| [surface.extrude](changes/registry-surface.extrude.md) | state |
| [surface.fair](changes/registry-surface.fair.md) | state |
| [surface.fillet](changes/registry-surface.fillet.md) | state |
| [surface.loft](changes/registry-surface.loft.md) | state |
| [surface.loft.handles](changes/registry-surface.loft.handles.md) | state |
| [surface.match](changes/registry-surface.match.md) | state |
| [surface.midsurface](changes/registry-surface.midsurface.md) | state |
| [surface.midsurface\_analyze](changes/registry-surface.midsurface_analyze.md) | state |
| [surface.morph](changes/registry-surface.morph.md) | state |
| [surface.offset](changes/registry-surface.offset.md) | state |
| [surface.offset\_curve](changes/registry-surface.offset_curve.md) | state |
| [surface.patch](changes/registry-surface.patch.md) | state |
| [surface.reverse\_normal](changes/registry-surface.reverse_normal.md) | state |
| [surface.revolve](changes/registry-surface.revolve.md) | state |
| [surface.ruled](changes/registry-surface.ruled.md) | state |
| [surface.stitch](changes/registry-surface.stitch.md) | state |
| [surface.sweep](changes/registry-surface.sweep.md) | state |
| [surface.thicken](changes/registry-surface.thicken.md) | state |
| [surface.trim](changes/registry-surface.trim.md) | state |
| [surface.unstitch](changes/registry-surface.unstitch.md) | state |
| [surface.untrim](changes/registry-surface.untrim.md) | state |
| [tab.layout.apply](changes/registry-tab.layout.apply.md) | state |
| [tab.layout.list](changes/registry-tab.layout.list.md) | state |
| [tab.layout.remove](changes/registry-tab.layout.remove.md) | state |
| [tab.layout.rename](changes/registry-tab.layout.rename.md) | state |
| [tab.layout.save](changes/registry-tab.layout.save.md) | state |
| [tab.view.activate](changes/registry-tab.view.activate.md) | state |
| [tab.view.beside](changes/registry-tab.view.beside.md) | state |
| [tab.view.close](changes/registry-tab.view.close.md) | state |
| [tab.view.close\_others](changes/registry-tab.view.close_others.md) | state |
| [tab.view.close\_right](changes/registry-tab.view.close_right.md) | state |
| [tab.view.collapse](changes/registry-tab.view.collapse.md) | state |
| [tab.view.duplicate](changes/registry-tab.view.duplicate.md) | state |
| [tab.view.equal\_sizes](changes/registry-tab.view.equal_sizes.md) | state |
| [tab.view.layout](changes/registry-tab.view.layout.md) | state |
| [tab.view.link](changes/registry-tab.view.link.md) | state |
| [tab.view.list](changes/registry-tab.view.list.md) | state |
| [tab.view.move](changes/registry-tab.view.move.md) | state |
| [tab.view.move\_to\_window](changes/registry-tab.view.move_to_window.md) | state |
| [tab.view.open](changes/registry-tab.view.open.md) | state |
| [tab.view.pop\_out](changes/registry-tab.view.pop_out.md) | state |
| [tab.view.rename](changes/registry-tab.view.rename.md) | state |
| [tab.view.reopen](changes/registry-tab.view.reopen.md) | state |
| [tab.view.reset\_cameras](changes/registry-tab.view.reset_cameras.md) | state |
| [tab.window.clean](changes/registry-tab.window.clean.md) | state |
| [tab.window.close](changes/registry-tab.window.close.md) | state |
| [tab.window.focus](changes/registry-tab.window.focus.md) | state |
| [tab.window.list](changes/registry-tab.window.list.md) | state |
| [tab.window.move\_to\_display](changes/registry-tab.window.move_to_display.md) | state |
| [tab.window.options](changes/registry-tab.window.options.md) | state |
| [tab.window.rename](changes/registry-tab.window.rename.md) | state |
| [tab.window.set\_options](changes/registry-tab.window.set_options.md) | state |
| [timeline.add](changes/registry-timeline.add.md) | state |
| [timeline.compute\_all](changes/registry-timeline.compute_all.md) | state |
| [timeline.copy](changes/registry-timeline.copy.md) | state |
| [timeline.delete](changes/registry-timeline.delete.md) | state |
| [timeline.dependents](changes/registry-timeline.dependents.md) | state |
| [timeline.edit](changes/registry-timeline.edit.md) | state |
| [timeline.export\_script](changes/registry-timeline.export_script.md) | state |
| [timeline.group](changes/registry-timeline.group.md) | state |
| [timeline.inspect](changes/registry-timeline.inspect.md) | state |
| [timeline.move\_many](changes/registry-timeline.move_many.md) | state |
| [timeline.move\_to\_group](changes/registry-timeline.move_to_group.md) | state |
| [timeline.paste](changes/registry-timeline.paste.md) | state |
| [timeline.play](changes/registry-timeline.play.md) | state |
| [timeline.redefine](changes/registry-timeline.redefine.md) | state |
| [timeline.rename](changes/registry-timeline.rename.md) | state |
| [timeline.rename\_group](changes/registry-timeline.rename_group.md) | state |
| [timeline.reorder](changes/registry-timeline.reorder.md) | state |
| [timeline.reorder\_many](changes/registry-timeline.reorder_many.md) | state |
| [timeline.roll\_to](changes/registry-timeline.roll_to.md) | state |
| [timeline.roll\_to\_end](changes/registry-timeline.roll_to_end.md) | state |
| [timeline.roll\_to\_start](changes/registry-timeline.roll_to_start.md) | state |
| [timeline.rollback](changes/registry-timeline.rollback.md) | state |
| [timeline.step\_back](changes/registry-timeline.step_back.md) | state |
| [timeline.step\_forward](changes/registry-timeline.step_forward.md) | state |
| [timeline.suppress](changes/registry-timeline.suppress.md) | state |
| [timeline.ungroup](changes/registry-timeline.ungroup.md) | state |
| [ui.appBarCustomize](changes/registry-ui.appBarCustomize.md) | state |
| [ui.appBarReset](changes/registry-ui.appBarReset.md) | state |
| [ui.assistant](changes/registry-ui.assistant.md) | state |
| [ui.dialog\_ok](changes/registry-ui.dialog_ok.md) | state |
| [ui.palette](changes/registry-ui.palette.md) | state |
| [ui.toggle\_visibility](changes/registry-ui.toggle_visibility.md) | state |
| [view.ambient\_occlusion](changes/registry-view.ambient_occlusion.md) | state |
| [view.angle\_readout](changes/registry-view.angle_readout.md) | state |
| [view.apply](changes/registry-view.apply.md) | state |
| [view.back](changes/registry-view.back.md) | state |
| [view.bottom](changes/registry-view.bottom.md) | state |
| [view.browser](changes/registry-view.browser.md) | state |
| [view.delete](changes/registry-view.delete.md) | state |
| [view.fit](changes/registry-view.fit.md) | state |
| [view.frame](changes/registry-view.frame.md) | state |
| [view.front](changes/registry-view.front.md) | state |
| [view.graphics\_preset](changes/registry-view.graphics_preset.md) | state |
| [view.grid](changes/registry-view.grid.md) | state |
| [view.ground\_shadow](changes/registry-view.ground_shadow.md) | state |
| [view.history\_layout](changes/registry-view.history_layout.md) | state |
| [view.home](changes/registry-view.home.md) | state |
| [view.isolate\_others](changes/registry-view.isolate_others.md) | state |
| [view.isometric](changes/registry-view.isometric.md) | state |
| [view.layout](changes/registry-view.layout.md) | state |
| [view.left](changes/registry-view.left.md) | state |
| [view.list](changes/registry-view.list.md) | state |
| [view.navigate](changes/registry-view.navigate.md) | state |
| [view.navigation\_bar](changes/registry-view.navigation_bar.md) | state |
| [view.navigator](changes/registry-view.navigator.md) | state |
| [view.next\_tab](changes/registry-view.next_tab.md) | state |
| [view.normal\_to](changes/registry-view.normal_to.md) | state |
| [view.orbit\_mode](changes/registry-view.orbit_mode.md) | state |
| [view.origin\_axes\_across\_view](changes/registry-view.origin_axes_across_view.md) | state |
| [view.pan\_mode](changes/registry-view.pan_mode.md) | state |
| [view.parts\_library](changes/registry-view.parts_library.md) | state |
| [view.perspective](changes/registry-view.perspective.md) | state |
| [view.pick](changes/registry-view.pick.md) | state |
| [view.plane\_size](changes/registry-view.plane_size.md) | state |
| [view.previous\_tab](changes/registry-view.previous_tab.md) | state |
| [view.rename](changes/registry-view.rename.md) | state |
| [view.render\_browser](changes/registry-view.render_browser.md) | state |
| [view.render\_dock](changes/registry-view.render_dock.md) | state |
| [view.render\_focus](changes/registry-view.render_focus.md) | state |
| [view.render\_frame](changes/registry-view.render_frame.md) | state |
| [view.render\_inspector](changes/registry-view.render_inspector.md) | state |
| [view.render\_live](changes/registry-view.render_live.md) | state |
| [view.render\_select](changes/registry-view.render_select.md) | state |
| [view.render\_stage](changes/registry-view.render_stage.md) | state |
| [view.reset\_home](changes/registry-view.reset_home.md) | state |
| [view.ribbon\_tabs\_only](changes/registry-view.ribbon_tabs_only.md) | state |
| [view.right](changes/registry-view.right.md) | state |
| [view.save](changes/registry-view.save.md) | state |
| [view.scale\_bar](changes/registry-view.scale_bar.md) | state |
| [view.set\_compass](changes/registry-view.set_compass.md) | state |
| [view.set\_home](changes/registry-view.set_home.md) | state |
| [view.shots\_strip](changes/registry-view.shots_strip.md) | state |
| [view.spin](changes/registry-view.spin.md) | state |
| [view.status\_details](changes/registry-view.status_details.md) | state |
| [view.status\_items](changes/registry-view.status_items.md) | state |
| [view.timeline](changes/registry-view.timeline.md) | state |
| [view.tool](changes/registry-view.tool.md) | state |
| [view.tool.zoom](changes/registry-view.tool.zoom.md) | state |
| [view.toolbar\_reset\_all](changes/registry-view.toolbar_reset_all.md) | state |
| [view.top](changes/registry-view.top.md) | state |
| [view.visual\_style](changes/registry-view.visual_style.md) | state |
| [view.zoom\_mode](changes/registry-view.zoom_mode.md) | state |
| [weld.create](changes/registry-weld.create.md) | state |
| [weld.delete](changes/registry-weld.delete.md) | state |
| [window.options.use\_as\_default](changes/registry-window.options.use_as_default.md) | state |

[Exact typed schema JSON diff](../../../solidcraft/0.57.0/schema-changes-from-0.56.0.json)

## Typed schema changes from 0.56.0

12 added · 0 removed · 151 changed · 927 unchanged.

### Typed schema: added (12)

| Command | Change summary |
| --- | --- |
| [component.save\_part](changes/schema-component.save_part.md) | New native record |
| [component.split\_all](changes/schema-component.split_all.md) | New native record |
| [drawing.open\_file](changes/schema-drawing.open_file.md) | New native record |
| [drawing.save\_file](changes/schema-drawing.save_file.md) | New native record |
| [inspect.control\_net](changes/schema-inspect.control_net.md) | New native record |
| [inspect.control\_net\_check](changes/schema-inspect.control_net_check.md) | New native record |
| [model.control\_net](changes/schema-model.control_net.md) | New native record |
| [route.create](changes/schema-route.create.md) | New native record |
| [route.delete](changes/schema-route.delete.md) | New native record |
| [route.edit](changes/schema-route.edit.md) | New native record |
| [route.list](changes/schema-route.list.md) | New native record |
| [sketch.set\_color](changes/schema-sketch.set_color.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (151)

| Command | Change summary |
| --- | --- |
| [canvas.to\_sketch](changes/schema-canvas.to_sketch.md) | input: modified (1 paths) |
| [construct.axis](changes/schema-construct.axis.md) | output: modified (1 paths) |
| [construct.axis.edge](changes/schema-construct.axis.edge.md) | output: modified (1 paths) |
| [construct.axis.normal\_to\_face](changes/schema-construct.axis.normal_to_face.md) | output: modified (1 paths) |
| [construct.axis.through\_cylinder](changes/schema-construct.axis.through_cylinder.md) | output: modified (1 paths) |
| [construct.axis.two\_planes](changes/schema-construct.axis.two_planes.md) | output: modified (1 paths) |
| [construct.axis.two\_points](changes/schema-construct.axis.two_points.md) | output: modified (1 paths) |
| [construct.plane](changes/schema-construct.plane.md) | output: modified (1 paths) |
| [construct.plane.along\_path](changes/schema-construct.plane.along_path.md) | input: modified (3 paths), output: modified (1 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | output: modified (1 paths) |
| [construct.plane.axis\_point](changes/schema-construct.plane.axis_point.md) | output: modified (1 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | output: modified (1 paths) |
| [construct.plane.offset](changes/schema-construct.plane.offset.md) | output: modified (1 paths) |
| [construct.plane.perpendicular](changes/schema-construct.plane.perpendicular.md) | output: modified (1 paths) |
| [construct.plane.square\_to\_line](changes/schema-construct.plane.square_to_line.md) | output: modified (1 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | output: modified (1 paths) |
| [construct.plane.three\_points](changes/schema-construct.plane.three_points.md) | output: modified (1 paths) |
| [construct.plane.two\_edges](changes/schema-construct.plane.two_edges.md) | output: modified (1 paths) |
| [construct.point](changes/schema-construct.point.md) | output: modified (1 paths) |
| [construct.point.along\_path](changes/schema-construct.point.along_path.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point.average](changes/schema-construct.point.average.md) | output: modified (1 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | output: modified (1 paths) |
| [construct.point.edge\_plane](changes/schema-construct.point.edge_plane.md) | output: modified (1 paths) |
| [construct.point.three\_planes](changes/schema-construct.point.three_planes.md) | output: modified (1 paths) |
| [construct.point.two\_edges](changes/schema-construct.point.two_edges.md) | output: modified (1 paths) |
| [construct.point.vertex](changes/schema-construct.point.vertex.md) | output: modified (1 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (1 paths), output: modified (4 paths) |
| [drawing.auto\_center\_mark.exclude](changes/schema-drawing.auto_center_mark.exclude.md) | output: modified (4 paths) |
| [drawing.auto\_center\_mark.include](changes/schema-drawing.auto_center_mark.include.md) | output: modified (4 paths) |
| [drawing.auto\_center\_mark.inspect](changes/schema-drawing.auto_center_mark.inspect.md) | output: modified (4 paths) |
| [drawing.auto\_center\_mark.set](changes/schema-drawing.auto_center_mark.set.md) | output: modified (4 paths) |
| [drawing.create](changes/schema-drawing.create.md) | input: modified (3 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (6 paths) |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | input: modified (5 paths) |
| [drawing.set](changes/schema-drawing.set.md) | input: modified (2 paths) |
| [drawing.template.apply](changes/schema-drawing.template.apply.md) | input: modified (1 paths) |
| [drawing.template.save](changes/schema-drawing.template.save.md) | input: modified (1 paths), output: modified (2 paths) |
| [drawing.view.base](changes/schema-drawing.view.base.md) | input: modified (1 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (1 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (4 paths) |
| [engine.commands](changes/schema-engine.commands.md) | output: modified (3 paths) |
| [engine.describe](changes/schema-engine.describe.md) | output: modified (3 paths) |
| [expr.evaluate](changes/schema-expr.evaluate.md) | output: modified (1 paths) |
| [face.delete](changes/schema-face.delete.md) | output: modified (1 paths) |
| [file.insert\_gerber](changes/schema-file.insert_gerber.md) | input: modified (9 paths), output: modified (7 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (1 paths) |
| [file.revert\_saved](changes/schema-file.revert_saved.md) | output: modified (4 paths) |
| [form.refined\_weld](changes/schema-form.refined_weld.md) | output: modified (1 paths) |
| [frame.cope](changes/schema-frame.cope.md) | output: modified (1 paths) |
| [frame.end\_cap](changes/schema-frame.end_cap.md) | output: modified (1 paths) |
| [frame.end\_plate](changes/schema-frame.end_plate.md) | output: modified (1 paths) |
| [frame.gusset](changes/schema-frame.gusset.md) | output: modified (1 paths) |
| [frame.member](changes/schema-frame.member.md) | output: modified (1 paths) |
| [frame.multi\_trim](changes/schema-frame.multi_trim.md) | output: modified (1 paths) |
| [frame.plate](changes/schema-frame.plate.md) | output: modified (1 paths) |
| [frame.remove\_member](changes/schema-frame.remove_member.md) | output: modified (1 paths) |
| [frame.rotate\_member](changes/schema-frame.rotate_member.md) | output: modified (1 paths) |
| [frame.trim](changes/schema-frame.trim.md) | output: modified (1 paths) |
| [inspect.compare](changes/schema-inspect.compare.md) | output: modified (5 paths) |
| [inspect.thickness](changes/schema-inspect.thickness.md) | output: modified (3 paths) |
| [joint.list](changes/schema-joint.list.md) | output: modified (1 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | output: modified (1 paths) |
| [mesh.reduce](changes/schema-mesh.reduce.md) | output: modified (1 paths) |
| [parameters.add](changes/schema-parameters.add.md) | input: modified (1 paths) |
| [parameters.change](changes/schema-parameters.change.md) | input: modified (1 paths) |
| [plastic.boss](changes/schema-plastic.boss.md) | output: modified (1 paths) |
| [plastic.lip](changes/schema-plastic.lip.md) | output: modified (1 paths) |
| [plastic.rest](changes/schema-plastic.rest.md) | output: modified (1 paths) |
| [plastic.snap\_fit](changes/schema-plastic.snap_fit.md) | output: modified (1 paths) |
| [render.preflight](changes/schema-render.preflight.md) | output: modified (1 paths) |
| [route.check](changes/schema-route.check.md) | input: modified (11 paths), output: modified (2 paths) |
| [shaft\_spline.insert](changes/schema-shaft_spline.insert.md) | output: modified (1 paths) |
| [sheet.bead](changes/schema-sheet.bead.md) | output: modified (1 paths) |
| [sheet.convert](changes/schema-sheet.convert.md) | output: modified (1 paths) |
| [sheet.corner\_join](changes/schema-sheet.corner_join.md) | output: modified (1 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | output: modified (1 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | output: modified (1 paths) |
| [sheet.hardware](changes/schema-sheet.hardware.md) | output: modified (1 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | output: modified (1 paths) |
| [sheet.jog](changes/schema-sheet.jog.md) | output: modified (1 paths) |
| [sheet.path\_flange](changes/schema-sheet.path_flange.md) | output: modified (1 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | output: modified (1 paths) |
| [sheet.recognize](changes/schema-sheet.recognize.md) | output: modified (1 paths) |
| [sheet.refold](changes/schema-sheet.refold.md) | output: modified (1 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | output: modified (1 paths) |
| [sheet.unfold](changes/schema-sheet.unfold.md) | output: modified (1 paths) |
| [sketch.dimension](changes/schema-sketch.dimension.md) | input: modified (2 paths) |
| [sketch.move3d](changes/schema-sketch.move3d.md) | input: modified (1 paths) |
| [solid.align](changes/schema-solid.align.md) | output: modified (1 paths) |
| [solid.boundary\_fill](changes/schema-solid.boundary_fill.md) | output: modified (1 paths) |
| [solid.bounding\_solid](changes/schema-solid.bounding_solid.md) | output: modified (1 paths) |
| [solid.box](changes/schema-solid.box.md) | output: modified (1 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | output: modified (1 paths) |
| [solid.chamfer](changes/schema-solid.chamfer.md) | output: modified (1 paths) |
| [solid.coil](changes/schema-solid.coil.md) | output: modified (1 paths) |
| [solid.cone](changes/schema-solid.cone.md) | output: modified (1 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | output: modified (1 paths) |
| [solid.dogbone](changes/schema-solid.dogbone.md) | output: modified (1 paths) |
| [solid.dome](changes/schema-solid.dome.md) | output: modified (1 paths) |
| [solid.draft](changes/schema-solid.draft.md) | output: modified (1 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | output: modified (1 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (2 paths), output: modified (1 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.finger\_joint](changes/schema-solid.finger_joint.md) | output: modified (1 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | output: modified (1 paths) |
| [solid.move](changes/schema-solid.move.md) | output: modified (2 paths) |
| [solid.offset\_face](changes/schema-solid.offset_face.md) | output: modified (1 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | output: modified (1 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | output: modified (1 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | output: modified (1 paths) |
| [solid.pipe](changes/schema-solid.pipe.md) | output: modified (1 paths) |
| [solid.press\_pull](changes/schema-solid.press_pull.md) | output: modified (1 paths) |
| [solid.remove](changes/schema-solid.remove.md) | output: modified (1 paths) |
| [solid.replace\_face](changes/schema-solid.replace_face.md) | output: modified (1 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | output: modified (1 paths) |
| [solid.rib](changes/schema-solid.rib.md) | output: modified (1 paths) |
| [solid.scale](changes/schema-solid.scale.md) | output: modified (1 paths) |
| [solid.shell](changes/schema-solid.shell.md) | output: modified (1 paths) |
| [solid.sphere](changes/schema-solid.sphere.md) | output: modified (1 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | output: modified (1 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | output: modified (1 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | output: modified (1 paths) |
| [solid.tab\_slot](changes/schema-solid.tab_slot.md) | output: modified (1 paths) |
| [solid.torus](changes/schema-solid.torus.md) | output: modified (1 paths) |
| [solid.transform\_face](changes/schema-solid.transform_face.md) | output: modified (1 paths) |
| [solid.vertex\_chamfer](changes/schema-solid.vertex_chamfer.md) | output: modified (1 paths) |
| [solid.web](changes/schema-solid.web.md) | output: modified (1 paths) |
| [surface.blend](changes/schema-surface.blend.md) | output: modified (1 paths) |
| [surface.boundary](changes/schema-surface.boundary.md) | output: modified (1 paths) |
| [surface.chamfer](changes/schema-surface.chamfer.md) | output: modified (1 paths) |
| [surface.extend](changes/schema-surface.extend.md) | output: modified (1 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | output: modified (1 paths) |
| [surface.fair](changes/schema-surface.fair.md) | output: modified (1 paths) |
| [surface.fillet](changes/schema-surface.fillet.md) | output: modified (1 paths) |
| [surface.loft](changes/schema-surface.loft.md) | output: modified (1 paths) |
| [surface.match](changes/schema-surface.match.md) | output: modified (1 paths) |
| [surface.midsurface](changes/schema-surface.midsurface.md) | output: modified (1 paths) |
| [surface.morph](changes/schema-surface.morph.md) | output: modified (1 paths) |
| [surface.offset](changes/schema-surface.offset.md) | output: modified (1 paths) |
| [surface.patch](changes/schema-surface.patch.md) | output: modified (1 paths) |
| [surface.reverse\_normal](changes/schema-surface.reverse_normal.md) | output: modified (1 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | output: modified (1 paths) |
| [surface.ruled](changes/schema-surface.ruled.md) | output: modified (1 paths) |
| [surface.stitch](changes/schema-surface.stitch.md) | output: modified (1 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | output: modified (1 paths) |
| [surface.thicken](changes/schema-surface.thicken.md) | output: modified (1 paths) |
| [surface.trim](changes/schema-surface.trim.md) | output: modified (1 paths) |
| [surface.unstitch](changes/schema-surface.unstitch.md) | output: modified (1 paths) |
| [surface.untrim](changes/schema-surface.untrim.md) | output: modified (1 paths) |
| [view.status\_details](changes/schema-view.status_details.md) | output: modified (2 paths) |
| [view.status\_items](changes/schema-view.status_items.md) | output: modified (2 paths) |
