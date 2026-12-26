{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.73.0",
  "title": "SolidCraft 0.73.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.73.0/changes-from-0.61.0.json)

## Registry changes from 0.61.0

103 added · 0 removed · 1144 changed · 0 unchanged.

### Registry: added (103)

| Command | Change summary |
| --- | --- |
| [assembly.drag\_scope](changes/registry-assembly.drag_scope.md) | New native record |
| [assembly.intended\_contact.add](changes/registry-assembly.intended_contact.add.md) | New native record |
| [assembly.intended\_contact.list](changes/registry-assembly.intended_contact.list.md) | New native record |
| [assembly.intended\_contact.remove](changes/registry-assembly.intended_contact.remove.md) | New native record |
| [body.mass](changes/registry-body.mass.md) | New native record |
| [browser.expand\_visible](changes/registry-browser.expand_visible.md) | New native record |
| [browser.show\_all](changes/registry-browser.show_all.md) | New native record |
| [browser.swap\_visibility](changes/registry-browser.swap_visibility.md) | New native record |
| [config.rebuild\_all](changes/registry-config.rebuild_all.md) | New native record |
| [design\_notes.clear](changes/registry-design_notes.clear.md) | New native record |
| [design\_notes.list](changes/registry-design_notes.list.md) | New native record |
| [design\_notes.record](changes/registry-design_notes.record.md) | New native record |
| [drawing.center\_circle.add](changes/registry-drawing.center_circle.add.md) | New native record |
| [drawing.center\_circle.edit](changes/registry-drawing.center_circle.edit.md) | New native record |
| [drawing.center\_circle.inspect](changes/registry-drawing.center_circle.inspect.md) | New native record |
| [drawing.center\_circle.remove](changes/registry-drawing.center_circle.remove.md) | New native record |
| [drawing.center\_marks.from\_holes](changes/registry-drawing.center_marks.from_holes.md) | New native record |
| [drawing.centre\_line](changes/registry-drawing.centre_line.md) | New native record |
| [drawing.dimension.attach](changes/registry-drawing.dimension.attach.md) | New native record |
| [drawing.dimension.snaps](changes/registry-drawing.dimension.snaps.md) | New native record |
| [drawing.dimension\_spacing.set](changes/registry-drawing.dimension_spacing.set.md) | New native record |
| [drawing.manual\_weld.add](changes/registry-drawing.manual_weld.add.md) | New native record |
| [drawing.manual\_weld.edit](changes/registry-drawing.manual_weld.edit.md) | New native record |
| [drawing.manual\_weld.inspect](changes/registry-drawing.manual_weld.inspect.md) | New native record |
| [drawing.manual\_weld.remove](changes/registry-drawing.manual_weld.remove.md) | New native record |
| [engine.script\_types](changes/registry-engine.script_types.md) | New native record |
| [file.export\_face\_dxf](changes/registry-file.export_face_dxf.md) | New native record |
| [form.edit\_face](changes/registry-form.edit_face.md) | New native record |
| [form.edit\_face.move](changes/registry-form.edit_face.move.md) | New native record |
| [form.extrude](changes/registry-form.extrude.md) | New native record |
| [form.prototype.detach\_surface](changes/registry-form.prototype.detach_surface.md) | New native record |
| [form.prototype.freeze](changes/registry-form.prototype.freeze.md) | New native record |
| [form.prototype.isolate](changes/registry-form.prototype.isolate.md) | New native record |
| [form.prototype.make\_circular](changes/registry-form.prototype.make_circular.md) | New native record |
| [form.prototype.pull](changes/registry-form.prototype.pull.md) | New native record |
| [form.prototype.smooth](changes/registry-form.prototype.smooth.md) | New native record |
| [frame.end\_plate.split](changes/registry-frame.end_plate.split.md) | New native record |
| [frame.joint\_plate](changes/registry-frame.joint_plate.md) | New native record |
| [frame.joint\_plate.check](changes/registry-frame.joint_plate.check.md) | New native record |
| [inspect.distance\_to\_body](changes/registry-inspect.distance_to_body.md) | New native record |
| [inspect.section.measure](changes/registry-inspect.section.measure.md) | New native record |
| [inspect.terminals](changes/registry-inspect.terminals.md) | New native record |
| [library.create](changes/registry-library.create.md) | New native record |
| [library.entry.add](changes/registry-library.entry.add.md) | New native record |
| [library.entry.copy](changes/registry-library.entry.copy.md) | New native record |
| [library.entry.edit](changes/registry-library.entry.edit.md) | New native record |
| [library.entry.favorite](changes/registry-library.entry.favorite.md) | New native record |
| [library.entry.list](changes/registry-library.entry.list.md) | New native record |
| [library.entry.picks](changes/registry-library.entry.picks.md) | New native record |
| [library.entry.remove](changes/registry-library.entry.remove.md) | New native record |
| [library.entry.status](changes/registry-library.entry.status.md) | New native record |
| [library.entry.update](changes/registry-library.entry.update.md) | New native record |
| [library.places.add](changes/registry-library.places.add.md) | New native record |
| [library.places.list](changes/registry-library.places.list.md) | New native record |
| [library.places.refresh](changes/registry-library.places.refresh.md) | New native record |
| [library.places.remove](changes/registry-library.places.remove.md) | New native record |
| [library.places.set](changes/registry-library.places.set.md) | New native record |
| [model.select](changes/registry-model.select.md) | New native record |
| [parameters.group.assign](changes/registry-parameters.group.assign.md) | New native record |
| [parameters.group.create](changes/registry-parameters.group.create.md) | New native record |
| [parameters.group.delete](changes/registry-parameters.group.delete.md) | New native record |
| [parameters.group.rename](changes/registry-parameters.group.rename.md) | New native record |
| [parts.hole\_size](changes/registry-parts.hole_size.md) | New native record |
| [plugin.last\_failure](changes/registry-plugin.last_failure.md) | New native record |
| [select.dimensions\_on\_click](changes/registry-select.dimensions_on_click.md) | New native record |
| [sketch.helix](changes/registry-sketch.helix.md) | New native record |
| [solid.convert\_blend](changes/registry-solid.convert_blend.md) | New native record |
| [solid.living\_hinge](changes/registry-solid.living_hinge.md) | New native record |
| [solid.parting\_draft](changes/registry-solid.parting_draft.md) | New native record |
| [solid.solid\_sweep](changes/registry-solid.solid_sweep.md) | New native record |
| [surface.edit\_face](changes/registry-surface.edit_face.md) | New native record |
| [surface.from\_net](changes/registry-surface.from_net.md) | New native record |
| [surface.inset](changes/registry-surface.inset.md) | New native record |
| [surface.rebuild](changes/registry-surface.rebuild.md) | New native record |
| [surface.tspline](changes/registry-surface.tspline.md) | New native record |
| [surface.tspline.attach](changes/registry-surface.tspline.attach.md) | New native record |
| [surface.tspline.band](changes/registry-surface.tspline.band.md) | New native record |
| [surface.tspline.continue](changes/registry-surface.tspline.continue.md) | New native record |
| [surface.tspline.detach](changes/registry-surface.tspline.detach.md) | New native record |
| [surface.tspline.edge\_order](changes/registry-surface.tspline.edge_order.md) | New native record |
| [surface.tspline.fill](changes/registry-surface.tspline.fill.md) | New native record |
| [surface.tspline.join](changes/registry-surface.tspline.join.md) | New native record |
| [surface.tspline.mark](changes/registry-surface.tspline.mark.md) | New native record |
| [surface.tspline.merge](changes/registry-surface.tspline.merge.md) | New native record |
| [surface.tspline.move\_points](changes/registry-surface.tspline.move_points.md) | New native record |
| [surface.tspline.net](changes/registry-surface.tspline.net.md) | New native record |
| [surface.tspline.replace](changes/registry-surface.tspline.replace.md) | New native record |
| [surface.tspline.split](changes/registry-surface.tspline.split.md) | New native record |
| [surface.tspline.weight](changes/registry-surface.tspline.weight.md) | New native record |
| [surface.tspline.weight\_range](changes/registry-surface.tspline.weight_range.md) | New native record |
| [timeline.use\_rebuilt](changes/registry-timeline.use_rebuilt.md) | New native record |
| [view.level](changes/registry-view.level.md) | New native record |
| [view.quick\_measure](changes/registry-view.quick_measure.md) | New native record |
| [view.wireframe](changes/registry-view.wireframe.md) | New native record |
| [weld.copy](changes/registry-weld.copy.md) | New native record |
| [weld.edit](changes/registry-weld.edit.md) | New native record |
| [weld.sequence](changes/registry-weld.sequence.md) | New native record |
| [weld.standard](changes/registry-weld.standard.md) | New native record |
| [weld.suppress](changes/registry-weld.suppress.md) | New native record |
| [weld.symbol.delete](changes/registry-weld.symbol.delete.md) | New native record |
| [weld.symbol.look](changes/registry-weld.symbol.look.md) | New native record |
| [weld.symbol.visibility](changes/registry-weld.symbol.visibility.md) | New native record |
| [weld.to\_bodies](changes/registry-weld.to_bodies.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (1144)

| Command | Change summary |
| --- | --- |
| [annotation.begin](changes/registry-annotation.begin.md) | ribbon |
| [annotation.cancel](changes/registry-annotation.cancel.md) | ribbon |
| [annotation.check](changes/registry-annotation.check.md) | ribbon |
| [annotation.choices](changes/registry-annotation.choices.md) | ribbon |
| [annotation.datum.add](changes/registry-annotation.datum.add.md) | ribbon |
| [annotation.datum.delete](changes/registry-annotation.datum.delete.md) | ribbon |
| [annotation.datum.edit](changes/registry-annotation.datum.edit.md) | ribbon |
| [annotation.datum.inspect](changes/registry-annotation.datum.inspect.md) | ribbon |
| [annotation.finish](changes/registry-annotation.finish.md) | ribbon |
| [annotation.frame.add](changes/registry-annotation.frame.add.md) | ribbon |
| [annotation.frame.delete](changes/registry-annotation.frame.delete.md) | ribbon |
| [annotation.frame.edit](changes/registry-annotation.frame.edit.md) | ribbon |
| [annotation.frame.inspect](changes/registry-annotation.frame.inspect.md) | ribbon |
| [annotation.list](changes/registry-annotation.list.md) | ribbon |
| [annotation.plane.add](changes/registry-annotation.plane.add.md) | ribbon |
| [annotation.plane.delete](changes/registry-annotation.plane.delete.md) | ribbon |
| [annotation.plane.edit](changes/registry-annotation.plane.edit.md) | ribbon |
| [annotation.plane.list](changes/registry-annotation.plane.list.md) | ribbon |
| [annotation.standard](changes/registry-annotation.standard.md) | ribbon |
| [appearance.assign](changes/registry-appearance.assign.md) | params, ribbon |
| [appearance.chain](changes/registry-appearance.chain.md) | ribbon |
| [appearance.copy](changes/registry-appearance.copy.md) | ribbon |
| [appearance.favorite](changes/registry-appearance.favorite.md) | icon, ribbon |
| [appearance.library](changes/registry-appearance.library.md) | ribbon |
| [appearance.list](changes/registry-appearance.list.md) | ribbon |
| [appearance.paint](changes/registry-appearance.paint.md) | ribbon |
| [appearance.paste](changes/registry-appearance.paste.md) | ribbon |
| [appearance.pick\_up](changes/registry-appearance.pick_up.md) | ribbon |
| [appearance.replace](changes/registry-appearance.replace.md) | ribbon |
| [assemble.begin](changes/registry-assemble.begin.md) | ribbon |
| [assemble.cancel](changes/registry-assemble.cancel.md) | ribbon |
| [assemble.finish](changes/registry-assemble.finish.md) | ribbon |
| [assembly.bom](changes/registry-assembly.bom.md) | params, ribbon |
| [assembly.bom.item.set](changes/registry-assembly.bom.item.set.md) | ribbon |
| [assembly.bom.renumber](changes/registry-assembly.bom.renumber.md) | ribbon |
| [assembly.constraint.create](changes/registry-assembly.constraint.create.md) | params, ribbon |
| [assembly.constraint.edit](changes/registry-assembly.constraint.edit.md) | params, ribbon |
| [assembly.mass\_properties](changes/registry-assembly.mass_properties.md) | ribbon |
| [assembly.propagate](changes/registry-assembly.propagate.md) | ribbon |
| [assembly.stability](changes/registry-assembly.stability.md) | ribbon |
| [bend\_note.delete](changes/registry-bend_note.delete.md) | ribbon |
| [bend\_note.list](changes/registry-bend_note.list.md) | params, ribbon |
| [bend\_note.place](changes/registry-bend_note.place.md) | ribbon |
| [body.collision](changes/registry-body.collision.md) | ribbon |
| [body.edge\_lines](changes/registry-body.edge_lines.md) | ribbon |
| [body.print\_face](changes/registry-body.print_face.md) | params, ribbon |
| [body.print\_faces](changes/registry-body.print_faces.md) | ribbon |
| [body.remove\_history](changes/registry-body.remove_history.md) | ribbon |
| [body.rename](changes/registry-body.rename.md) | ribbon |
| [body.repair](changes/registry-body.repair.md) | ribbon |
| [body.triangle\_edges](changes/registry-body.triangle_edges.md) | ribbon |
| [browser.collapse\_all](changes/registry-browser.collapse_all.md) | ribbon |
| [browser.expand\_all](changes/registry-browser.expand_all.md) | ribbon |
| [browser.find](changes/registry-browser.find.md) | params, ribbon |
| [browser.group](changes/registry-browser.group.md) | params, ribbon |
| [browser.isolate](changes/registry-browser.isolate.md) | ribbon |
| [browser.move](changes/registry-browser.move.md) | ribbon |
| [browser.opacity](changes/registry-browser.opacity.md) | ribbon |
| [browser.order](changes/registry-browser.order.md) | ribbon |
| [browser.rename\_group](changes/registry-browser.rename_group.md) | ribbon |
| [browser.reparent](changes/registry-browser.reparent.md) | ribbon |
| [browser.show\_hidden\_at](changes/registry-browser.show_hidden_at.md) | ribbon |
| [browser.toggle\_planes](changes/registry-browser.toggle_planes.md) | params, ribbon |
| [browser.toggle\_reference](changes/registry-browser.toggle_reference.md) | params, ribbon |
| [browser.ungroup](changes/registry-browser.ungroup.md) | ribbon |
| [browser.unisolate](changes/registry-browser.unisolate.md) | ribbon |
| [browser.visibility](changes/registry-browser.visibility.md) | params, ribbon |
| [canvas.calibrate](changes/registry-canvas.calibrate.md) | ribbon |
| [canvas.decal](changes/registry-canvas.decal.md) | ribbon |
| [canvas.delete](changes/registry-canvas.delete.md) | ribbon |
| [canvas.edit](changes/registry-canvas.edit.md) | params, ribbon |
| [canvas.frame\_sketch](changes/registry-canvas.frame_sketch.md) | ribbon |
| [canvas.insert](changes/registry-canvas.insert.md) | ribbon |
| [canvas.straighten](changes/registry-canvas.straighten.md) | ribbon |
| [canvas.to\_sketch](changes/registry-canvas.to_sketch.md) | ribbon |
| [component.activate](changes/registry-component.activate.md) | ribbon |
| [component.activate.parent](changes/registry-component.activate.parent.md) | ribbon |
| [component.break\_link](changes/registry-component.break_link.md) | params, ribbon |
| [component.capture\_position](changes/registry-component.capture_position.md) | ribbon |
| [component.copies](changes/registry-component.copies.md) | ribbon |
| [component.copy\_bodies](changes/registry-component.copy_bodies.md) | ribbon |
| [component.create](changes/registry-component.create.md) | ribbon |
| [component.cycle\_color](changes/registry-component.cycle_color.md) | ribbon |
| [component.delete](changes/registry-component.delete.md) | params, ribbon |
| [component.edit\_in\_place](changes/registry-component.edit_in_place.md) | ribbon |
| [component.extract](changes/registry-component.extract.md) | ribbon |
| [component.finish\_edit](changes/registry-component.finish_edit.md) | ribbon |
| [component.from\_bodies](changes/registry-component.from_bodies.md) | params, ribbon |
| [component.hide\_history](changes/registry-component.hide_history.md) | ribbon |
| [component.insert\_design](changes/registry-component.insert_design.md) | params, ribbon |
| [component.link\_mode](changes/registry-component.link_mode.md) | ribbon |
| [component.links](changes/registry-component.links.md) | ribbon |
| [component.list](changes/registry-component.list.md) | ribbon |
| [component.metadata](changes/registry-component.metadata.md) | ribbon |
| [component.metadata.set](changes/registry-component.metadata.set.md) | ribbon |
| [component.mirror](changes/registry-component.mirror.md) | ribbon |
| [component.move\_bodies](changes/registry-component.move_bodies.md) | ribbon |
| [component.move\_features](changes/registry-component.move_features.md) | params, ribbon |
| [component.move\_sketches](changes/registry-component.move_sketches.md) | ribbon |
| [component.move\_sketches.to\_parts](changes/registry-component.move_sketches.to_parts.md) | ribbon |
| [component.paste\_from\_design](changes/registry-component.paste_from_design.md) | params, ribbon |
| [component.paste\_new](changes/registry-component.paste_new.md) | ribbon |
| [component.physical\_override](changes/registry-component.physical_override.md) | ribbon |
| [component.properties](changes/registry-component.properties.md) | ribbon |
| [component.relink](changes/registry-component.relink.md) | params, ribbon |
| [component.rename](changes/registry-component.rename.md) | params, ribbon |
| [component.replace\_with\_link](changes/registry-component.replace_with_link.md) | ribbon |
| [component.revert\_position](changes/registry-component.revert_position.md) | ribbon |
| [component.save\_part](changes/registry-component.save_part.md) | params, ribbon |
| [component.set\_color](changes/registry-component.set_color.md) | ribbon |
| [component.set\_link\_parameters](changes/registry-component.set_link_parameters.md) | ribbon |
| [component.show\_history](changes/registry-component.show_history.md) | ribbon |
| [component.split\_all](changes/registry-component.split_all.md) | params, ribbon |
| [component.unlock](changes/registry-component.unlock.md) | ribbon |
| [component.update\_links](changes/registry-component.update_links.md) | params, ribbon |
| [config.activate](changes/registry-config.activate.md) | params, ribbon |
| [config.column](changes/registry-config.column.md) | params, ribbon |
| [config.configure](changes/registry-config.configure.md) | params, ribbon |
| [config.preview](changes/registry-config.preview.md) | ribbon |
| [config.row](changes/registry-config.row.md) | ribbon |
| [config.rule](changes/registry-config.rule.md) | ribbon |
| [config.rules](changes/registry-config.rules.md) | ribbon |
| [config.table](changes/registry-config.table.md) | params, ribbon |
| [config.update\_from\_design](changes/registry-config.update_from_design.md) | ribbon |
| [construct.axis](changes/registry-construct.axis.md) | ribbon |
| [construct.axis.edge](changes/registry-construct.axis.edge.md) | params, ribbon |
| [construct.axis.normal\_to\_face](changes/registry-construct.axis.normal_to_face.md) | params, ribbon |
| [construct.axis.through\_cylinder](changes/registry-construct.axis.through_cylinder.md) | params, ribbon |
| [construct.axis.two\_planes](changes/registry-construct.axis.two_planes.md) | params, ribbon |
| [construct.axis.two\_points](changes/registry-construct.axis.two_points.md) | params, ribbon |
| [construct.plane](changes/registry-construct.plane.md) | ribbon |
| [construct.plane.along\_path](changes/registry-construct.plane.along_path.md) | params, ribbon |
| [construct.plane.at\_angle](changes/registry-construct.plane.at_angle.md) | params, ribbon |
| [construct.plane.axis\_point](changes/registry-construct.plane.axis_point.md) | params, ribbon |
| [construct.plane.midplane](changes/registry-construct.plane.midplane.md) | params, ribbon |
| [construct.plane.offset](changes/registry-construct.plane.offset.md) | params, ribbon |
| [construct.plane.perpendicular](changes/registry-construct.plane.perpendicular.md) | params, ribbon |
| [construct.plane.square\_to\_line](changes/registry-construct.plane.square_to_line.md) | params, ribbon |
| [construct.plane.tangent](changes/registry-construct.plane.tangent.md) | params, ribbon |
| [construct.plane.three\_points](changes/registry-construct.plane.three_points.md) | params, ribbon |
| [construct.plane.two\_edges](changes/registry-construct.plane.two_edges.md) | params, ribbon |
| [construct.point](changes/registry-construct.point.md) | ribbon |
| [construct.point.along\_path](changes/registry-construct.point.along_path.md) | ribbon |
| [construct.point.average](changes/registry-construct.point.average.md) | ribbon |
| [construct.point.center](changes/registry-construct.point.center.md) | ribbon |
| [construct.point.edge\_plane](changes/registry-construct.point.edge_plane.md) | params, ribbon |
| [construct.point.three\_planes](changes/registry-construct.point.three_planes.md) | ribbon |
| [construct.point.two\_edges](changes/registry-construct.point.two_edges.md) | ribbon |
| [construct.point.vertex](changes/registry-construct.point.vertex.md) | ribbon |
| [contact.check](changes/registry-contact.check.md) | params, ribbon |
| [contact.create](changes/registry-contact.create.md) | ribbon |
| [contact.disable\_all](changes/registry-contact.disable_all.md) | ribbon |
| [contact.edit](changes/registry-contact.edit.md) | ribbon |
| [contact.enable\_all](changes/registry-contact.enable_all.md) | ribbon |
| [contact.enable\_sets](changes/registry-contact.enable_sets.md) | ribbon |
| [contact.list](changes/registry-contact.list.md) | ribbon |
| [diagnostics.crash\_report](changes/registry-diagnostics.crash_report.md) | ribbon |
| [diagnostics.crash\_reports](changes/registry-diagnostics.crash_reports.md) | ribbon |
| [diagnostics.crash\_reports.clear](changes/registry-diagnostics.crash_reports.clear.md) | ribbon |
| [diagnostics.crash\_test](changes/registry-diagnostics.crash_test.md) | ribbon |
| [diagnostics.profile](changes/registry-diagnostics.profile.md) | ribbon |
| [diagnostics.report\_issue](changes/registry-diagnostics.report_issue.md) | ribbon |
| [diagnostics.report\_issue\_status](changes/registry-diagnostics.report_issue_status.md) | ribbon |
| [diagnostics.validation](changes/registry-diagnostics.validation.md) | params, ribbon |
| [doc.info](changes/registry-doc.info.md) | params, ribbon |
| [doc.open](changes/registry-doc.open.md) | params, ribbon |
| [doc.recover](changes/registry-doc.recover.md) | ribbon |
| [doc.recovery\_discard](changes/registry-doc.recovery_discard.md) | ribbon |
| [doc.recovery\_list](changes/registry-doc.recovery_list.md) | ribbon |
| [document.activate](changes/registry-document.activate.md) | ribbon |
| [document.certify\_geometry](changes/registry-document.certify_geometry.md) | ribbon |
| [document.close](changes/registry-document.close.md) | params, ribbon |
| [document.inspect](changes/registry-document.inspect.md) | params, ribbon |
| [document.list](changes/registry-document.list.md) | params, ribbon |
| [document.metadata](changes/registry-document.metadata.md) | ribbon |
| [document.metadata.remove](changes/registry-document.metadata.remove.md) | ribbon |
| [document.metadata.set](changes/registry-document.metadata.set.md) | params, ribbon |
| [document.revision](changes/registry-document.revision.md) | ribbon |
| [document.units](changes/registry-document.units.md) | ribbon |
| [drawing.annotations.align](changes/registry-drawing.annotations.align.md) | ribbon |
| [drawing.annotations.space](changes/registry-drawing.annotations.space.md) | ribbon |
| [drawing.auto\_center\_mark.exclude](changes/registry-drawing.auto_center_mark.exclude.md) | params, ribbon |
| [drawing.auto\_center\_mark.include](changes/registry-drawing.auto_center_mark.include.md) | params, ribbon |
| [drawing.auto\_center\_mark.inspect](changes/registry-drawing.auto_center_mark.inspect.md) | params, ribbon |
| [drawing.auto\_center\_mark.set](changes/registry-drawing.auto_center_mark.set.md) | params, ribbon |
| [drawing.balloon](changes/registry-drawing.balloon.md) | ribbon |
| [drawing.balloon.add](changes/registry-drawing.balloon.add.md) | params, ribbon |
| [drawing.balloon.auto](changes/registry-drawing.balloon.auto.md) | ribbon |
| [drawing.balloon.delete](changes/registry-drawing.balloon.delete.md) | ribbon |
| [drawing.balloon.edit](changes/registry-drawing.balloon.edit.md) | params, ribbon |
| [drawing.balloon.inspect](changes/registry-drawing.balloon.inspect.md) | ribbon |
| [drawing.balloon.repair](changes/registry-drawing.balloon.repair.md) | ribbon |
| [drawing.break.preview](changes/registry-drawing.break.preview.md) | ribbon |
| [drawing.center\_line.add](changes/registry-drawing.center_line.add.md) | params, ribbon |
| [drawing.center\_line.edit](changes/registry-drawing.center_line.edit.md) | params, ribbon |
| [drawing.center\_line.inspect](changes/registry-drawing.center_line.inspect.md) | ribbon |
| [drawing.center\_line.remove](changes/registry-drawing.center_line.remove.md) | ribbon |
| [drawing.center\_mark.add](changes/registry-drawing.center_mark.add.md) | params, ribbon |
| [drawing.center\_mark.edit](changes/registry-drawing.center_mark.edit.md) | params, ribbon |
| [drawing.center\_mark.inspect](changes/registry-drawing.center_mark.inspect.md) | ribbon |
| [drawing.center\_mark.remove](changes/registry-drawing.center_mark.remove.md) | ribbon |
| [drawing.centre\_mark](changes/registry-drawing.centre_mark.md) | ribbon |
| [drawing.check](changes/registry-drawing.check.md) | params, ribbon |
| [drawing.check.planned](changes/registry-drawing.check.planned.md) | ribbon |
| [drawing.close](changes/registry-drawing.close.md) | ribbon |
| [drawing.create](changes/registry-drawing.create.md) | params, ribbon |
| [drawing.datum](changes/registry-drawing.datum.md) | ribbon |
| [drawing.delete](changes/registry-drawing.delete.md) | ribbon |
| [drawing.dimension](changes/registry-drawing.dimension.md) | ribbon |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params, ribbon |
| [drawing.dimension.chain](changes/registry-drawing.dimension.chain.md) | ribbon |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | params, ribbon |
| [drawing.dimension.from\_model](changes/registry-drawing.dimension.from_model.md) | params, ribbon |
| [drawing.dimension.from\_model.planned](changes/registry-drawing.dimension.from_model.planned.md) | ribbon |
| [drawing.dimension.inspect](changes/registry-drawing.dimension.inspect.md) | params, ribbon |
| [drawing.dimension.repair](changes/registry-drawing.dimension.repair.md) | params, ribbon |
| [drawing.dimension.suggest](changes/registry-drawing.dimension.suggest.md) | ribbon |
| [drawing.dimension.tidy](changes/registry-drawing.dimension.tidy.md) | ribbon |
| [drawing.export](changes/registry-drawing.export.md) | params, ribbon |
| [drawing.fill.delete](changes/registry-drawing.fill.delete.md) | ribbon |
| [drawing.fill.edit](changes/registry-drawing.fill.edit.md) | ribbon |
| [drawing.fill.inspect](changes/registry-drawing.fill.inspect.md) | ribbon |
| [drawing.fill.profiles](changes/registry-drawing.fill.profiles.md) | ribbon |
| [drawing.gdt](changes/registry-drawing.gdt.md) | ribbon |
| [drawing.gdt.choices](changes/registry-drawing.gdt.choices.md) | params, ribbon |
| [drawing.gdt.datum.add](changes/registry-drawing.gdt.datum.add.md) | params, ribbon |
| [drawing.gdt.datum.edit](changes/registry-drawing.gdt.datum.edit.md) | ribbon |
| [drawing.gdt.datum.inspect](changes/registry-drawing.gdt.datum.inspect.md) | ribbon |
| [drawing.gdt.datum.remove](changes/registry-drawing.gdt.datum.remove.md) | ribbon |
| [drawing.gdt.frame.add](changes/registry-drawing.gdt.frame.add.md) | params, ribbon |
| [drawing.gdt.frame.edit](changes/registry-drawing.gdt.frame.edit.md) | params, ribbon |
| [drawing.gdt.frame.inspect](changes/registry-drawing.gdt.frame.inspect.md) | ribbon |
| [drawing.gdt.frame.remove](changes/registry-drawing.gdt.frame.remove.md) | ribbon |
| [drawing.gdt.standard](changes/registry-drawing.gdt.standard.md) | params, ribbon |
| [drawing.hardware\_callout.add](changes/registry-drawing.hardware_callout.add.md) | params, ribbon |
| [drawing.hatch](changes/registry-drawing.hatch.md) | ribbon |
| [drawing.hole\_callout](changes/registry-drawing.hole_callout.md) | params, ribbon |
| [drawing.hole\_callout.planned](changes/registry-drawing.hole_callout.planned.md) | ribbon |
| [drawing.image](changes/registry-drawing.image.md) | ribbon |
| [drawing.image.add](changes/registry-drawing.image.add.md) | ribbon |
| [drawing.inspect](changes/registry-drawing.inspect.md) | params, ribbon |
| [drawing.leader](changes/registry-drawing.leader.md) | ribbon |
| [drawing.line](changes/registry-drawing.line.md) | ribbon |
| [drawing.list](changes/registry-drawing.list.md) | ribbon |
| [drawing.note](changes/registry-drawing.note.md) | ribbon |
| [drawing.note.add](changes/registry-drawing.note.add.md) | params, ribbon |
| [drawing.note.chamfer](changes/registry-drawing.note.chamfer.md) | ribbon |
| [drawing.note.delete](changes/registry-drawing.note.delete.md) | ribbon |
| [drawing.note.edit](changes/registry-drawing.note.edit.md) | params, ribbon |
| [drawing.note.inspect](changes/registry-drawing.note.inspect.md) | ribbon |
| [drawing.object.move](changes/registry-drawing.object.move.md) | params, ribbon |
| [drawing.open](changes/registry-drawing.open.md) | params, ribbon |
| [drawing.open\_file](changes/registry-drawing.open_file.md) | ribbon |
| [drawing.parts\_list](changes/registry-drawing.parts_list.md) | ribbon |
| [drawing.parts\_list.renumber](changes/registry-drawing.parts_list.renumber.md) | disabled\_reason, icon, panel, params, planned, ribbon, tab |
| [drawing.pattern.delete](changes/registry-drawing.pattern.delete.md) | ribbon |
| [drawing.pattern.import](changes/registry-drawing.pattern.import.md) | ribbon |
| [drawing.pattern.inspect](changes/registry-drawing.pattern.inspect.md) | ribbon |
| [drawing.print](changes/registry-drawing.print.md) | params, ribbon |
| [drawing.properties](changes/registry-drawing.properties.md) | ribbon |
| [drawing.properties.remove](changes/registry-drawing.properties.remove.md) | ribbon |
| [drawing.properties.set](changes/registry-drawing.properties.set.md) | ribbon |
| [drawing.replace\_model](changes/registry-drawing.replace_model.md) | ribbon |
| [drawing.resources](changes/registry-drawing.resources.md) | ribbon |
| [drawing.revise](changes/registry-drawing.revise.md) | ribbon |
| [drawing.revise.planned](changes/registry-drawing.revise.planned.md) | ribbon |
| [drawing.revision](changes/registry-drawing.revision.md) | disabled\_reason, params, planned, ribbon |
| [drawing.revision.add](changes/registry-drawing.revision.add.md) | ribbon |
| [drawing.revision.delete](changes/registry-drawing.revision.delete.md) | ribbon |
| [drawing.revision.edit](changes/registry-drawing.revision.edit.md) | ribbon |
| [drawing.revision.tag.add](changes/registry-drawing.revision.tag.add.md) | ribbon |
| [drawing.revision.tag.add.planned](changes/registry-drawing.revision.tag.add.planned.md) | ribbon |
| [drawing.revision.tag.delete](changes/registry-drawing.revision.tag.delete.md) | ribbon |
| [drawing.revision.tag.edit](changes/registry-drawing.revision.tag.edit.md) | ribbon |
| [drawing.revision\_table](changes/registry-drawing.revision_table.md) | disabled\_reason, params, planned, ribbon |
| [drawing.save\_file](changes/registry-drawing.save_file.md) | ribbon |
| [drawing.scene](changes/registry-drawing.scene.md) | params, ribbon |
| [drawing.scene.hit](changes/registry-drawing.scene.hit.md) | ribbon |
| [drawing.scene.line](changes/registry-drawing.scene.line.md) | params, ribbon |
| [drawing.set](changes/registry-drawing.set.md) | params, ribbon |
| [drawing.sheet.add](changes/registry-drawing.sheet.add.md) | params, ribbon |
| [drawing.sheet.delete](changes/registry-drawing.sheet.delete.md) | ribbon |
| [drawing.sheet.reorder](changes/registry-drawing.sheet.reorder.md) | ribbon |
| [drawing.sheet.set](changes/registry-drawing.sheet.set.md) | params, ribbon |
| [drawing.sheet\_sketch](changes/registry-drawing.sheet_sketch.md) | ribbon |
| [drawing.sketch.create](changes/registry-drawing.sketch.create.md) | ribbon |
| [drawing.sketch.edit](changes/registry-drawing.sketch.edit.md) | ribbon |
| [drawing.sketch.fill](changes/registry-drawing.sketch.fill.md) | ribbon |
| [drawing.sketch.inspect](changes/registry-drawing.sketch.inspect.md) | ribbon |
| [drawing.status](changes/registry-drawing.status.md) | ribbon |
| [drawing.surface\_texture](changes/registry-drawing.surface_texture.md) | ribbon |
| [drawing.symbol.define](changes/registry-drawing.symbol.define.md) | ribbon |
| [drawing.symbol.delete](changes/registry-drawing.symbol.delete.md) | ribbon |
| [drawing.symbol.edit](changes/registry-drawing.symbol.edit.md) | ribbon |
| [drawing.symbol.place](changes/registry-drawing.symbol.place.md) | ribbon |
| [drawing.symbol.placed.delete](changes/registry-drawing.symbol.placed.delete.md) | ribbon |
| [drawing.symbol.placed.edit](changes/registry-drawing.symbol.placed.edit.md) | ribbon |
| [drawing.symbol.placed.inspect](changes/registry-drawing.symbol.placed.inspect.md) | ribbon |
| [drawing.table.add](changes/registry-drawing.table.add.md) | ribbon |
| [drawing.table.delete](changes/registry-drawing.table.delete.md) | ribbon |
| [drawing.table.edit](changes/registry-drawing.table.edit.md) | params, ribbon |
| [drawing.table.edit.planned](changes/registry-drawing.table.edit.planned.md) | ribbon |
| [drawing.table.inspect](changes/registry-drawing.table.inspect.md) | ribbon |
| [drawing.template.apply](changes/registry-drawing.template.apply.md) | ribbon |
| [drawing.template.import](changes/registry-drawing.template.import.md) | ribbon |
| [drawing.template.list](changes/registry-drawing.template.list.md) | ribbon |
| [drawing.template.save](changes/registry-drawing.template.save.md) | ribbon |
| [drawing.title\_block.logo](changes/registry-drawing.title_block.logo.md) | ribbon |
| [drawing.update](changes/registry-drawing.update.md) | ribbon |
| [drawing.update.planned](changes/registry-drawing.update.planned.md) | ribbon |
| [drawing.view.auxiliary](changes/registry-drawing.view.auxiliary.md) | params, ribbon |
| [drawing.view.auxiliary.planned](changes/registry-drawing.view.auxiliary.planned.md) | ribbon |
| [drawing.view.base](changes/registry-drawing.view.base.md) | params, ribbon |
| [drawing.view.base.planned](changes/registry-drawing.view.base.planned.md) | ribbon |
| [drawing.view.break](changes/registry-drawing.view.break.md) | params, ribbon |
| [drawing.view.copy\_to\_sheet](changes/registry-drawing.view.copy_to_sheet.md) | params, ribbon |
| [drawing.view.copy\_to\_sheet.planned](changes/registry-drawing.view.copy_to_sheet.planned.md) | ribbon |
| [drawing.view.detail](changes/registry-drawing.view.detail.md) | params, ribbon |
| [drawing.view.detail.planned](changes/registry-drawing.view.detail.planned.md) | ribbon |
| [drawing.view.draft](changes/registry-drawing.view.draft.md) | ribbon |
| [drawing.view.edit](changes/registry-drawing.view.edit.md) | params, ribbon |
| [drawing.view.flat](changes/registry-drawing.view.flat.md) | params, ribbon |
| [drawing.view.flat\_pattern](changes/registry-drawing.view.flat_pattern.md) | ribbon |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params, ribbon |
| [drawing.view.move](changes/registry-drawing.view.move.md) | params, ribbon |
| [drawing.view.move\_to\_sheet](changes/registry-drawing.view.move_to_sheet.md) | params, ribbon |
| [drawing.view.move\_to\_sheet.planned](changes/registry-drawing.view.move_to_sheet.planned.md) | ribbon |
| [drawing.view.pictorial](changes/registry-drawing.view.pictorial.md) | ribbon |
| [drawing.view.projected](changes/registry-drawing.view.projected.md) | params, ribbon |
| [drawing.view.projected.planned](changes/registry-drawing.view.projected.planned.md) | ribbon |
| [drawing.view.projection\_for](changes/registry-drawing.view.projection_for.md) | params, ribbon |
| [drawing.view.section](changes/registry-drawing.view.section.md) | params, ribbon |
| [drawing.view.section.planned](changes/registry-drawing.view.section.planned.md) | ribbon |
| [drawing.view.snapshot](changes/registry-drawing.view.snapshot.md) | ribbon |
| [drawing.view.standard](changes/registry-drawing.view.standard.md) | ribbon |
| [drawing.views.align](changes/registry-drawing.views.align.md) | ribbon |
| [drawing.weld](changes/registry-drawing.weld.md) | ribbon |
| [edit.checkpoint](changes/registry-edit.checkpoint.md) | params, ribbon |
| [edit.redo](changes/registry-edit.redo.md) | params, ribbon |
| [edit.repeat](changes/registry-edit.repeat.md) | ribbon |
| [edit.restore\_checkpoint](changes/registry-edit.restore_checkpoint.md) | params, ribbon |
| [edit.undo](changes/registry-edit.undo.md) | params, ribbon |
| [engine.commands](changes/registry-engine.commands.md) | params, ribbon |
| [engine.describe](changes/registry-engine.describe.md) | ribbon |
| [explode.create](changes/registry-explode.create.md) | ribbon |
| [explode.delete](changes/registry-explode.delete.md) | ribbon |
| [explode.list](changes/registry-explode.list.md) | params, ribbon |
| [explode.show](changes/registry-explode.show.md) | ribbon |
| [expr.evaluate](changes/registry-expr.evaluate.md) | ribbon |
| [face.delete](changes/registry-face.delete.md) | ribbon |
| [file.apps](changes/registry-file.apps.md) | ribbon |
| [file.copy](changes/registry-file.copy.md) | ribbon |
| [file.export](changes/registry-file.export.md) | params, ribbon |
| [file.export\_3mf](changes/registry-file.export_3mf.md) | params, ribbon |
| [file.export\_mjcf](changes/registry-file.export_mjcf.md) | ribbon |
| [file.export\_obj](changes/registry-file.export_obj.md) | params, ribbon |
| [file.export\_sdf](changes/registry-file.export_sdf.md) | params, ribbon |
| [file.export\_step](changes/registry-file.export_step.md) | params, ribbon |
| [file.export\_stl](changes/registry-file.export_stl.md) | params, ribbon |
| [file.export\_urdf](changes/registry-file.export_urdf.md) | ribbon |
| [file.export\_urdf\_options](changes/registry-file.export_urdf_options.md) | ribbon |
| [file.export\_view\_dxf](changes/registry-file.export_view_dxf.md) | ribbon |
| [file.gerber\_files](changes/registry-file.gerber_files.md) | ribbon |
| [file.gpg\_keys](changes/registry-file.gpg_keys.md) | ribbon |
| [file.import](changes/registry-file.import.md) | ribbon |
| [file.import\_cache\_clear](changes/registry-file.import_cache_clear.md) | ribbon |
| [file.insert\_gerber](changes/registry-file.insert_gerber.md) | params, ribbon |
| [file.insert\_mesh](changes/registry-file.insert_mesh.md) | params, ribbon |
| [file.insert\_step](changes/registry-file.insert_step.md) | params, ribbon |
| [file.locks](changes/registry-file.locks.md) | ribbon |
| [file.move](changes/registry-file.move.md) | ribbon |
| [file.new](changes/registry-file.new.md) | ribbon |
| [file.open\_in\_easyprint](changes/registry-file.open_in_easyprint.md) | ribbon |
| [file.package](changes/registry-file.package.md) | ribbon |
| [file.revert\_saved](changes/registry-file.revert_saved.md) | ribbon |
| [file.save](changes/registry-file.save.md) | params, ribbon |
| [file.save\_all](changes/registry-file.save_all.md) | ribbon |
| [file.save\_as](changes/registry-file.save_as.md) | params, ribbon |
| [file.save\_mesh](changes/registry-file.save_mesh.md) | ribbon |
| [file.send\_to\_app](changes/registry-file.send_to_app.md) | ribbon |
| [file.send\_to\_slicer](changes/registry-file.send_to_slicer.md) | params, ribbon |
| [file.slicers](changes/registry-file.slicers.md) | ribbon |
| [file.stl\_to\_step](changes/registry-file.stl_to_step.md) | ribbon |
| [file.trash](changes/registry-file.trash.md) | ribbon |
| [file.verify](changes/registry-file.verify.md) | ribbon |
| [file.verify\_export](changes/registry-file.verify_export.md) | ribbon |
| [form.blend.export](changes/registry-form.blend.export.md) | ribbon |
| [form.blend.import](changes/registry-form.blend.import.md) | ribbon |
| [form.edit](changes/registry-form.edit.md) | ribbon |
| [form.pipe](changes/registry-form.pipe.md) | ribbon |
| [form.prototype.close](changes/registry-form.prototype.close.md) | params, ribbon |
| [form.prototype.commit](changes/registry-form.prototype.commit.md) | params, ribbon |
| [form.prototype.create](changes/registry-form.prototype.create.md) | params, ribbon |
| [form.prototype.extrude\_drag](changes/registry-form.prototype.extrude_drag.md) | ribbon |
| [form.prototype.finish\_options](changes/registry-form.prototype.finish_options.md) | params, ribbon |
| [form.prototype.insert\_edge](changes/registry-form.prototype.insert_edge.md) | ribbon |
| [form.prototype.insert\_loop](changes/registry-form.prototype.insert_loop.md) | params, ribbon |
| [form.prototype.insert\_points](changes/registry-form.prototype.insert_points.md) | ribbon |
| [form.prototype.inspect](changes/registry-form.prototype.inspect.md) | params, ribbon |
| [form.prototype.make\_symmetric](changes/registry-form.prototype.make_symmetric.md) | ribbon |
| [form.prototype.match](changes/registry-form.prototype.match.md) | ribbon |
| [form.prototype.parameters](changes/registry-form.prototype.parameters.md) | ribbon |
| [form.prototype.project](changes/registry-form.prototype.project.md) | ribbon |
| [form.prototype.quality](changes/registry-form.prototype.quality.md) | ribbon |
| [form.prototype.redo](changes/registry-form.prototype.redo.md) | params, ribbon |
| [form.prototype.refine](changes/registry-form.prototype.refine.md) | ribbon |
| [form.prototype.set\_surface\_vertices](changes/registry-form.prototype.set_surface_vertices.md) | ribbon |
| [form.prototype.set\_vertices](changes/registry-form.prototype.set_vertices.md) | ribbon |
| [form.prototype.symmetry](changes/registry-form.prototype.symmetry.md) | ribbon |
| [form.prototype.tool.apply](changes/registry-form.prototype.tool.apply.md) | params, ribbon |
| [form.prototype.tool.begin](changes/registry-form.prototype.tool.begin.md) | ribbon |
| [form.prototype.tool.cancel](changes/registry-form.prototype.tool.cancel.md) | params, ribbon |
| [form.prototype.tool.preview](changes/registry-form.prototype.tool.preview.md) | params, ribbon |
| [form.prototype.topology](changes/registry-form.prototype.topology.md) | params, ribbon |
| [form.prototype.transform](changes/registry-form.prototype.transform.md) | ribbon |
| [form.prototype.undo](changes/registry-form.prototype.undo.md) | params, ribbon |
| [form.prototype.unweld](changes/registry-form.prototype.unweld.md) | ribbon |
| [form.prototype.validate](changes/registry-form.prototype.validate.md) | params, ribbon |
| [form.prototype.weld](changes/registry-form.prototype.weld.md) | ribbon |
| [form.refined\_weld](changes/registry-form.refined_weld.md) | ribbon |
| [form.refined\_weld.remove](changes/registry-form.refined_weld.remove.md) | ribbon |
| [form.repair](changes/registry-form.repair.md) | ribbon |
| [form.surface](changes/registry-form.surface.md) | ribbon |
| [frame.cope](changes/registry-frame.cope.md) | params, ribbon |
| [frame.end\_cap](changes/registry-frame.end_cap.md) | params, ribbon |
| [frame.end\_plate](changes/registry-frame.end_plate.md) | params, ribbon |
| [frame.end\_plate.inspect](changes/registry-frame.end_plate.inspect.md) | params, ribbon |
| [frame.export\_cope\_dxf](changes/registry-frame.export_cope_dxf.md) | ribbon |
| [frame.gusset](changes/registry-frame.gusset.md) | params, ribbon |
| [frame.member](changes/registry-frame.member.md) | params, ribbon |
| [frame.multi\_trim](changes/registry-frame.multi_trim.md) | params, ribbon |
| [frame.plate](changes/registry-frame.plate.md) | params, ribbon |
| [frame.profile.insert](changes/registry-frame.profile.insert.md) | params, ribbon |
| [frame.profile.list](changes/registry-frame.profile.list.md) | ribbon |
| [frame.profile.properties](changes/registry-frame.profile.properties.md) | ribbon |
| [frame.remove\_member](changes/registry-frame.remove_member.md) | ribbon |
| [frame.rotate\_member](changes/registry-frame.rotate_member.md) | params, ribbon |
| [frame.trim](changes/registry-frame.trim.md) | params, ribbon |
| [gear.edit](changes/registry-gear.edit.md) | params, ribbon |
| [gear.insert](changes/registry-gear.insert.md) | ribbon |
| [generator.check](changes/registry-generator.check.md) | ribbon |
| [generator.code](changes/registry-generator.code.md) | ribbon |
| [generator.insert](changes/registry-generator.insert.md) | params, ribbon |
| [generator.list](changes/registry-generator.list.md) | ribbon |
| [generator.parse](changes/registry-generator.parse.md) | ribbon |
| [generator.template](changes/registry-generator.template.md) | ribbon |
| [inspect.accessibility](changes/registry-inspect.accessibility.md) | ribbon |
| [inspect.analysis](changes/registry-inspect.analysis.md) | ribbon |
| [inspect.center\_of\_mass](changes/registry-inspect.center_of_mass.md) | ribbon |
| [inspect.classify\_points](changes/registry-inspect.classify_points.md) | params, ribbon |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params, ribbon |
| [inspect.colored\_components](changes/registry-inspect.colored_components.md) | ribbon |
| [inspect.compare](changes/registry-inspect.compare.md) | params, ribbon |
| [inspect.compare\_picture](changes/registry-inspect.compare_picture.md) | ribbon |
| [inspect.continuity](changes/registry-inspect.continuity.md) | ribbon |
| [inspect.control\_net](changes/registry-inspect.control_net.md) | ribbon |
| [inspect.control\_net\_check](changes/registry-inspect.control_net_check.md) | ribbon |
| [inspect.curvature\_comb](changes/registry-inspect.curvature_comb.md) | params, ribbon |
| [inspect.curvature\_map](changes/registry-inspect.curvature_map.md) | ribbon |
| [inspect.draft](changes/registry-inspect.draft.md) | ribbon |
| [inspect.environment\_map](changes/registry-inspect.environment_map.md) | ribbon |
| [inspect.face\_kernel\_info](changes/registry-inspect.face_kernel_info.md) | ribbon |
| [inspect.fastener\_rationalize](changes/registry-inspect.fastener_rationalize.md) | ribbon |
| [inspect.free\_occurrences](changes/registry-inspect.free_occurrences.md) | params, ribbon |
| [inspect.hole\_stacks](changes/registry-inspect.hole_stacks.md) | params, ribbon |
| [inspect.holes](changes/registry-inspect.holes.md) | params, ribbon |
| [inspect.interference](changes/registry-inspect.interference.md) | params, ribbon |
| [inspect.isocurve](changes/registry-inspect.isocurve.md) | ribbon |
| [inspect.machinability](changes/registry-inspect.machinability.md) | params, ribbon |
| [inspect.measure](changes/registry-inspect.measure.md) | params, ribbon |
| [inspect.minimum\_radius](changes/registry-inspect.minimum_radius.md) | params, ribbon |
| [inspect.overhang](changes/registry-inspect.overhang.md) | ribbon |
| [inspect.overhang.report](changes/registry-inspect.overhang.report.md) | ribbon |
| [inspect.parameter\_sweep](changes/registry-inspect.parameter_sweep.md) | ribbon |
| [inspect.parameter\_variants](changes/registry-inspect.parameter_variants.md) | ribbon |
| [inspect.section](changes/registry-inspect.section.md) | ribbon |
| [inspect.section.delete](changes/registry-inspect.section.delete.md) | params, ribbon |
| [inspect.section.list](changes/registry-inspect.section.list.md) | params, ribbon |
| [inspect.section.rename](changes/registry-inspect.section.rename.md) | ribbon |
| [inspect.section.save](changes/registry-inspect.section.save.md) | ribbon |
| [inspect.section.show](changes/registry-inspect.section.show.md) | ribbon |
| [inspect.silhouette](changes/registry-inspect.silhouette.md) | ribbon |
| [inspect.socket\_reach](changes/registry-inspect.socket_reach.md) | ribbon |
| [inspect.surface\_types](changes/registry-inspect.surface_types.md) | ribbon |
| [inspect.sweep\_clearance](changes/registry-inspect.sweep_clearance.md) | params, ribbon |
| [inspect.thickness](changes/registry-inspect.thickness.md) | params, ribbon |
| [inspect.tolerance\_stack](changes/registry-inspect.tolerance_stack.md) | params, ribbon |
| [inspect.where\_used](changes/registry-inspect.where_used.md) | ribbon |
| [inspect.zebra](changes/registry-inspect.zebra.md) | ribbon |
| [joint.as\_built](changes/registry-joint.as_built.md) | params, ribbon |
| [joint.cam](changes/registry-joint.cam.md) | params, ribbon |
| [joint.create](changes/registry-joint.create.md) | params, ribbon |
| [joint.delete](changes/registry-joint.delete.md) | ribbon |
| [joint.drive](changes/registry-joint.drive.md) | params, ribbon |
| [joint.dynamics](changes/registry-joint.dynamics.md) | ribbon |
| [joint.edit](changes/registry-joint.edit.md) | params, ribbon |
| [joint.find\_limits](changes/registry-joint.find_limits.md) | params, ribbon |
| [joint.gear](changes/registry-joint.gear.md) | ribbon |
| [joint.inspect](changes/registry-joint.inspect.md) | ribbon |
| [joint.limits](changes/registry-joint.limits.md) | ribbon |
| [joint.list](changes/registry-joint.list.md) | params, ribbon |
| [joint.motion\_link](changes/registry-joint.motion_link.md) | params, ribbon |
| [joint.origin](changes/registry-joint.origin.md) | params, ribbon |
| [joint.origin\_frame](changes/registry-joint.origin_frame.md) | ribbon |
| [joint.rack\_pinion](changes/registry-joint.rack_pinion.md) | ribbon |
| [joint.reach](changes/registry-joint.reach.md) | params, ribbon |
| [joint.rigid\_group](changes/registry-joint.rigid_group.md) | ribbon |
| [joint.screw](changes/registry-joint.screw.md) | ribbon |
| [joint.solve](changes/registry-joint.solve.md) | ribbon |
| [joint.sweep](changes/registry-joint.sweep.md) | params, ribbon |
| [layout.apply](changes/registry-layout.apply.md) | ribbon |
| [layout.delete](changes/registry-layout.delete.md) | ribbon |
| [layout.get](changes/registry-layout.get.md) | ribbon |
| [layout.reset](changes/registry-layout.reset.md) | ribbon |
| [layout.save](changes/registry-layout.save.md) | ribbon |
| [layout.workspace.select](changes/registry-layout.workspace.select.md) | ribbon |
| [library.apply](changes/registry-library.apply.md) | ribbon |
| [library.export](changes/registry-library.export.md) | ribbon |
| [library.inspect](changes/registry-library.inspect.md) | ribbon |
| [markup.add](changes/registry-markup.add.md) | ribbon |
| [markup.delete](changes/registry-markup.delete.md) | ribbon |
| [markup.edit](changes/registry-markup.edit.md) | ribbon |
| [markup.image](changes/registry-markup.image.md) | ribbon |
| [markup.list](changes/registry-markup.list.md) | ribbon |
| [markup.reject](changes/registry-markup.reject.md) | ribbon |
| [markup.reopen](changes/registry-markup.reopen.md) | ribbon |
| [markup.reply](changes/registry-markup.reply.md) | ribbon |
| [markup.resolve](changes/registry-markup.resolve.md) | ribbon |
| [material.assign](changes/registry-material.assign.md) | params, ribbon |
| [material.create](changes/registry-material.create.md) | ribbon |
| [material.delete](changes/registry-material.delete.md) | ribbon |
| [material.edit](changes/registry-material.edit.md) | params, ribbon |
| [material.inspect](changes/registry-material.inspect.md) | ribbon |
| [material.list](changes/registry-material.list.md) | ribbon |
| [material.properties.directional](changes/registry-material.properties.directional.md) | params, ribbon |
| [material.properties.validate](changes/registry-material.properties.validate.md) | params, ribbon |
| [mesh.convert](changes/registry-mesh.convert.md) | ribbon |
| [mesh.reduce](changes/registry-mesh.reduce.md) | ribbon |
| [mesh.section\_stack](changes/registry-mesh.section_stack.md) | ribbon |
| [model.body\_features](changes/registry-model.body_features.md) | ribbon |
| [model.control\_net](changes/registry-model.control_net.md) | params, ribbon |
| [model.edges](changes/registry-model.edges.md) | ribbon |
| [model.faces](changes/registry-model.faces.md) | ribbon |
| [model.mesh](changes/registry-model.mesh.md) | ribbon |
| [model.threads](changes/registry-model.threads.md) | params, ribbon |
| [motion.delete](changes/registry-motion.delete.md) | ribbon |
| [motion.export](changes/registry-motion.export.md) | params, ribbon |
| [motion.export\_animation](changes/registry-motion.export_animation.md) | ribbon |
| [motion.interference](changes/registry-motion.interference.md) | params, ribbon |
| [motion.list](changes/registry-motion.list.md) | params, ribbon |
| [motion.load\_case](changes/registry-motion.load_case.md) | ribbon |
| [motion.play](changes/registry-motion.play.md) | ribbon |
| [motion.plot](changes/registry-motion.plot.md) | params, ribbon |
| [motion.simulate](changes/registry-motion.simulate.md) | params, ribbon |
| [motion.study](changes/registry-motion.study.md) | ribbon |
| [motion.trace](changes/registry-motion.trace.md) | params, ribbon |
| [motion.trace.edit](changes/registry-motion.trace.edit.md) | ribbon |
| [motion.trace.keep](changes/registry-motion.trace.keep.md) | ribbon |
| [named\_selection.apply](changes/registry-named_selection.apply.md) | ribbon |
| [named\_selection.delete](changes/registry-named_selection.delete.md) | ribbon |
| [named\_selection.list](changes/registry-named_selection.list.md) | params, ribbon |
| [named\_selection.rename](changes/registry-named_selection.rename.md) | ribbon |
| [named\_selection.save](changes/registry-named_selection.save.md) | ribbon |
| [named\_selection.update](changes/registry-named_selection.update.md) | ribbon |
| [note.add](changes/registry-note.add.md) | ribbon |
| [note.delete](changes/registry-note.delete.md) | ribbon |
| [note.list](changes/registry-note.list.md) | ribbon |
| [note.update](changes/registry-note.update.md) | ribbon |
| [occurrence.align](changes/registry-occurrence.align.md) | params, ribbon |
| [occurrence.bom\_type](changes/registry-occurrence.bom_type.md) | ribbon |
| [occurrence.copy](changes/registry-occurrence.copy.md) | ribbon |
| [occurrence.drag](changes/registry-occurrence.drag.md) | ribbon |
| [occurrence.enable](changes/registry-occurrence.enable.md) | ribbon |
| [occurrence.ground](changes/registry-occurrence.ground.md) | params, ribbon |
| [occurrence.move](changes/registry-occurrence.move.md) | params, ribbon |
| [occurrence.properties](changes/registry-occurrence.properties.md) | params, ribbon |
| [occurrence.reparent](changes/registry-occurrence.reparent.md) | ribbon |
| [panel.action](changes/registry-panel.action.md) | ribbon |
| [panel.activate](changes/registry-panel.activate.md) | ribbon |
| [panel.close](changes/registry-panel.close.md) | ribbon |
| [panel.collapse](changes/registry-panel.collapse.md) | ribbon |
| [panel.dismiss](changes/registry-panel.dismiss.md) | ribbon |
| [panel.float](changes/registry-panel.float.md) | ribbon |
| [panel.focus](changes/registry-panel.focus.md) | ribbon |
| [panel.focus.next](changes/registry-panel.focus.next.md) | ribbon |
| [panel.focus.previous](changes/registry-panel.focus.previous.md) | ribbon |
| [panel.list](changes/registry-panel.list.md) | ribbon |
| [panel.move](changes/registry-panel.move.md) | ribbon |
| [panel.move.next\_zone](changes/registry-panel.move.next_zone.md) | ribbon |
| [panel.native\_close](changes/registry-panel.native_close.md) | ribbon |
| [panel.open](changes/registry-panel.open.md) | ribbon |
| [panel.peek](changes/registry-panel.peek.md) | ribbon |
| [panel.popout](changes/registry-panel.popout.md) | ribbon |
| [panel.reset\_pair](changes/registry-panel.reset_pair.md) | ribbon |
| [panel.resize](changes/registry-panel.resize.md) | ribbon |
| [panel.resize\_pair](changes/registry-panel.resize_pair.md) | ribbon |
| [panel.sash.down](changes/registry-panel.sash.down.md) | ribbon |
| [panel.sash.left](changes/registry-panel.sash.left.md) | ribbon |
| [panel.sash.reset](changes/registry-panel.sash.reset.md) | ribbon |
| [panel.sash.right](changes/registry-panel.sash.right.md) | ribbon |
| [panel.sash.up](changes/registry-panel.sash.up.md) | ribbon |
| [panel.toggle](changes/registry-panel.toggle.md) | ribbon |
| [parameters.add](changes/registry-parameters.add.md) | params, ribbon |
| [parameters.change](changes/registry-parameters.change.md) | params, ribbon |
| [parameters.comment](changes/registry-parameters.comment.md) | ribbon |
| [parameters.complete](changes/registry-parameters.complete.md) | ribbon |
| [parameters.delete](changes/registry-parameters.delete.md) | ribbon |
| [parameters.export](changes/registry-parameters.export.md) | params, ribbon |
| [parameters.favorite](changes/registry-parameters.favorite.md) | ribbon |
| [parameters.graph](changes/registry-parameters.graph.md) | ribbon |
| [parameters.import](changes/registry-parameters.import.md) | params, ribbon |
| [parameters.list](changes/registry-parameters.list.md) | params, ribbon |
| [parameters.move](changes/registry-parameters.move.md) | ribbon |
| [parameters.name\_driven](changes/registry-parameters.name_driven.md) | ribbon |
| [parameters.rename](changes/registry-parameters.rename.md) | ribbon |
| [parameters.users](changes/registry-parameters.users.md) | ribbon |
| [parts.fastener](changes/registry-parts.fastener.md) | params, ribbon |
| [parts.insert](changes/registry-parts.insert.md) | params, ribbon |
| [parts.library](changes/registry-parts.library.md) | ribbon |
| [parts.resize](changes/registry-parts.resize.md) | ribbon |
| [parts.seats](changes/registry-parts.seats.md) | ribbon |
| [plastic.assign\_rule](changes/registry-plastic.assign_rule.md) | ribbon |
| [plastic.boss](changes/registry-plastic.boss.md) | params, ribbon |
| [plastic.lip](changes/registry-plastic.lip.md) | params, ribbon |
| [plastic.manage\_rules](changes/registry-plastic.manage_rules.md) | ribbon |
| [plastic.rest](changes/registry-plastic.rest.md) | params, ribbon |
| [plastic.rules](changes/registry-plastic.rules.md) | ribbon |
| [plastic.snap\_fit](changes/registry-plastic.snap_fit.md) | params, ribbon |
| [plugin.check](changes/registry-plugin.check.md) | ribbon |
| [plugin.edit](changes/registry-plugin.edit.md) | ribbon |
| [plugin.grants](changes/registry-plugin.grants.md) | ribbon |
| [plugin.inspect](changes/registry-plugin.inspect.md) | ribbon |
| [plugin.install](changes/registry-plugin.install.md) | ribbon |
| [plugin.list](changes/registry-plugin.list.md) | ribbon |
| [plugin.precompile](changes/registry-plugin.precompile.md) | ribbon |
| [plugin.preview](changes/registry-plugin.preview.md) | ribbon |
| [plugin.remove](changes/registry-plugin.remove.md) | ribbon |
| [plugin.revoke](changes/registry-plugin.revoke.md) | ribbon |
| [plugin.run](changes/registry-plugin.run.md) | ribbon |
| [plugin.screen](changes/registry-plugin.screen.md) | ribbon |
| [plugin.screen\_run](changes/registry-plugin.screen_run.md) | ribbon |
| [plugin.screens](changes/registry-plugin.screens.md) | ribbon |
| [plugin.tools](changes/registry-plugin.tools.md) | ribbon |
| [pointcloud.delete](changes/registry-pointcloud.delete.md) | ribbon |
| [pointcloud.deviation](changes/registry-pointcloud.deviation.md) | ribbon |
| [pointcloud.edit](changes/registry-pointcloud.edit.md) | ribbon |
| [pointcloud.insert](changes/registry-pointcloud.insert.md) | ribbon |
| [pointcloud.list](changes/registry-pointcloud.list.md) | ribbon |
| [pointcloud.reload](changes/registry-pointcloud.reload.md) | ribbon |
| [pulley.insert](changes/registry-pulley.insert.md) | ribbon |
| [render.aging.describe](changes/registry-render.aging.describe.md) | ribbon |
| [render.backends](changes/registry-render.backends.md) | ribbon |
| [render.batch](changes/registry-render.batch.md) | ribbon |
| [render.camera.fit](changes/registry-render.camera.fit.md) | ribbon |
| [render.camera.get](changes/registry-render.camera.get.md) | ribbon |
| [render.camera.set](changes/registry-render.camera.set.md) | ribbon |
| [render.cancel](changes/registry-render.cancel.md) | ribbon |
| [render.coat.bind](changes/registry-render.coat.bind.md) | ribbon |
| [render.coat.unbind](changes/registry-render.coat.unbind.md) | ribbon |
| [render.compare](changes/registry-render.compare.md) | ribbon |
| [render.compare.divider](changes/registry-render.compare.divider.md) | ribbon |
| [render.effects.describe](changes/registry-render.effects.describe.md) | ribbon |
| [render.environment.set](changes/registry-render.environment.set.md) | ribbon |
| [render.export](changes/registry-render.export.md) | ribbon |
| [render.hdr.inspect](changes/registry-render.hdr.inspect.md) | ribbon |
| [render.library.appearance.apply](changes/registry-render.library.appearance.apply.md) | ribbon |
| [render.library.describe](changes/registry-render.library.describe.md) | ribbon |
| [render.library.environment.apply](changes/registry-render.library.environment.apply.md) | ribbon |
| [render.library.list](changes/registry-render.library.list.md) | ribbon |
| [render.library.physical.prepare](changes/registry-render.library.physical.prepare.md) | ribbon |
| [render.library.preview](changes/registry-render.library.preview.md) | ribbon |
| [render.library.studio.apply](changes/registry-render.library.studio.apply.md) | ribbon |
| [render.library.studio.prepare](changes/registry-render.library.studio.prepare.md) | ribbon |
| [render.library.surface.bind](changes/registry-render.library.surface.bind.md) | ribbon |
| [render.library.surface.prepare](changes/registry-render.library.surface.prepare.md) | ribbon |
| [render.library.surface.unbind](changes/registry-render.library.surface.unbind.md) | ribbon |
| [render.library.targets](changes/registry-render.library.targets.md) | ribbon |
| [render.lights.add](changes/registry-render.lights.add.md) | ribbon |
| [render.lights.duplicate](changes/registry-render.lights.duplicate.md) | ribbon |
| [render.lights.list](changes/registry-render.lights.list.md) | ribbon |
| [render.lights.mute](changes/registry-render.lights.mute.md) | ribbon |
| [render.lights.remove](changes/registry-render.lights.remove.md) | ribbon |
| [render.lights.set](changes/registry-render.lights.set.md) | ribbon |
| [render.lights.solo](changes/registry-render.lights.solo.md) | ribbon |
| [render.optics.bind](changes/registry-render.optics.bind.md) | ribbon |
| [render.optics.unbind](changes/registry-render.optics.unbind.md) | ribbon |
| [render.output.size](changes/registry-render.output.size.md) | ribbon |
| [render.preflight](changes/registry-render.preflight.md) | ribbon |
| [render.preflight.copy](changes/registry-render.preflight.copy.md) | ribbon |
| [render.preset.apply](changes/registry-render.preset.apply.md) | ribbon |
| [render.preset.resolve](changes/registry-render.preset.resolve.md) | ribbon |
| [render.quality.prepare](changes/registry-render.quality.prepare.md) | ribbon |
| [render.result.close](changes/registry-render.result.close.md) | ribbon |
| [render.result.copy](changes/registry-render.result.copy.md) | ribbon |
| [render.result.discard](changes/registry-render.result.discard.md) | ribbon |
| [render.result.pin](changes/registry-render.result.pin.md) | ribbon |
| [render.result.regrade](changes/registry-render.result.regrade.md) | ribbon |
| [render.result.select](changes/registry-render.result.select.md) | ribbon |
| [render.result.view](changes/registry-render.result.view.md) | ribbon |
| [render.scene](changes/registry-render.scene.md) | ribbon |
| [render.settings.apply](changes/registry-render.settings.apply.md) | ribbon |
| [render.settings.capture\_hdr](changes/registry-render.settings.capture_hdr.md) | ribbon |
| [render.settings.get](changes/registry-render.settings.get.md) | ribbon |
| [render.settings.set](changes/registry-render.settings.set.md) | ribbon |
| [render.shot.duplicate](changes/registry-render.shot.duplicate.md) | ribbon |
| [render.shot.remove](changes/registry-render.shot.remove.md) | ribbon |
| [render.shot.rename](changes/registry-render.shot.rename.md) | ribbon |
| [render.stage.backdrop](changes/registry-render.stage.backdrop.md) | ribbon |
| [render.stage.clear](changes/registry-render.stage.clear.md) | ribbon |
| [render.stage.ground](changes/registry-render.stage.ground.md) | ribbon |
| [render.start](changes/registry-render.start.md) | ribbon |
| [render.status](changes/registry-render.status.md) | ribbon |
| [render.surface.import](changes/registry-render.surface.import.md) | ribbon |
| [render.texture.list](changes/registry-render.texture.list.md) | ribbon |
| [render.texture.remove](changes/registry-render.texture.remove.md) | ribbon |
| [route.accept](changes/registry-route.accept.md) | ribbon |
| [route.body](changes/registry-route.body.md) | params, ribbon |
| [route.check](changes/registry-route.check.md) | params, ribbon |
| [route.create](changes/registry-route.create.md) | params, ribbon |
| [route.delete](changes/registry-route.delete.md) | ribbon |
| [route.edit](changes/registry-route.edit.md) | params, ribbon |
| [route.list](changes/registry-route.list.md) | params, ribbon |
| [scan.align](changes/registry-scan.align.md) | params, ribbon |
| [select.all](changes/registry-select.all.md) | params, ribbon |
| [select.boundary](changes/registry-select.boundary.md) | ribbon |
| [select.clear](changes/registry-select.clear.md) | params, ribbon |
| [select.edge\_loop](changes/registry-select.edge_loop.md) | ribbon |
| [select.filter](changes/registry-select.filter.md) | ribbon |
| [select.invert](changes/registry-select.invert.md) | ribbon |
| [select.mode](changes/registry-select.mode.md) | ribbon |
| [select.parallel\_edges](changes/registry-select.parallel_edges.md) | ribbon |
| [select.same\_look](changes/registry-select.same_look.md) | ribbon |
| [select.set](changes/registry-select.set.md) | params, ribbon |
| [select.sharp\_edges](changes/registry-select.sharp_edges.md) | params, ribbon |
| [selection.delete](changes/registry-selection.delete.md) | params, ribbon |
| [selection.get](changes/registry-selection.get.md) | params, ribbon |
| [settings.profile.apply](changes/registry-settings.profile.apply.md) | ribbon |
| [settings.profile.delete](changes/registry-settings.profile.delete.md) | ribbon |
| [settings.profile.export](changes/registry-settings.profile.export.md) | ribbon |
| [settings.profile.import](changes/registry-settings.profile.import.md) | ribbon |
| [settings.profile.list](changes/registry-settings.profile.list.md) | ribbon |
| [settings.profile.rename](changes/registry-settings.profile.rename.md) | ribbon |
| [settings.profile.save](changes/registry-settings.profile.save.md) | ribbon |
| [shaft\_spline.insert](changes/registry-shaft_spline.insert.md) | ribbon |
| [sheet.bead](changes/registry-sheet.bead.md) | params, ribbon |
| [sheet.bend\_notes.add](changes/registry-sheet.bend_notes.add.md) | ribbon |
| [sheet.convert](changes/registry-sheet.convert.md) | params, ribbon |
| [sheet.corner\_join](changes/registry-sheet.corner_join.md) | params, ribbon |
| [sheet.export\_bend\_table](changes/registry-sheet.export_bend_table.md) | ribbon |
| [sheet.export\_dxf](changes/registry-sheet.export_dxf.md) | params, ribbon |
| [sheet.flange](changes/registry-sheet.flange.md) | params, ribbon |
| [sheet.flat\_pattern](changes/registry-sheet.flat_pattern.md) | ribbon |
| [sheet.fold](changes/registry-sheet.fold.md) | params, ribbon |
| [sheet.hardware](changes/registry-sheet.hardware.md) | params, ribbon |
| [sheet.hem](changes/registry-sheet.hem.md) | params, ribbon |
| [sheet.jog](changes/registry-sheet.jog.md) | params, ribbon |
| [sheet.manage\_rules](changes/registry-sheet.manage_rules.md) | params, ribbon |
| [sheet.measure\_body](changes/registry-sheet.measure_body.md) | ribbon |
| [sheet.path\_flange](changes/registry-sheet.path_flange.md) | params, ribbon |
| [sheet.perforate](changes/registry-sheet.perforate.md) | params, ribbon |
| [sheet.recognize](changes/registry-sheet.recognize.md) | params, ribbon |
| [sheet.refold](changes/registry-sheet.refold.md) | params, ribbon |
| [sheet.rule\_library](changes/registry-sheet.rule_library.md) | ribbon |
| [sheet.rules](changes/registry-sheet.rules.md) | ribbon |
| [sheet.tab](changes/registry-sheet.tab.md) | params, ribbon |
| [sheet.unfold](changes/registry-sheet.unfold.md) | params, ribbon |
| [sketch.arc.center\_point](changes/registry-sketch.arc.center_point.md) | params, ribbon |
| [sketch.arc.tangent](changes/registry-sketch.arc.tangent.md) | params, ribbon |
| [sketch.arc.three\_point](changes/registry-sketch.arc.three_point.md) | params, ribbon |
| [sketch.arc3d](changes/registry-sketch.arc3d.md) | ribbon |
| [sketch.auto\_constrain](changes/registry-sketch.auto_constrain.md) | params, ribbon |
| [sketch.auto\_constrain\_from\_datum](changes/registry-sketch.auto_constrain_from_datum.md) | params, ribbon |
| [sketch.auto\_project](changes/registry-sketch.auto_project.md) | ribbon |
| [sketch.blend\_curve](changes/registry-sketch.blend_curve.md) | params, ribbon |
| [sketch.blend\_curve3d](changes/registry-sketch.blend_curve3d.md) | params, ribbon |
| [sketch.break](changes/registry-sketch.break.md) | params, ribbon |
| [sketch.break\_link](changes/registry-sketch.break_link.md) | ribbon |
| [sketch.brush\_3d](changes/registry-sketch.brush_3d.md) | ribbon |
| [sketch.cancel](changes/registry-sketch.cancel.md) | params, ribbon |
| [sketch.centerline](changes/registry-sketch.centerline.md) | params, ribbon |
| [sketch.chain](changes/registry-sketch.chain.md) | params, ribbon |
| [sketch.chamfer.distance\_angle](changes/registry-sketch.chamfer.distance_angle.md) | params, ribbon |
| [sketch.chamfer.equal\_distance](changes/registry-sketch.chamfer.equal_distance.md) | params, ribbon |
| [sketch.chamfer.two\_distance](changes/registry-sketch.chamfer.two_distance.md) | params, ribbon |
| [sketch.circle.center](changes/registry-sketch.circle.center.md) | params, ribbon |
| [sketch.circle.three\_point](changes/registry-sketch.circle.three_point.md) | params, ribbon |
| [sketch.circle.three\_tangent](changes/registry-sketch.circle.three_tangent.md) | params, ribbon |
| [sketch.circle.two\_point](changes/registry-sketch.circle.two_point.md) | params, ribbon |
| [sketch.circle.two\_tangent](changes/registry-sketch.circle.two_tangent.md) | params, ribbon |
| [sketch.conic](changes/registry-sketch.conic.md) | params, ribbon |
| [sketch.constrainer](changes/registry-sketch.constrainer.md) | params, ribbon |
| [sketch.constraint.along\_axis](changes/registry-sketch.constraint.along_axis.md) | params, ribbon |
| [sketch.constraint.coincident](changes/registry-sketch.constraint.coincident.md) | params, ribbon |
| [sketch.constraint.collinear](changes/registry-sketch.constraint.collinear.md) | params, ribbon |
| [sketch.constraint.concentric](changes/registry-sketch.constraint.concentric.md) | params, ribbon |
| [sketch.constraint.curvature](changes/registry-sketch.constraint.curvature.md) | params, ribbon |
| [sketch.constraint.equal](changes/registry-sketch.constraint.equal.md) | params, ribbon |
| [sketch.constraint.fix](changes/registry-sketch.constraint.fix.md) | params, ribbon |
| [sketch.constraint.horizontal](changes/registry-sketch.constraint.horizontal.md) | params, ribbon |
| [sketch.constraint.horizontal\_vertical](changes/registry-sketch.constraint.horizontal_vertical.md) | params, ribbon |
| [sketch.constraint.midpoint](changes/registry-sketch.constraint.midpoint.md) | params, ribbon |
| [sketch.constraint.on\_plane](changes/registry-sketch.constraint.on_plane.md) | params, ribbon |
| [sketch.constraint.parallel](changes/registry-sketch.constraint.parallel.md) | params, ribbon |
| [sketch.constraint.perpendicular](changes/registry-sketch.constraint.perpendicular.md) | params, ribbon |
| [sketch.constraint.pierce](changes/registry-sketch.constraint.pierce.md) | params, ribbon |
| [sketch.constraint.polygon](changes/registry-sketch.constraint.polygon.md) | params, ribbon |
| [sketch.constraint.symmetry](changes/registry-sketch.constraint.symmetry.md) | params, ribbon |
| [sketch.constraint.tangent](changes/registry-sketch.constraint.tangent.md) | params, ribbon |
| [sketch.constraint.vertical](changes/registry-sketch.constraint.vertical.md) | params, ribbon |
| [sketch.construction](changes/registry-sketch.construction.md) | params, ribbon |
| [sketch.construction\_line](changes/registry-sketch.construction_line.md) | params, ribbon |
| [sketch.construction\_line.angle](changes/registry-sketch.construction_line.angle.md) | params, ribbon |
| [sketch.construction\_line.bisector](changes/registry-sketch.construction_line.bisector.md) | params, ribbon |
| [sketch.construction\_line.horizontal](changes/registry-sketch.construction_line.horizontal.md) | params, ribbon |
| [sketch.construction\_line.parallel](changes/registry-sketch.construction_line.parallel.md) | params, ribbon |
| [sketch.construction\_line.perpendicular](changes/registry-sketch.construction_line.perpendicular.md) | params, ribbon |
| [sketch.construction\_line.tangent\_at](changes/registry-sketch.construction_line.tangent_at.md) | params, ribbon |
| [sketch.construction\_line.tangent\_external](changes/registry-sketch.construction_line.tangent_external.md) | params, ribbon |
| [sketch.construction\_line.tangent\_two](changes/registry-sketch.construction_line.tangent_two.md) | params, ribbon |
| [sketch.construction\_line.vertical](changes/registry-sketch.construction_line.vertical.md) | params, ribbon |
| [sketch.copy](changes/registry-sketch.copy.md) | params, ribbon |
| [sketch.create](changes/registry-sketch.create.md) | params, ribbon |
| [sketch.create3d](changes/registry-sketch.create3d.md) | ribbon |
| [sketch.crosshairs](changes/registry-sketch.crosshairs.md) | params, ribbon |
| [sketch.cut](changes/registry-sketch.cut.md) | params, ribbon |
| [sketch.delete](changes/registry-sketch.delete.md) | params, ribbon |
| [sketch.detach\_point](changes/registry-sketch.detach_point.md) | params, ribbon |
| [sketch.dimension](changes/registry-sketch.dimension.md) | params, ribbon |
| [sketch.dimension\_text](changes/registry-sketch.dimension_text.md) | params, ribbon |
| [sketch.dimension\_tolerance](changes/registry-sketch.dimension_tolerance.md) | ribbon |
| [sketch.drag](changes/registry-sketch.drag.md) | params, ribbon |
| [sketch.drag\_end](changes/registry-sketch.drag_end.md) | params, ribbon |
| [sketch.draw.dimensioned](changes/registry-sketch.draw.dimensioned.md) | ribbon |
| [sketch.drawing\_bounds](changes/registry-sketch.drawing_bounds.md) | ribbon |
| [sketch.edit](changes/registry-sketch.edit.md) | ribbon |
| [sketch.edit\_ink](changes/registry-sketch.edit_ink.md) | ribbon |
| [sketch.edit\_text](changes/registry-sketch.edit_text.md) | params, ribbon |
| [sketch.ellipse](changes/registry-sketch.ellipse.md) | params, ribbon |
| [sketch.equation\_curve](changes/registry-sketch.equation_curve.md) | params, ribbon |
| [sketch.equation\_curve.edit](changes/registry-sketch.equation_curve.edit.md) | params, ribbon |
| [sketch.erase\_ink](changes/registry-sketch.erase_ink.md) | ribbon |
| [sketch.export\_dxf](changes/registry-sketch.export_dxf.md) | ribbon |
| [sketch.export\_svg](changes/registry-sketch.export_svg.md) | ribbon |
| [sketch.extend](changes/registry-sketch.extend.md) | params, ribbon |
| [sketch.fillet](changes/registry-sketch.fillet.md) | params, ribbon |
| [sketch.finish](changes/registry-sketch.finish.md) | ribbon |
| [sketch.finish\_auto\_constrain](changes/registry-sketch.finish_auto_constrain.md) | params, ribbon |
| [sketch.fit\_curves\_to\_section](changes/registry-sketch.fit_curves_to_section.md) | ribbon |
| [sketch.freeze\_link](changes/registry-sketch.freeze_link.md) | ribbon |
| [sketch.glyphs](changes/registry-sketch.glyphs.md) | params, ribbon |
| [sketch.group.close](changes/registry-sketch.group.close.md) | params, ribbon |
| [sketch.group.make](changes/registry-sketch.group.make.md) | params, ribbon |
| [sketch.group.open](changes/registry-sketch.group.open.md) | params, ribbon |
| [sketch.group.properties](changes/registry-sketch.group.properties.md) | params, ribbon |
| [sketch.group.ungroup](changes/registry-sketch.group.ungroup.md) | params, ribbon |
| [sketch.include\_3d](changes/registry-sketch.include_3d.md) | ribbon |
| [sketch.infinite](changes/registry-sketch.infinite.md) | params, ribbon |
| [sketch.insert\_airfoil](changes/registry-sketch.insert_airfoil.md) | ribbon |
| [sketch.insert\_dxf](changes/registry-sketch.insert_dxf.md) | params, ribbon |
| [sketch.insert\_svg](changes/registry-sketch.insert_svg.md) | params, ribbon |
| [sketch.inspect](changes/registry-sketch.inspect.md) | ribbon |
| [sketch.intersect](changes/registry-sketch.intersect.md) | ribbon |
| [sketch.intersection\_curve](changes/registry-sketch.intersection_curve.md) | ribbon |
| [sketch.isoparametric\_curve](changes/registry-sketch.isoparametric_curve.md) | ribbon |
| [sketch.line](changes/registry-sketch.line.md) | params, ribbon |
| [sketch.line.midpoint](changes/registry-sketch.line.midpoint.md) | params, ribbon |
| [sketch.line3d](changes/registry-sketch.line3d.md) | ribbon |
| [sketch.link\_visibility](changes/registry-sketch.link_visibility.md) | ribbon |
| [sketch.loose\_ends](changes/registry-sketch.loose_ends.md) | params, ribbon |
| [sketch.loose\_ends.tie](changes/registry-sketch.loose_ends.tie.md) | params, ribbon |
| [sketch.merge\_lines](changes/registry-sketch.merge_lines.md) | params, ribbon |
| [sketch.mirror](changes/registry-sketch.mirror.md) | params, ribbon |
| [sketch.move](changes/registry-sketch.move.md) | params, ribbon |
| [sketch.move3d](changes/registry-sketch.move3d.md) | params, ribbon |
| [sketch.move\_ink](changes/registry-sketch.move_ink.md) | ribbon |
| [sketch.move\_point](changes/registry-sketch.move_point.md) | params, ribbon |
| [sketch.move\_points](changes/registry-sketch.move_points.md) | params, ribbon |
| [sketch.offset](changes/registry-sketch.offset.md) | params, ribbon |
| [sketch.offset.break](changes/registry-sketch.offset.break.md) | params, ribbon |
| [sketch.options](changes/registry-sketch.options.md) | ribbon |
| [sketch.paste](changes/registry-sketch.paste.md) | params, ribbon |
| [sketch.paste\_ink](changes/registry-sketch.paste_ink.md) | ribbon |
| [sketch.pattern.circular](changes/registry-sketch.pattern.circular.md) | params, ribbon |
| [sketch.pattern.rectangular](changes/registry-sketch.pattern.rectangular.md) | params, ribbon |
| [sketch.point](changes/registry-sketch.point.md) | params, ribbon |
| [sketch.point.divide](changes/registry-sketch.point.divide.md) | params, ribbon |
| [sketch.point3d](changes/registry-sketch.point3d.md) | ribbon |
| [sketch.polygon.circumscribed](changes/registry-sketch.polygon.circumscribed.md) | params, ribbon |
| [sketch.polygon.edge](changes/registry-sketch.polygon.edge.md) | params, ribbon |
| [sketch.polygon.inscribed](changes/registry-sketch.polygon.inscribed.md) | params, ribbon |
| [sketch.project](changes/registry-sketch.project.md) | params, ribbon |
| [sketch.project\_to\_surface](changes/registry-sketch.project_to_surface.md) | params, ribbon |
| [sketch.rectangle.center](changes/registry-sketch.rectangle.center.md) | params, ribbon |
| [sketch.rectangle.edge\_center](changes/registry-sketch.rectangle.edge_center.md) | params, ribbon |
| [sketch.rectangle.rounded](changes/registry-sketch.rectangle.rounded.md) | params, ribbon |
| [sketch.rectangle.three\_point](changes/registry-sketch.rectangle.three_point.md) | params, ribbon |
| [sketch.rectangle.two\_point](changes/registry-sketch.rectangle.two_point.md) | params, ribbon |
| [sketch.redefine](changes/registry-sketch.redefine.md) | ribbon |
| [sketch.references](changes/registry-sketch.references.md) | ribbon |
| [sketch.remove\_link](changes/registry-sketch.remove_link.md) | ribbon |
| [sketch.repair\_link](changes/registry-sketch.repair_link.md) | ribbon |
| [sketch.replace](changes/registry-sketch.replace.md) | ribbon |
| [sketch.resume\_link](changes/registry-sketch.resume_link.md) | ribbon |
| [sketch.scale](changes/registry-sketch.scale.md) | params, ribbon |
| [sketch.scale\_ink](changes/registry-sketch.scale_ink.md) | ribbon |
| [sketch.set\_color](changes/registry-sketch.set_color.md) | ribbon |
| [sketch.slot.arc\_center](changes/registry-sketch.slot.arc_center.md) | params, ribbon |
| [sketch.slot.arc\_three\_point](changes/registry-sketch.slot.arc_three_point.md) | params, ribbon |
| [sketch.slot.center\_point](changes/registry-sketch.slot.center_point.md) | params, ribbon |
| [sketch.slot.center\_to\_center](changes/registry-sketch.slot.center_to_center.md) | params, ribbon |
| [sketch.slot.overall](changes/registry-sketch.slot.overall.md) | params, ribbon |
| [sketch.snap](changes/registry-sketch.snap.md) | ribbon |
| [sketch.solve](changes/registry-sketch.solve.md) | params, ribbon |
| [sketch.spline.control\_knots](changes/registry-sketch.spline.control_knots.md) | params, ribbon |
| [sketch.spline.control\_point](changes/registry-sketch.spline.control_point.md) | params, ribbon |
| [sketch.spline.control\_point\_5](changes/registry-sketch.spline.control_point_5.md) | params, ribbon |
| [sketch.spline.control\_polygon](changes/registry-sketch.spline.control_polygon.md) | params, ribbon |
| [sketch.spline.fit\_point](changes/registry-sketch.spline.fit_point.md) | params, ribbon |
| [sketch.spline.fit\_tolerance](changes/registry-sketch.spline.fit_tolerance.md) | params, ribbon |
| [sketch.spline.handles](changes/registry-sketch.spline.handles.md) | params, ribbon |
| [sketch.spline.insert\_point](changes/registry-sketch.spline.insert_point.md) | params, ribbon |
| [sketch.spline.remove\_point](changes/registry-sketch.spline.remove_point.md) | params, ribbon |
| [sketch.spline.reset\_handles](changes/registry-sketch.spline.reset_handles.md) | params, ribbon |
| [sketch.spline.reverse](changes/registry-sketch.spline.reverse.md) | params, ribbon |
| [sketch.spline3d](changes/registry-sketch.spline3d.md) | ribbon |
| [sketch.spline3d.control\_point](changes/registry-sketch.spline3d.control_point.md) | ribbon |
| [sketch.spun\_profile](changes/registry-sketch.spun_profile.md) | ribbon |
| [sketch.text](changes/registry-sketch.text.md) | params, ribbon |
| [sketch.toggle\_diameter](changes/registry-sketch.toggle_diameter.md) | params, ribbon |
| [sketch.toggle\_driven](changes/registry-sketch.toggle_driven.md) | params, ribbon |
| [sketch.transform](changes/registry-sketch.transform.md) | params, ribbon |
| [sketch.trim](changes/registry-sketch.trim.md) | params, ribbon |
| [sketch.trim.path](changes/registry-sketch.trim.path.md) | params, ribbon |
| [sketch.unlink\_curve\_group](changes/registry-sketch.unlink_curve_group.md) | params, ribbon |
| [sketch.update\_references](changes/registry-sketch.update_references.md) | ribbon |
| [solid.align](changes/registry-solid.align.md) | params, ribbon |
| [solid.boundary\_fill](changes/registry-solid.boundary_fill.md) | params, ribbon |
| [solid.bounding\_solid](changes/registry-solid.bounding_solid.md) | params, ribbon |
| [solid.box](changes/registry-solid.box.md) | params, ribbon |
| [solid.cam](changes/registry-solid.cam.md) | ribbon |
| [solid.cell\_grid](changes/registry-solid.cell_grid.md) | params, ribbon |
| [solid.chamfer](changes/registry-solid.chamfer.md) | params, ribbon |
| [solid.coil](changes/registry-solid.coil.md) | params, ribbon |
| [solid.combine](changes/registry-solid.combine.md) | params, ribbon |
| [solid.cone](changes/registry-solid.cone.md) | params, ribbon |
| [solid.cylinder](changes/registry-solid.cylinder.md) | params, ribbon |
| [solid.dogbone](changes/registry-solid.dogbone.md) | params, ribbon |
| [solid.dome](changes/registry-solid.dome.md) | params, ribbon |
| [solid.draft](changes/registry-solid.draft.md) | params, ribbon |
| [solid.emboss](changes/registry-solid.emboss.md) | params, ribbon |
| [solid.extrude](changes/registry-solid.extrude.md) | params, ribbon |
| [solid.fillet](changes/registry-solid.fillet.md) | params, ribbon |
| [solid.finger\_joint](changes/registry-solid.finger_joint.md) | ribbon |
| [solid.hole](changes/registry-solid.hole.md) | params, ribbon |
| [solid.loft](changes/registry-solid.loft.md) | params, ribbon |
| [solid.loft.handles](changes/registry-solid.loft.handles.md) | ribbon |
| [solid.mirror](changes/registry-solid.mirror.md) | params, ribbon |
| [solid.move](changes/registry-solid.move.md) | params, ribbon |
| [solid.offset\_face](changes/registry-solid.offset_face.md) | params, ribbon |
| [solid.pattern.circular](changes/registry-solid.pattern.circular.md) | params, ribbon |
| [solid.pattern.path](changes/registry-solid.pattern.path.md) | params, ribbon |
| [solid.pattern.rectangular](changes/registry-solid.pattern.rectangular.md) | params, ribbon |
| [solid.pipe](changes/registry-solid.pipe.md) | params, ribbon |
| [solid.press\_pull](changes/registry-solid.press_pull.md) | ribbon |
| [solid.remove](changes/registry-solid.remove.md) | params, ribbon |
| [solid.replace\_face](changes/registry-solid.replace_face.md) | params, ribbon |
| [solid.revolve](changes/registry-solid.revolve.md) | params, ribbon |
| [solid.rib](changes/registry-solid.rib.md) | params, ribbon |
| [solid.scale](changes/registry-solid.scale.md) | ribbon |
| [solid.shell](changes/registry-solid.shell.md) | params, ribbon |
| [solid.sphere](changes/registry-solid.sphere.md) | params, ribbon |
| [solid.split\_body](changes/registry-solid.split_body.md) | params, ribbon |
| [solid.split\_face](changes/registry-solid.split_face.md) | params, ribbon |
| [solid.sweep](changes/registry-solid.sweep.md) | params, ribbon |
| [solid.tab\_slot](changes/registry-solid.tab_slot.md) | params, ribbon |
| [solid.thread](changes/registry-solid.thread.md) | params, ribbon |
| [solid.torus](changes/registry-solid.torus.md) | params, ribbon |
| [solid.transform\_face](changes/registry-solid.transform_face.md) | params, ribbon |
| [solid.vertex\_chamfer](changes/registry-solid.vertex_chamfer.md) | params, ribbon |
| [solid.web](changes/registry-solid.web.md) | params, ribbon |
| [solid.wedge](changes/registry-solid.wedge.md) | params, ribbon |
| [storage.delete\_blob](changes/registry-storage.delete_blob.md) | ribbon |
| [storage.get](changes/registry-storage.get.md) | ribbon |
| [storage.list](changes/registry-storage.list.md) | ribbon |
| [storage.patch](changes/registry-storage.patch.md) | ribbon |
| [storage.set](changes/registry-storage.set.md) | ribbon |
| [surface.blend](changes/registry-surface.blend.md) | params, ribbon |
| [surface.boundary](changes/registry-surface.boundary.md) | params, ribbon |
| [surface.chamfer](changes/registry-surface.chamfer.md) | params, ribbon |
| [surface.extend](changes/registry-surface.extend.md) | params, ribbon |
| [surface.extrude](changes/registry-surface.extrude.md) | params, ribbon |
| [surface.fair](changes/registry-surface.fair.md) | params, ribbon |
| [surface.fillet](changes/registry-surface.fillet.md) | params, ribbon |
| [surface.loft](changes/registry-surface.loft.md) | params, ribbon |
| [surface.loft.handles](changes/registry-surface.loft.handles.md) | ribbon |
| [surface.match](changes/registry-surface.match.md) | params, ribbon |
| [surface.midsurface](changes/registry-surface.midsurface.md) | icon, params, ribbon |
| [surface.midsurface\_analyze](changes/registry-surface.midsurface_analyze.md) | icon, params, ribbon |
| [surface.morph](changes/registry-surface.morph.md) | ribbon |
| [surface.offset](changes/registry-surface.offset.md) | params, ribbon |
| [surface.offset\_curve](changes/registry-surface.offset_curve.md) | icon, params, ribbon |
| [surface.patch](changes/registry-surface.patch.md) | params, ribbon |
| [surface.reverse\_normal](changes/registry-surface.reverse_normal.md) | params, ribbon |
| [surface.revolve](changes/registry-surface.revolve.md) | params, ribbon |
| [surface.ruled](changes/registry-surface.ruled.md) | params, ribbon |
| [surface.stitch](changes/registry-surface.stitch.md) | params, ribbon |
| [surface.sweep](changes/registry-surface.sweep.md) | params, ribbon |
| [surface.thicken](changes/registry-surface.thicken.md) | params, ribbon |
| [surface.trim](changes/registry-surface.trim.md) | params, ribbon |
| [surface.unstitch](changes/registry-surface.unstitch.md) | params, ribbon |
| [surface.untrim](changes/registry-surface.untrim.md) | params, ribbon |
| [tab.layout.apply](changes/registry-tab.layout.apply.md) | ribbon |
| [tab.layout.list](changes/registry-tab.layout.list.md) | ribbon |
| [tab.layout.remove](changes/registry-tab.layout.remove.md) | ribbon |
| [tab.layout.rename](changes/registry-tab.layout.rename.md) | ribbon |
| [tab.layout.save](changes/registry-tab.layout.save.md) | ribbon |
| [tab.view.activate](changes/registry-tab.view.activate.md) | ribbon |
| [tab.view.beside](changes/registry-tab.view.beside.md) | ribbon |
| [tab.view.close](changes/registry-tab.view.close.md) | ribbon |
| [tab.view.close\_others](changes/registry-tab.view.close_others.md) | ribbon |
| [tab.view.close\_right](changes/registry-tab.view.close_right.md) | ribbon |
| [tab.view.collapse](changes/registry-tab.view.collapse.md) | ribbon |
| [tab.view.duplicate](changes/registry-tab.view.duplicate.md) | ribbon |
| [tab.view.equal\_sizes](changes/registry-tab.view.equal_sizes.md) | ribbon |
| [tab.view.layout](changes/registry-tab.view.layout.md) | ribbon |
| [tab.view.link](changes/registry-tab.view.link.md) | ribbon |
| [tab.view.list](changes/registry-tab.view.list.md) | ribbon |
| [tab.view.move](changes/registry-tab.view.move.md) | ribbon |
| [tab.view.move\_to\_window](changes/registry-tab.view.move_to_window.md) | ribbon |
| [tab.view.open](changes/registry-tab.view.open.md) | ribbon |
| [tab.view.pop\_out](changes/registry-tab.view.pop_out.md) | ribbon |
| [tab.view.rename](changes/registry-tab.view.rename.md) | ribbon |
| [tab.view.reopen](changes/registry-tab.view.reopen.md) | ribbon |
| [tab.view.reset\_cameras](changes/registry-tab.view.reset_cameras.md) | ribbon |
| [tab.window.clean](changes/registry-tab.window.clean.md) | ribbon |
| [tab.window.close](changes/registry-tab.window.close.md) | ribbon |
| [tab.window.focus](changes/registry-tab.window.focus.md) | ribbon |
| [tab.window.list](changes/registry-tab.window.list.md) | ribbon |
| [tab.window.move\_to\_display](changes/registry-tab.window.move_to_display.md) | ribbon |
| [tab.window.options](changes/registry-tab.window.options.md) | ribbon |
| [tab.window.rename](changes/registry-tab.window.rename.md) | ribbon |
| [tab.window.set\_options](changes/registry-tab.window.set_options.md) | ribbon |
| [timeline.add](changes/registry-timeline.add.md) | params, ribbon |
| [timeline.compute\_all](changes/registry-timeline.compute_all.md) | params, ribbon |
| [timeline.copy](changes/registry-timeline.copy.md) | ribbon |
| [timeline.delete](changes/registry-timeline.delete.md) | params, ribbon |
| [timeline.dependents](changes/registry-timeline.dependents.md) | ribbon |
| [timeline.edit](changes/registry-timeline.edit.md) | params, ribbon |
| [timeline.export\_script](changes/registry-timeline.export_script.md) | params, ribbon |
| [timeline.group](changes/registry-timeline.group.md) | params, ribbon |
| [timeline.inspect](changes/registry-timeline.inspect.md) | params, ribbon |
| [timeline.move\_many](changes/registry-timeline.move_many.md) | params, ribbon |
| [timeline.move\_to\_group](changes/registry-timeline.move_to_group.md) | params, ribbon |
| [timeline.paste](changes/registry-timeline.paste.md) | params, ribbon |
| [timeline.play](changes/registry-timeline.play.md) | ribbon |
| [timeline.redefine](changes/registry-timeline.redefine.md) | params, ribbon |
| [timeline.rename](changes/registry-timeline.rename.md) | ribbon |
| [timeline.rename\_group](changes/registry-timeline.rename_group.md) | ribbon |
| [timeline.reorder](changes/registry-timeline.reorder.md) | params, ribbon |
| [timeline.reorder\_many](changes/registry-timeline.reorder_many.md) | params, ribbon |
| [timeline.roll\_to](changes/registry-timeline.roll_to.md) | params, ribbon |
| [timeline.roll\_to\_end](changes/registry-timeline.roll_to_end.md) | ribbon |
| [timeline.roll\_to\_start](changes/registry-timeline.roll_to_start.md) | ribbon |
| [timeline.rollback](changes/registry-timeline.rollback.md) | params, ribbon |
| [timeline.step\_back](changes/registry-timeline.step_back.md) | ribbon |
| [timeline.step\_forward](changes/registry-timeline.step_forward.md) | ribbon |
| [timeline.suppress](changes/registry-timeline.suppress.md) | ribbon |
| [timeline.ungroup](changes/registry-timeline.ungroup.md) | ribbon |
| [ui.appBarCustomize](changes/registry-ui.appBarCustomize.md) | ribbon |
| [ui.appBarReset](changes/registry-ui.appBarReset.md) | ribbon |
| [ui.assistant](changes/registry-ui.assistant.md) | ribbon |
| [ui.dialog\_ok](changes/registry-ui.dialog_ok.md) | ribbon |
| [ui.palette](changes/registry-ui.palette.md) | ribbon |
| [ui.toggle\_visibility](changes/registry-ui.toggle_visibility.md) | ribbon |
| [view.ambient\_occlusion](changes/registry-view.ambient_occlusion.md) | ribbon |
| [view.angle\_readout](changes/registry-view.angle_readout.md) | ribbon |
| [view.apply](changes/registry-view.apply.md) | params, ribbon |
| [view.back](changes/registry-view.back.md) | icon, ribbon |
| [view.bottom](changes/registry-view.bottom.md) | icon, ribbon |
| [view.browser](changes/registry-view.browser.md) | ribbon |
| [view.delete](changes/registry-view.delete.md) | ribbon |
| [view.fit](changes/registry-view.fit.md) | ribbon |
| [view.frame](changes/registry-view.frame.md) | ribbon |
| [view.front](changes/registry-view.front.md) | icon, ribbon |
| [view.graphics\_preset](changes/registry-view.graphics_preset.md) | params, ribbon |
| [view.grid](changes/registry-view.grid.md) | ribbon |
| [view.ground\_shadow](changes/registry-view.ground_shadow.md) | ribbon |
| [view.history\_layout](changes/registry-view.history_layout.md) | ribbon |
| [view.home](changes/registry-view.home.md) | ribbon |
| [view.isolate\_others](changes/registry-view.isolate_others.md) | ribbon |
| [view.isometric](changes/registry-view.isometric.md) | icon, ribbon |
| [view.layout](changes/registry-view.layout.md) | ribbon |
| [view.left](changes/registry-view.left.md) | icon, ribbon |
| [view.list](changes/registry-view.list.md) | params, ribbon |
| [view.navigate](changes/registry-view.navigate.md) | params, ribbon |
| [view.navigation\_bar](changes/registry-view.navigation_bar.md) | ribbon |
| [view.navigator](changes/registry-view.navigator.md) | ribbon |
| [view.next\_tab](changes/registry-view.next_tab.md) | ribbon |
| [view.normal\_to](changes/registry-view.normal_to.md) | disabled\_reason, params, ribbon |
| [view.orbit\_mode](changes/registry-view.orbit_mode.md) | ribbon |
| [view.origin\_axes\_across\_view](changes/registry-view.origin_axes_across_view.md) | ribbon |
| [view.pan\_mode](changes/registry-view.pan_mode.md) | ribbon |
| [view.parts\_library](changes/registry-view.parts_library.md) | ribbon |
| [view.perspective](changes/registry-view.perspective.md) | ribbon |
| [view.pick](changes/registry-view.pick.md) | params, ribbon |
| [view.plane\_size](changes/registry-view.plane_size.md) | ribbon |
| [view.previous\_tab](changes/registry-view.previous_tab.md) | ribbon |
| [view.rename](changes/registry-view.rename.md) | params, ribbon |
| [view.render\_browser](changes/registry-view.render_browser.md) | ribbon |
| [view.render\_dock](changes/registry-view.render_dock.md) | ribbon |
| [view.render\_focus](changes/registry-view.render_focus.md) | ribbon |
| [view.render\_frame](changes/registry-view.render_frame.md) | ribbon |
| [view.render\_inspector](changes/registry-view.render_inspector.md) | ribbon |
| [view.render\_live](changes/registry-view.render_live.md) | ribbon |
| [view.render\_select](changes/registry-view.render_select.md) | ribbon |
| [view.render\_stage](changes/registry-view.render_stage.md) | ribbon |
| [view.reset\_home](changes/registry-view.reset_home.md) | ribbon |
| [view.review](changes/registry-view.review.md) | ribbon |
| [view.ribbon\_tabs\_only](changes/registry-view.ribbon_tabs_only.md) | ribbon |
| [view.right](changes/registry-view.right.md) | icon, ribbon |
| [view.save](changes/registry-view.save.md) | params, ribbon |
| [view.scale\_bar](changes/registry-view.scale_bar.md) | ribbon |
| [view.set\_compass](changes/registry-view.set_compass.md) | ribbon |
| [view.set\_home](changes/registry-view.set_home.md) | ribbon |
| [view.shots\_strip](changes/registry-view.shots_strip.md) | ribbon |
| [view.spin](changes/registry-view.spin.md) | ribbon |
| [view.status\_details](changes/registry-view.status_details.md) | ribbon |
| [view.status\_items](changes/registry-view.status_items.md) | ribbon |
| [view.timeline](changes/registry-view.timeline.md) | ribbon |
| [view.tool](changes/registry-view.tool.md) | ribbon |
| [view.tool.zoom](changes/registry-view.tool.zoom.md) | ribbon |
| [view.toolbar\_reset\_all](changes/registry-view.toolbar_reset_all.md) | ribbon |
| [view.top](changes/registry-view.top.md) | icon, ribbon |
| [view.visual\_style](changes/registry-view.visual_style.md) | ribbon |
| [view.zoom\_mode](changes/registry-view.zoom_mode.md) | ribbon |
| [weld.create](changes/registry-weld.create.md) | params, ribbon |
| [weld.delete](changes/registry-weld.delete.md) | params, ribbon |
| [weld.execution\_class](changes/registry-weld.execution_class.md) | ribbon |
| [weld.export](changes/registry-weld.export.md) | params, ribbon |
| [weld.import\_points](changes/registry-weld.import_points.md) | ribbon |
| [weld.size\_up\_to](changes/registry-weld.size_up_to.md) | ribbon |
| [weld.status](changes/registry-weld.status.md) | params, ribbon |
| [weld.symbol.place](changes/registry-weld.symbol.place.md) | ribbon |
| [window.options.use\_as\_default](changes/registry-window.options.use_as_default.md) | ribbon |

[Exact typed schema JSON diff](../../../solidcraft/0.73.0/schema-changes-from-0.61.0.json)

## Typed schema changes from 0.61.0

103 added · 0 removed · 463 changed · 681 unchanged.

### Typed schema: added (103)

| Command | Change summary |
| --- | --- |
| [assembly.drag\_scope](changes/schema-assembly.drag_scope.md) | New native record |
| [assembly.intended\_contact.add](changes/schema-assembly.intended_contact.add.md) | New native record |
| [assembly.intended\_contact.list](changes/schema-assembly.intended_contact.list.md) | New native record |
| [assembly.intended\_contact.remove](changes/schema-assembly.intended_contact.remove.md) | New native record |
| [body.mass](changes/schema-body.mass.md) | New native record |
| [browser.expand\_visible](changes/schema-browser.expand_visible.md) | New native record |
| [browser.show\_all](changes/schema-browser.show_all.md) | New native record |
| [browser.swap\_visibility](changes/schema-browser.swap_visibility.md) | New native record |
| [config.rebuild\_all](changes/schema-config.rebuild_all.md) | New native record |
| [design\_notes.clear](changes/schema-design_notes.clear.md) | New native record |
| [design\_notes.list](changes/schema-design_notes.list.md) | New native record |
| [design\_notes.record](changes/schema-design_notes.record.md) | New native record |
| [drawing.center\_circle.add](changes/schema-drawing.center_circle.add.md) | New native record |
| [drawing.center\_circle.edit](changes/schema-drawing.center_circle.edit.md) | New native record |
| [drawing.center\_circle.inspect](changes/schema-drawing.center_circle.inspect.md) | New native record |
| [drawing.center\_circle.remove](changes/schema-drawing.center_circle.remove.md) | New native record |
| [drawing.center\_marks.from\_holes](changes/schema-drawing.center_marks.from_holes.md) | New native record |
| [drawing.centre\_line](changes/schema-drawing.centre_line.md) | New native record |
| [drawing.dimension.attach](changes/schema-drawing.dimension.attach.md) | New native record |
| [drawing.dimension.snaps](changes/schema-drawing.dimension.snaps.md) | New native record |
| [drawing.dimension\_spacing.set](changes/schema-drawing.dimension_spacing.set.md) | New native record |
| [drawing.manual\_weld.add](changes/schema-drawing.manual_weld.add.md) | New native record |
| [drawing.manual\_weld.edit](changes/schema-drawing.manual_weld.edit.md) | New native record |
| [drawing.manual\_weld.inspect](changes/schema-drawing.manual_weld.inspect.md) | New native record |
| [drawing.manual\_weld.remove](changes/schema-drawing.manual_weld.remove.md) | New native record |
| [engine.script\_types](changes/schema-engine.script_types.md) | New native record |
| [file.export\_face\_dxf](changes/schema-file.export_face_dxf.md) | New native record |
| [form.edit\_face](changes/schema-form.edit_face.md) | New native record |
| [form.edit\_face.move](changes/schema-form.edit_face.move.md) | New native record |
| [form.extrude](changes/schema-form.extrude.md) | New native record |
| [form.prototype.detach\_surface](changes/schema-form.prototype.detach_surface.md) | New native record |
| [form.prototype.freeze](changes/schema-form.prototype.freeze.md) | New native record |
| [form.prototype.isolate](changes/schema-form.prototype.isolate.md) | New native record |
| [form.prototype.make\_circular](changes/schema-form.prototype.make_circular.md) | New native record |
| [form.prototype.pull](changes/schema-form.prototype.pull.md) | New native record |
| [form.prototype.smooth](changes/schema-form.prototype.smooth.md) | New native record |
| [frame.end\_plate.split](changes/schema-frame.end_plate.split.md) | New native record |
| [frame.joint\_plate](changes/schema-frame.joint_plate.md) | New native record |
| [frame.joint\_plate.check](changes/schema-frame.joint_plate.check.md) | New native record |
| [inspect.distance\_to\_body](changes/schema-inspect.distance_to_body.md) | New native record |
| [inspect.section.measure](changes/schema-inspect.section.measure.md) | New native record |
| [inspect.terminals](changes/schema-inspect.terminals.md) | New native record |
| [library.create](changes/schema-library.create.md) | New native record |
| [library.entry.add](changes/schema-library.entry.add.md) | New native record |
| [library.entry.copy](changes/schema-library.entry.copy.md) | New native record |
| [library.entry.edit](changes/schema-library.entry.edit.md) | New native record |
| [library.entry.favorite](changes/schema-library.entry.favorite.md) | New native record |
| [library.entry.list](changes/schema-library.entry.list.md) | New native record |
| [library.entry.picks](changes/schema-library.entry.picks.md) | New native record |
| [library.entry.remove](changes/schema-library.entry.remove.md) | New native record |
| [library.entry.status](changes/schema-library.entry.status.md) | New native record |
| [library.entry.update](changes/schema-library.entry.update.md) | New native record |
| [library.places.add](changes/schema-library.places.add.md) | New native record |
| [library.places.list](changes/schema-library.places.list.md) | New native record |
| [library.places.refresh](changes/schema-library.places.refresh.md) | New native record |
| [library.places.remove](changes/schema-library.places.remove.md) | New native record |
| [library.places.set](changes/schema-library.places.set.md) | New native record |
| [model.select](changes/schema-model.select.md) | New native record |
| [parameters.group.assign](changes/schema-parameters.group.assign.md) | New native record |
| [parameters.group.create](changes/schema-parameters.group.create.md) | New native record |
| [parameters.group.delete](changes/schema-parameters.group.delete.md) | New native record |
| [parameters.group.rename](changes/schema-parameters.group.rename.md) | New native record |
| [parts.hole\_size](changes/schema-parts.hole_size.md) | New native record |
| [plugin.last\_failure](changes/schema-plugin.last_failure.md) | New native record |
| [select.dimensions\_on\_click](changes/schema-select.dimensions_on_click.md) | New native record |
| [sketch.helix](changes/schema-sketch.helix.md) | New native record |
| [solid.convert\_blend](changes/schema-solid.convert_blend.md) | New native record |
| [solid.living\_hinge](changes/schema-solid.living_hinge.md) | New native record |
| [solid.parting\_draft](changes/schema-solid.parting_draft.md) | New native record |
| [solid.solid\_sweep](changes/schema-solid.solid_sweep.md) | New native record |
| [surface.edit\_face](changes/schema-surface.edit_face.md) | New native record |
| [surface.from\_net](changes/schema-surface.from_net.md) | New native record |
| [surface.inset](changes/schema-surface.inset.md) | New native record |
| [surface.rebuild](changes/schema-surface.rebuild.md) | New native record |
| [surface.tspline](changes/schema-surface.tspline.md) | New native record |
| [surface.tspline.attach](changes/schema-surface.tspline.attach.md) | New native record |
| [surface.tspline.band](changes/schema-surface.tspline.band.md) | New native record |
| [surface.tspline.continue](changes/schema-surface.tspline.continue.md) | New native record |
| [surface.tspline.detach](changes/schema-surface.tspline.detach.md) | New native record |
| [surface.tspline.edge\_order](changes/schema-surface.tspline.edge_order.md) | New native record |
| [surface.tspline.fill](changes/schema-surface.tspline.fill.md) | New native record |
| [surface.tspline.join](changes/schema-surface.tspline.join.md) | New native record |
| [surface.tspline.mark](changes/schema-surface.tspline.mark.md) | New native record |
| [surface.tspline.merge](changes/schema-surface.tspline.merge.md) | New native record |
| [surface.tspline.move\_points](changes/schema-surface.tspline.move_points.md) | New native record |
| [surface.tspline.net](changes/schema-surface.tspline.net.md) | New native record |
| [surface.tspline.replace](changes/schema-surface.tspline.replace.md) | New native record |
| [surface.tspline.split](changes/schema-surface.tspline.split.md) | New native record |
| [surface.tspline.weight](changes/schema-surface.tspline.weight.md) | New native record |
| [surface.tspline.weight\_range](changes/schema-surface.tspline.weight_range.md) | New native record |
| [timeline.use\_rebuilt](changes/schema-timeline.use_rebuilt.md) | New native record |
| [view.level](changes/schema-view.level.md) | New native record |
| [view.quick\_measure](changes/schema-view.quick_measure.md) | New native record |
| [view.wireframe](changes/schema-view.wireframe.md) | New native record |
| [weld.copy](changes/schema-weld.copy.md) | New native record |
| [weld.edit](changes/schema-weld.edit.md) | New native record |
| [weld.sequence](changes/schema-weld.sequence.md) | New native record |
| [weld.standard](changes/schema-weld.standard.md) | New native record |
| [weld.suppress](changes/schema-weld.suppress.md) | New native record |
| [weld.symbol.delete](changes/schema-weld.symbol.delete.md) | New native record |
| [weld.symbol.look](changes/schema-weld.symbol.look.md) | New native record |
| [weld.symbol.visibility](changes/schema-weld.symbol.visibility.md) | New native record |
| [weld.to\_bodies](changes/schema-weld.to_bodies.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (463)

| Command | Change summary |
| --- | --- |
| [annotation.choices](changes/schema-annotation.choices.md) | input: modified (3 paths) |
| [annotation.datum.add](changes/schema-annotation.datum.add.md) | output: modified (1 paths) |
| [annotation.datum.inspect](changes/schema-annotation.datum.inspect.md) | output: modified (1 paths) |
| [annotation.frame.add](changes/schema-annotation.frame.add.md) | output: modified (1 paths) |
| [annotation.frame.inspect](changes/schema-annotation.frame.inspect.md) | output: modified (1 paths) |
| [annotation.list](changes/schema-annotation.list.md) | output: modified (1 paths) |
| [appearance.assign](changes/schema-appearance.assign.md) | input: modified (1 paths), output: modified (1 paths) |
| [appearance.paste](changes/schema-appearance.paste.md) | output: modified (1 paths) |
| [assembly.bom](changes/schema-assembly.bom.md) | input: modified (1 paths), output: modified (1 paths) |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | input: modified (2 paths), output: modified (1 paths) |
| [assembly.constraint.edit](changes/schema-assembly.constraint.edit.md) | input: modified (1 paths), output: modified (2 paths) |
| [bend\_note.list](changes/schema-bend_note.list.md) | output: modified (1 paths) |
| [body.print\_face](changes/schema-body.print_face.md) | output: modified (2 paths) |
| [body.repair](changes/schema-body.repair.md) | output: modified (1 paths) |
| [browser.collapse\_all](changes/schema-browser.collapse_all.md) | input: modified (1 paths), output: modified (3 paths) |
| [browser.expand\_all](changes/schema-browser.expand_all.md) | input: modified (1 paths), output: modified (3 paths) |
| [browser.find](changes/schema-browser.find.md) | output: modified (2 paths) |
| [browser.group](changes/schema-browser.group.md) | input: modified (3 paths) |
| [browser.isolate](changes/schema-browser.isolate.md) | output: modified (7 paths) |
| [browser.move](changes/schema-browser.move.md) | input: modified (2 paths) |
| [browser.order](changes/schema-browser.order.md) | input: modified (2 paths) |
| [browser.toggle\_planes](changes/schema-browser.toggle_planes.md) | output: modified (7 paths) |
| [browser.toggle\_reference](changes/schema-browser.toggle_reference.md) | output: modified (7 paths) |
| [browser.unisolate](changes/schema-browser.unisolate.md) | output: modified (7 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | input: modified (15 paths), output: modified (7 paths) |
| [canvas.edit](changes/schema-canvas.edit.md) | input: modified (2 paths) |
| [component.break\_link](changes/schema-component.break_link.md) | output: modified (1 paths) |
| [component.delete](changes/schema-component.delete.md) | input: modified (1 paths), output: modified (2 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (1 paths), output: modified (1 paths) |
| [component.relink](changes/schema-component.relink.md) | output: modified (4 paths) |
| [component.update\_links](changes/schema-component.update_links.md) | input: modified (1 paths) |
| [config.activate](changes/schema-config.activate.md) | input: modified (5 paths), output: modified (11 paths) |
| [config.column](changes/schema-config.column.md) | input: modified (4 paths), output: modified (4 paths) |
| [config.configure](changes/schema-config.configure.md) | input: modified (3 paths), output: modified (4 paths) |
| [config.preview](changes/schema-config.preview.md) | input: modified (2 paths), output: modified (4 paths) |
| [config.row](changes/schema-config.row.md) | input: modified (3 paths), output: modified (4 paths) |
| [config.rule](changes/schema-config.rule.md) | output: modified (4 paths) |
| [config.rules](changes/schema-config.rules.md) | output: modified (4 paths) |
| [config.table](changes/schema-config.table.md) | input: modified (4 paths), output: modified (12 paths) |
| [config.update\_from\_design](changes/schema-config.update_from_design.md) | output: modified (4 paths) |
| [construct.axis](changes/schema-construct.axis.md) | output: modified (5 paths) |
| [construct.axis.edge](changes/schema-construct.axis.edge.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.axis.normal\_to\_face](changes/schema-construct.axis.normal_to_face.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.axis.through\_cylinder](changes/schema-construct.axis.through_cylinder.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.axis.two\_planes](changes/schema-construct.axis.two_planes.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.axis.two\_points](changes/schema-construct.axis.two_points.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane](changes/schema-construct.plane.md) | output: modified (5 paths) |
| [construct.plane.along\_path](changes/schema-construct.plane.along_path.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (6 paths), output: modified (5 paths) |
| [construct.plane.axis\_point](changes/schema-construct.plane.axis_point.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane.offset](changes/schema-construct.plane.offset.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane.perpendicular](changes/schema-construct.plane.perpendicular.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane.square\_to\_line](changes/schema-construct.plane.square_to_line.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | input: modified (3 paths), output: modified (5 paths) |
| [construct.plane.three\_points](changes/schema-construct.plane.three_points.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.plane.two\_edges](changes/schema-construct.plane.two_edges.md) | input: modified (1 paths), output: modified (5 paths) |
| [construct.point](changes/schema-construct.point.md) | output: modified (5 paths) |
| [construct.point.along\_path](changes/schema-construct.point.along_path.md) | output: modified (5 paths) |
| [construct.point.average](changes/schema-construct.point.average.md) | output: modified (5 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | output: modified (5 paths) |
| [construct.point.edge\_plane](changes/schema-construct.point.edge_plane.md) | input: modified (2 paths), output: modified (5 paths) |
| [construct.point.three\_planes](changes/schema-construct.point.three_planes.md) | output: modified (5 paths) |
| [construct.point.two\_edges](changes/schema-construct.point.two_edges.md) | output: modified (5 paths) |
| [construct.point.vertex](changes/schema-construct.point.vertex.md) | output: modified (5 paths) |
| [contact.check](changes/schema-contact.check.md) | output: modified (3 paths) |
| [diagnostics.validation](changes/schema-diagnostics.validation.md) | output: modified (2 paths) |
| [doc.info](changes/schema-doc.info.md) | output: modified (2 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (11 paths), output: modified (14 paths) |
| [document.activate](changes/schema-document.activate.md) | output: modified (2 paths) |
| [document.close](changes/schema-document.close.md) | input: modified (2 paths) |
| [document.inspect](changes/schema-document.inspect.md) | input: modified (3 paths), output: modified (17 paths) |
| [document.list](changes/schema-document.list.md) | output: modified (1 paths) |
| [drawing.auto\_center\_mark.exclude](changes/schema-drawing.auto_center_mark.exclude.md) | input: modified (8 paths) |
| [drawing.auto\_center\_mark.include](changes/schema-drawing.auto_center_mark.include.md) | input: modified (6 paths) |
| [drawing.auto\_center\_mark.inspect](changes/schema-drawing.auto_center_mark.inspect.md) | input: modified (3 paths) |
| [drawing.auto\_center\_mark.set](changes/schema-drawing.auto_center_mark.set.md) | input: modified (3 paths) |
| [drawing.balloon.add](changes/schema-drawing.balloon.add.md) | input: modified (3 paths) |
| [drawing.balloon.edit](changes/schema-drawing.balloon.edit.md) | input: modified (1 paths) |
| [drawing.center\_line.add](changes/schema-drawing.center_line.add.md) | input: modified (4 paths) |
| [drawing.center\_line.edit](changes/schema-drawing.center_line.edit.md) | input: modified (2 paths) |
| [drawing.center\_mark.add](changes/schema-drawing.center_mark.add.md) | input: modified (3 paths) |
| [drawing.center\_mark.edit](changes/schema-drawing.center_mark.edit.md) | input: modified (2 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (2 paths) |
| [drawing.create](changes/schema-drawing.create.md) | input: modified (3 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (19 paths), output: modified (6 paths) |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | input: modified (11 paths) |
| [drawing.dimension.from\_model](changes/schema-drawing.dimension.from_model.md) | input: modified (3 paths) |
| [drawing.dimension.inspect](changes/schema-drawing.dimension.inspect.md) | output: modified (6 paths) |
| [drawing.dimension.repair](changes/schema-drawing.dimension.repair.md) | input: modified (1 paths), output: modified (6 paths) |
| [drawing.export](changes/schema-drawing.export.md) | input: modified (4 paths), output: modified (3 paths) |
| [drawing.gdt.choices](changes/schema-drawing.gdt.choices.md) | input: modified (2 paths) |
| [drawing.gdt.datum.add](changes/schema-drawing.gdt.datum.add.md) | input: modified (4 paths) |
| [drawing.gdt.datum.edit](changes/schema-drawing.gdt.datum.edit.md) | input: modified (1 paths) |
| [drawing.gdt.frame.add](changes/schema-drawing.gdt.frame.add.md) | input: modified (4 paths), output: modified (1 paths) |
| [drawing.gdt.frame.edit](changes/schema-drawing.gdt.frame.edit.md) | input: modified (1 paths) |
| [drawing.gdt.frame.inspect](changes/schema-drawing.gdt.frame.inspect.md) | output: modified (1 paths) |
| [drawing.hardware\_callout.add](changes/schema-drawing.hardware_callout.add.md) | input: modified (4 paths), output: modified (2 paths) |
| [drawing.hole\_callout](changes/schema-drawing.hole_callout.md) | input: modified (2 paths) |
| [drawing.note.add](changes/schema-drawing.note.add.md) | input: modified (5 paths), output: modified (2 paths) |
| [drawing.note.edit](changes/schema-drawing.note.edit.md) | input: modified (2 paths) |
| [drawing.note.inspect](changes/schema-drawing.note.inspect.md) | output: modified (2 paths) |
| [drawing.object.move](changes/schema-drawing.object.move.md) | output: modified (1 paths) |
| [drawing.open](changes/schema-drawing.open.md) | input: introduced (1 paths) |
| [drawing.parts\_list.renumber](changes/schema-drawing.parts_list.renumber.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [drawing.print](changes/schema-drawing.print.md) | input: modified (3 paths), output: modified (3 paths) |
| [drawing.revision](changes/schema-drawing.revision.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [drawing.revision\_table](changes/schema-drawing.revision_table.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [drawing.scene](changes/schema-drawing.scene.md) | output: modified (3 paths) |
| [drawing.scene.line](changes/schema-drawing.scene.line.md) | input: modified (1 paths), output: modified (2 paths) |
| [drawing.set](changes/schema-drawing.set.md) | input: modified (3 paths) |
| [drawing.sheet.add](changes/schema-drawing.sheet.add.md) | input: modified (4 paths), output: modified (2 paths) |
| [drawing.sheet.delete](changes/schema-drawing.sheet.delete.md) | output: modified (2 paths) |
| [drawing.sheet.reorder](changes/schema-drawing.sheet.reorder.md) | output: modified (2 paths) |
| [drawing.sheet.set](changes/schema-drawing.sheet.set.md) | input: modified (7 paths), output: modified (2 paths) |
| [drawing.symbol.place](changes/schema-drawing.symbol.place.md) | input: modified (4 paths) |
| [drawing.table.add](changes/schema-drawing.table.add.md) | output: modified (1 paths) |
| [drawing.table.edit](changes/schema-drawing.table.edit.md) | output: modified (1 paths) |
| [drawing.view.auxiliary](changes/schema-drawing.view.auxiliary.md) | input: modified (3 paths), output: modified (1 paths) |
| [drawing.view.base](changes/schema-drawing.view.base.md) | input: modified (2 paths), output: modified (1 paths) |
| [drawing.view.break](changes/schema-drawing.view.break.md) | input: modified (3 paths) |
| [drawing.view.copy\_to\_sheet](changes/schema-drawing.view.copy_to_sheet.md) | input: modified (3 paths) |
| [drawing.view.detail](changes/schema-drawing.view.detail.md) | input: modified (3 paths), output: modified (1 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (15 paths) |
| [drawing.view.flat](changes/schema-drawing.view.flat.md) | input: modified (6 paths), output: modified (1 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | input: modified (3 paths), output: modified (3 paths) |
| [drawing.view.move](changes/schema-drawing.view.move.md) | input: modified (3 paths) |
| [drawing.view.move\_to\_sheet](changes/schema-drawing.view.move_to_sheet.md) | input: modified (3 paths) |
| [drawing.view.projected](changes/schema-drawing.view.projected.md) | input: modified (3 paths), output: modified (1 paths) |
| [drawing.view.projection\_for](changes/schema-drawing.view.projection_for.md) | input: modified (3 paths) |
| [drawing.view.section](changes/schema-drawing.view.section.md) | input: modified (7 paths), output: modified (1 paths) |
| [edit.checkpoint](changes/schema-edit.checkpoint.md) | input: modified (2 paths) |
| [edit.restore\_checkpoint](changes/schema-edit.restore_checkpoint.md) | input: modified (1 paths) |
| [engine.commands](changes/schema-engine.commands.md) | input: modified (1 paths), output: modified (6 paths) |
| [explode.list](changes/schema-explode.list.md) | output: modified (2 paths) |
| [face.delete](changes/schema-face.delete.md) | input: modified (2 paths), output: modified (5 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (15 paths), output: modified (7 paths) |
| [file.export\_3mf](changes/schema-file.export_3mf.md) | input: modified (4 paths), output: modified (3 paths) |
| [file.export\_mjcf](changes/schema-file.export_mjcf.md) | input: modified (1 paths), output: modified (1 paths) |
| [file.export\_obj](changes/schema-file.export_obj.md) | input: modified (4 paths), output: modified (3 paths) |
| [file.export\_sdf](changes/schema-file.export_sdf.md) | input: modified (4 paths), output: modified (1 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (9 paths), output: modified (3 paths) |
| [file.export\_stl](changes/schema-file.export_stl.md) | input: modified (4 paths), output: modified (3 paths) |
| [file.export\_urdf](changes/schema-file.export_urdf.md) | output: modified (1 paths) |
| [file.export\_urdf\_options](changes/schema-file.export_urdf_options.md) | output: modified (1 paths) |
| [file.export\_view\_dxf](changes/schema-file.export_view_dxf.md) | input: modified (1 paths) |
| [file.insert\_gerber](changes/schema-file.insert_gerber.md) | input: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (3 paths), output: modified (3 paths) |
| [file.revert\_saved](changes/schema-file.revert_saved.md) | output: modified (10 paths) |
| [file.save](changes/schema-file.save.md) | input: modified (1 paths), output: modified (6 paths) |
| [file.save\_all](changes/schema-file.save_all.md) | output: modified (6 paths) |
| [file.save\_as](changes/schema-file.save_as.md) | input: modified (1 paths), output: modified (6 paths) |
| [file.save\_mesh](changes/schema-file.save_mesh.md) | input: modified (3 paths), output: modified (1 paths) |
| [file.stl\_to\_step](changes/schema-file.stl_to_step.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [form.edit](changes/schema-form.edit.md) | output: modified (20 paths) |
| [form.pipe](changes/schema-form.pipe.md) | output: modified (20 paths) |
| [form.prototype.close](changes/schema-form.prototype.close.md) | output: modified (20 paths) |
| [form.prototype.create](changes/schema-form.prototype.create.md) | input: modified (2 paths), output: modified (20 paths) |
| [form.prototype.extrude\_drag](changes/schema-form.prototype.extrude_drag.md) | output: modified (20 paths) |
| [form.prototype.finish\_options](changes/schema-form.prototype.finish_options.md) | input: modified (2 paths), output: modified (2 paths) |
| [form.prototype.insert\_edge](changes/schema-form.prototype.insert_edge.md) | output: modified (20 paths) |
| [form.prototype.insert\_loop](changes/schema-form.prototype.insert_loop.md) | output: modified (20 paths) |
| [form.prototype.insert\_points](changes/schema-form.prototype.insert_points.md) | output: modified (20 paths) |
| [form.prototype.inspect](changes/schema-form.prototype.inspect.md) | output: modified (20 paths) |
| [form.prototype.make\_symmetric](changes/schema-form.prototype.make_symmetric.md) | output: modified (20 paths) |
| [form.prototype.match](changes/schema-form.prototype.match.md) | output: modified (20 paths) |
| [form.prototype.parameters](changes/schema-form.prototype.parameters.md) | output: modified (20 paths) |
| [form.prototype.project](changes/schema-form.prototype.project.md) | output: modified (20 paths) |
| [form.prototype.quality](changes/schema-form.prototype.quality.md) | output: modified (20 paths) |
| [form.prototype.redo](changes/schema-form.prototype.redo.md) | output: modified (20 paths) |
| [form.prototype.refine](changes/schema-form.prototype.refine.md) | output: modified (20 paths) |
| [form.prototype.set\_surface\_vertices](changes/schema-form.prototype.set_surface_vertices.md) | output: modified (20 paths) |
| [form.prototype.set\_vertices](changes/schema-form.prototype.set_vertices.md) | output: modified (20 paths) |
| [form.prototype.symmetry](changes/schema-form.prototype.symmetry.md) | output: modified (20 paths) |
| [form.prototype.tool.apply](changes/schema-form.prototype.tool.apply.md) | output: modified (20 paths) |
| [form.prototype.tool.begin](changes/schema-form.prototype.tool.begin.md) | output: modified (20 paths) |
| [form.prototype.tool.cancel](changes/schema-form.prototype.tool.cancel.md) | output: modified (20 paths) |
| [form.prototype.tool.preview](changes/schema-form.prototype.tool.preview.md) | input: modified (16 paths), output: modified (20 paths) |
| [form.prototype.topology](changes/schema-form.prototype.topology.md) | input: modified (3 paths), output: modified (20 paths) |
| [form.prototype.transform](changes/schema-form.prototype.transform.md) | output: modified (20 paths) |
| [form.prototype.undo](changes/schema-form.prototype.undo.md) | output: modified (20 paths) |
| [form.prototype.unweld](changes/schema-form.prototype.unweld.md) | output: modified (20 paths) |
| [form.prototype.weld](changes/schema-form.prototype.weld.md) | output: modified (20 paths) |
| [form.refined\_weld](changes/schema-form.refined_weld.md) | output: modified (5 paths) |
| [form.surface](changes/schema-form.surface.md) | output: modified (20 paths) |
| [frame.cope](changes/schema-frame.cope.md) | output: modified (5 paths) |
| [frame.end\_cap](changes/schema-frame.end_cap.md) | output: modified (5 paths) |
| [frame.end\_plate](changes/schema-frame.end_plate.md) | input: modified (2 paths), output: modified (5 paths) |
| [frame.end\_plate.inspect](changes/schema-frame.end_plate.inspect.md) | input: modified (1 paths), output: modified (9 paths) |
| [frame.gusset](changes/schema-frame.gusset.md) | output: modified (5 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (7 paths), output: modified (5 paths) |
| [frame.multi\_trim](changes/schema-frame.multi_trim.md) | input: modified (2 paths), output: modified (5 paths) |
| [frame.plate](changes/schema-frame.plate.md) | output: modified (5 paths) |
| [frame.remove\_member](changes/schema-frame.remove_member.md) | output: modified (5 paths) |
| [frame.rotate\_member](changes/schema-frame.rotate_member.md) | output: modified (5 paths) |
| [frame.trim](changes/schema-frame.trim.md) | output: modified (5 paths) |
| [gear.edit](changes/schema-gear.edit.md) | input: modified (10 paths) |
| [gear.insert](changes/schema-gear.insert.md) | input: modified (8 paths) |
| [generator.insert](changes/schema-generator.insert.md) | input: modified (3 paths) |
| [generator.list](changes/schema-generator.list.md) | output: modified (1 paths) |
| [inspect.accessibility](changes/schema-inspect.accessibility.md) | output: modified (2 paths) |
| [inspect.classify\_points](changes/schema-inspect.classify_points.md) | input: modified (1 paths), output: modified (1 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | output: modified (6 paths) |
| [inspect.compare](changes/schema-inspect.compare.md) | output: modified (1 paths) |
| [inspect.curvature\_comb](changes/schema-inspect.curvature_comb.md) | input: modified (1 paths), output: modified (1 paths) |
| [inspect.curvature\_map](changes/schema-inspect.curvature_map.md) | output: modified (2 paths) |
| [inspect.draft](changes/schema-inspect.draft.md) | output: modified (2 paths) |
| [inspect.environment\_map](changes/schema-inspect.environment_map.md) | output: modified (2 paths) |
| [inspect.face\_kernel\_info](changes/schema-inspect.face_kernel_info.md) | output: modified (1 paths) |
| [inspect.free\_occurrences](changes/schema-inspect.free_occurrences.md) | output: modified (2 paths) |
| [inspect.hole\_stacks](changes/schema-inspect.hole_stacks.md) | output: modified (3 paths) |
| [inspect.holes](changes/schema-inspect.holes.md) | input: modified (2 paths), output: modified (8 paths) |
| [inspect.interference](changes/schema-inspect.interference.md) | input: modified (11 paths), output: modified (14 paths) |
| [inspect.machinability](changes/schema-inspect.machinability.md) | output: modified (7 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | input: modified (3 paths), output: modified (8 paths) |
| [inspect.minimum\_radius](changes/schema-inspect.minimum_radius.md) | input: modified (1 paths), output: modified (4 paths) |
| [inspect.overhang](changes/schema-inspect.overhang.md) | output: modified (2 paths) |
| [inspect.sweep\_clearance](changes/schema-inspect.sweep_clearance.md) | input: modified (1 paths), output: modified (7 paths) |
| [inspect.thickness](changes/schema-inspect.thickness.md) | input: modified (5 paths), output: modified (17 paths) |
| [inspect.tolerance\_stack](changes/schema-inspect.tolerance_stack.md) | input: modified (13 paths), output: modified (3 paths) |
| [inspect.zebra](changes/schema-inspect.zebra.md) | input: modified (2 paths), output: modified (2 paths) |
| [joint.as\_built](changes/schema-joint.as_built.md) | input: modified (2 paths), output: modified (1 paths) |
| [joint.cam](changes/schema-joint.cam.md) | input: modified (1 paths) |
| [joint.create](changes/schema-joint.create.md) | input: modified (2 paths), output: modified (1 paths) |
| [joint.delete](changes/schema-joint.delete.md) | input: modified (1 paths) |
| [joint.drive](changes/schema-joint.drive.md) | input: modified (2 paths), output: modified (5 paths) |
| [joint.edit](changes/schema-joint.edit.md) | input: modified (2 paths), output: modified (2 paths) |
| [joint.find\_limits](changes/schema-joint.find_limits.md) | input: modified (9 paths), output: modified (3 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | input: modified (1 paths), output: modified (3 paths) |
| [joint.limits](changes/schema-joint.limits.md) | input: modified (1 paths) |
| [joint.list](changes/schema-joint.list.md) | input: modified (1 paths), output: modified (5 paths) |
| [joint.motion\_link](changes/schema-joint.motion_link.md) | input: modified (3 paths) |
| [joint.origin](changes/schema-joint.origin.md) | input: modified (4 paths), output: modified (1 paths) |
| [joint.reach](changes/schema-joint.reach.md) | input: modified (3 paths), output: modified (2 paths) |
| [joint.sweep](changes/schema-joint.sweep.md) | input: modified (9 paths), output: modified (5 paths) |
| [material.assign](changes/schema-material.assign.md) | input: modified (4 paths), output: modified (2 paths) |
| [material.create](changes/schema-material.create.md) | input: modified (3 paths), output: modified (4 paths) |
| [material.edit](changes/schema-material.edit.md) | input: modified (3 paths), output: modified (4 paths) |
| [material.inspect](changes/schema-material.inspect.md) | output: modified (4 paths) |
| [material.list](changes/schema-material.list.md) | output: modified (4 paths) |
| [material.properties.directional](changes/schema-material.properties.directional.md) | input: modified (1 paths), output: modified (4 paths) |
| [material.properties.validate](changes/schema-material.properties.validate.md) | input: modified (1 paths), output: modified (4 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | input: modified (1 paths), output: modified (5 paths) |
| [mesh.reduce](changes/schema-mesh.reduce.md) | output: modified (5 paths) |
| [model.control\_net](changes/schema-model.control_net.md) | input: modified (1 paths) |
| [motion.export](changes/schema-motion.export.md) | output: modified (3 paths) |
| [motion.export\_animation](changes/schema-motion.export_animation.md) | input: modified (2 paths) |
| [motion.interference](changes/schema-motion.interference.md) | input: modified (9 paths), output: modified (4 paths) |
| [motion.plot](changes/schema-motion.plot.md) | output: modified (2 paths) |
| [motion.trace](changes/schema-motion.trace.md) | output: modified (2 paths) |
| [motion.trace.keep](changes/schema-motion.trace.keep.md) | output: modified (2 paths) |
| [occurrence.align](changes/schema-occurrence.align.md) | input: modified (9 paths), output: modified (3 paths) |
| [occurrence.move](changes/schema-occurrence.move.md) | input: modified (6 paths), output: modified (3 paths) |
| [occurrence.properties](changes/schema-occurrence.properties.md) | input: modified (1 paths), output: modified (2 paths) |
| [parameters.add](changes/schema-parameters.add.md) | input: modified (1 paths) |
| [parameters.change](changes/schema-parameters.change.md) | output: modified (4 paths) |
| [parameters.complete](changes/schema-parameters.complete.md) | input: modified (2 paths), output: modified (2 paths) |
| [parameters.export](changes/schema-parameters.export.md) | input: modified (2 paths), output: modified (3 paths) |
| [parameters.import](changes/schema-parameters.import.md) | output: modified (1 paths) |
| [parameters.list](changes/schema-parameters.list.md) | input: modified (1 paths), output: modified (3 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (13 paths), output: modified (4 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (13 paths), output: modified (4 paths) |
| [parts.library](changes/schema-parts.library.md) | output: modified (2 paths) |
| [parts.resize](changes/schema-parts.resize.md) | input: modified (1 paths) |
| [plastic.boss](changes/schema-plastic.boss.md) | output: modified (5 paths) |
| [plastic.lip](changes/schema-plastic.lip.md) | output: modified (5 paths) |
| [plastic.rest](changes/schema-plastic.rest.md) | output: modified (5 paths) |
| [plastic.snap\_fit](changes/schema-plastic.snap_fit.md) | output: modified (5 paths) |
| [plugin.check](changes/schema-plugin.check.md) | output: modified (3 paths) |
| [plugin.grants](changes/schema-plugin.grants.md) | output: modified (1 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (6 paths) |
| [plugin.install](changes/schema-plugin.install.md) | output: modified (5 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (6 paths) |
| [render.camera.fit](changes/schema-render.camera.fit.md) | output: modified (1 paths) |
| [render.camera.get](changes/schema-render.camera.get.md) | output: modified (1 paths) |
| [render.camera.set](changes/schema-render.camera.set.md) | input: modified (1 paths), output: modified (1 paths) |
| [render.cancel](changes/schema-render.cancel.md) | output: modified (3 paths) |
| [render.library.appearance.apply](changes/schema-render.library.appearance.apply.md) | output: modified (1 paths) |
| [render.library.surface.unbind](changes/schema-render.library.surface.unbind.md) | input: modified (1 paths) |
| [render.result.regrade](changes/schema-render.result.regrade.md) | output: modified (3 paths) |
| [render.settings.apply](changes/schema-render.settings.apply.md) | output: modified (1 paths) |
| [render.stage.clear](changes/schema-render.stage.clear.md) | input: modified (1 paths) |
| [render.start](changes/schema-render.start.md) | output: modified (3 paths) |
| [render.status](changes/schema-render.status.md) | output: modified (3 paths) |
| [route.body](changes/schema-route.body.md) | input: modified (1 paths), output: modified (5 paths) |
| [route.check](changes/schema-route.check.md) | input: modified (10 paths), output: modified (15 paths) |
| [route.create](changes/schema-route.create.md) | input: modified (3 paths) |
| [route.edit](changes/schema-route.edit.md) | input: modified (3 paths) |
| [route.list](changes/schema-route.list.md) | output: modified (4 paths) |
| [scan.align](changes/schema-scan.align.md) | input: modified (1 paths) |
| [select.all](changes/schema-select.all.md) | input: modified (1 paths) |
| [select.set](changes/schema-select.set.md) | input: modified (1 paths) |
| [select.sharp\_edges](changes/schema-select.sharp_edges.md) | input: modified (2 paths), output: modified (4 paths) |
| [selection.delete](changes/schema-selection.delete.md) | input: modified (3 paths), output: modified (8 paths) |
| [selection.get](changes/schema-selection.get.md) | output: modified (6 paths) |
| [shaft\_spline.insert](changes/schema-shaft_spline.insert.md) | output: modified (5 paths) |
| [sheet.bead](changes/schema-sheet.bead.md) | output: modified (5 paths) |
| [sheet.convert](changes/schema-sheet.convert.md) | output: modified (5 paths) |
| [sheet.corner\_join](changes/schema-sheet.corner_join.md) | input: modified (1 paths), output: modified (5 paths) |
| [sheet.export\_dxf](changes/schema-sheet.export_dxf.md) | input: modified (3 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (8 paths), output: modified (5 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | output: modified (4 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | input: modified (2 paths), output: modified (5 paths) |
| [sheet.hardware](changes/schema-sheet.hardware.md) | output: modified (5 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | output: modified (5 paths) |
| [sheet.jog](changes/schema-sheet.jog.md) | output: modified (5 paths) |
| [sheet.path\_flange](changes/schema-sheet.path_flange.md) | output: modified (5 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | input: modified (2 paths), output: modified (5 paths) |
| [sheet.recognize](changes/schema-sheet.recognize.md) | output: modified (5 paths) |
| [sheet.refold](changes/schema-sheet.refold.md) | output: modified (5 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | input: modified (2 paths), output: modified (5 paths) |
| [sheet.unfold](changes/schema-sheet.unfold.md) | output: modified (5 paths) |
| [sketch.blend\_curve3d](changes/schema-sketch.blend_curve3d.md) | input: modified (3 paths) |
| [sketch.circle.center](changes/schema-sketch.circle.center.md) | input: modified (1 paths) |
| [sketch.constraint.collinear](changes/schema-sketch.constraint.collinear.md) | output: modified (1 paths) |
| [sketch.constraint.concentric](changes/schema-sketch.constraint.concentric.md) | output: modified (1 paths) |
| [sketch.constraint.horizontal](changes/schema-sketch.constraint.horizontal.md) | input: modified (3 paths), output: modified (3 paths) |
| [sketch.constraint.horizontal\_vertical](changes/schema-sketch.constraint.horizontal_vertical.md) | input: modified (4 paths), output: modified (3 paths) |
| [sketch.constraint.midpoint](changes/schema-sketch.constraint.midpoint.md) | output: modified (1 paths) |
| [sketch.constraint.parallel](changes/schema-sketch.constraint.parallel.md) | output: modified (1 paths) |
| [sketch.constraint.perpendicular](changes/schema-sketch.constraint.perpendicular.md) | input: modified (7 paths), output: modified (1 paths) |
| [sketch.constraint.pierce](changes/schema-sketch.constraint.pierce.md) | output: modified (1 paths) |
| [sketch.constraint.symmetry](changes/schema-sketch.constraint.symmetry.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.constraint.tangent](changes/schema-sketch.constraint.tangent.md) | input: modified (7 paths) |
| [sketch.constraint.vertical](changes/schema-sketch.constraint.vertical.md) | input: modified (3 paths), output: modified (3 paths) |
| [sketch.construction](changes/schema-sketch.construction.md) | output: modified (1 paths) |
| [sketch.delete](changes/schema-sketch.delete.md) | input: modified (1 paths) |
| [sketch.dimension](changes/schema-sketch.dimension.md) | input: modified (6 paths) |
| [sketch.dimension\_tolerance](changes/schema-sketch.dimension_tolerance.md) | input: modified (2 paths) |
| [sketch.drag](changes/schema-sketch.drag.md) | input: modified (1 paths) |
| [sketch.drawing\_bounds](changes/schema-sketch.drawing_bounds.md) | output: modified (1 paths) |
| [sketch.edit\_text](changes/schema-sketch.edit_text.md) | input: modified (6 paths), output: modified (4 paths) |
| [sketch.ellipse](changes/schema-sketch.ellipse.md) | input: modified (2 paths) |
| [sketch.equation\_curve](changes/schema-sketch.equation_curve.md) | input: modified (2 paths) |
| [sketch.export\_dxf](changes/schema-sketch.export_dxf.md) | output: modified (1 paths) |
| [sketch.export\_svg](changes/schema-sketch.export_svg.md) | output: modified (1 paths) |
| [sketch.fillet](changes/schema-sketch.fillet.md) | input: modified (2 paths), output: modified (4 paths) |
| [sketch.group.close](changes/schema-sketch.group.close.md) | output: modified (1 paths) |
| [sketch.group.make](changes/schema-sketch.group.make.md) | input: modified (1 paths) |
| [sketch.include\_3d](changes/schema-sketch.include_3d.md) | output: modified (1 paths) |
| [sketch.insert\_dxf](changes/schema-sketch.insert_dxf.md) | input: modified (6 paths), output: modified (2 paths) |
| [sketch.insert\_svg](changes/schema-sketch.insert_svg.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.intersect](changes/schema-sketch.intersect.md) | output: modified (1 paths) |
| [sketch.move](changes/schema-sketch.move.md) | input: modified (6 paths), output: modified (2 paths) |
| [sketch.offset](changes/schema-sketch.offset.md) | input: modified (1 paths) |
| [sketch.pattern.circular](changes/schema-sketch.pattern.circular.md) | input: modified (1 paths) |
| [sketch.point](changes/schema-sketch.point.md) | input: modified (1 paths) |
| [sketch.polygon.circumscribed](changes/schema-sketch.polygon.circumscribed.md) | input: modified (1 paths) |
| [sketch.polygon.inscribed](changes/schema-sketch.polygon.inscribed.md) | input: modified (1 paths) |
| [sketch.project](changes/schema-sketch.project.md) | output: modified (1 paths) |
| [sketch.project\_to\_surface](changes/schema-sketch.project_to_surface.md) | input: modified (1 paths), output: modified (5 paths) |
| [sketch.spline.control\_knots](changes/schema-sketch.spline.control_knots.md) | input: modified (2 paths) |
| [sketch.text](changes/schema-sketch.text.md) | input: modified (3 paths), output: modified (3 paths) |
| [solid.align](changes/schema-solid.align.md) | input: modified (10 paths), output: modified (5 paths) |
| [solid.boundary\_fill](changes/schema-solid.boundary_fill.md) | input: modified (4 paths), output: modified (5 paths) |
| [solid.bounding\_solid](changes/schema-solid.bounding_solid.md) | input: modified (2 paths), output: modified (5 paths) |
| [solid.box](changes/schema-solid.box.md) | input: modified (2 paths), output: modified (5 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | input: modified (4 paths), output: modified (5 paths) |
| [solid.chamfer](changes/schema-solid.chamfer.md) | input: modified (6 paths), output: modified (5 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (4 paths), output: modified (5 paths) |
| [solid.combine](changes/schema-solid.combine.md) | input: modified (5 paths), output: modified (5 paths) |
| [solid.cone](changes/schema-solid.cone.md) | input: modified (4 paths), output: modified (5 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | input: modified (2 paths), output: modified (5 paths) |
| [solid.dogbone](changes/schema-solid.dogbone.md) | input: modified (5 paths), output: modified (5 paths) |
| [solid.dome](changes/schema-solid.dome.md) | output: modified (5 paths) |
| [solid.draft](changes/schema-solid.draft.md) | input: modified (7 paths), output: modified (5 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | input: modified (4 paths), output: modified (5 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (10 paths), output: modified (5 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (18 paths), output: modified (9 paths) |
| [solid.finger\_joint](changes/schema-solid.finger_joint.md) | output: modified (5 paths) |
| [solid.hole](changes/schema-solid.hole.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.loft](changes/schema-solid.loft.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | output: modified (5 paths) |
| [solid.move](changes/schema-solid.move.md) | input: modified (3 paths), output: modified (6 paths) |
| [solid.offset\_face](changes/schema-solid.offset_face.md) | input: modified (2 paths), output: modified (5 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (11 paths), output: modified (3 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: modified (5 paths), output: modified (3 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: modified (10 paths), output: modified (3 paths) |
| [solid.pipe](changes/schema-solid.pipe.md) | input: modified (2 paths), output: modified (5 paths) |
| [solid.press\_pull](changes/schema-solid.press_pull.md) | input: modified (2 paths), output: modified (9 paths) |
| [solid.remove](changes/schema-solid.remove.md) | input: modified (4 paths), output: modified (5 paths) |
| [solid.replace\_face](changes/schema-solid.replace_face.md) | output: modified (5 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | input: modified (14 paths), output: modified (5 paths) |
| [solid.rib](changes/schema-solid.rib.md) | input: modified (9 paths), output: modified (5 paths) |
| [solid.scale](changes/schema-solid.scale.md) | input: modified (6 paths), output: modified (5 paths) |
| [solid.shell](changes/schema-solid.shell.md) | input: modified (3 paths), output: modified (5 paths) |
| [solid.sphere](changes/schema-solid.sphere.md) | input: modified (2 paths), output: modified (5 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (12 paths), output: modified (5 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | input: modified (6 paths), output: modified (5 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (7 paths), output: modified (5 paths) |
| [solid.tab\_slot](changes/schema-solid.tab_slot.md) | output: modified (5 paths) |
| [solid.thread](changes/schema-solid.thread.md) | input: modified (6 paths) |
| [solid.torus](changes/schema-solid.torus.md) | input: modified (2 paths), output: modified (5 paths) |
| [solid.transform\_face](changes/schema-solid.transform_face.md) | output: modified (5 paths) |
| [solid.vertex\_chamfer](changes/schema-solid.vertex_chamfer.md) | output: modified (5 paths) |
| [solid.web](changes/schema-solid.web.md) | input: modified (9 paths), output: modified (5 paths) |
| [solid.wedge](changes/schema-solid.wedge.md) | input: modified (2 paths), output: modified (5 paths) |
| [surface.blend](changes/schema-surface.blend.md) | output: modified (5 paths) |
| [surface.boundary](changes/schema-surface.boundary.md) | input: modified (2 paths), output: modified (5 paths) |
| [surface.chamfer](changes/schema-surface.chamfer.md) | input: modified (5 paths), output: modified (5 paths) |
| [surface.extend](changes/schema-surface.extend.md) | input: modified (4 paths), output: modified (5 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (2 paths), output: modified (5 paths) |
| [surface.fair](changes/schema-surface.fair.md) | output: modified (5 paths) |
| [surface.fillet](changes/schema-surface.fillet.md) | input: modified (6 paths), output: modified (5 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (11 paths), output: modified (5 paths) |
| [surface.match](changes/schema-surface.match.md) | output: modified (5 paths) |
| [surface.midsurface](changes/schema-surface.midsurface.md) | input: modified (2 paths), output: modified (5 paths) |
| [surface.midsurface\_analyze](changes/schema-surface.midsurface_analyze.md) | input: modified (2 paths), output: modified (16 paths) |
| [surface.morph](changes/schema-surface.morph.md) | output: modified (5 paths) |
| [surface.offset](changes/schema-surface.offset.md) | input: modified (4 paths), output: modified (5 paths) |
| [surface.offset\_curve](changes/schema-surface.offset_curve.md) | input: modified (3 paths) |
| [surface.patch](changes/schema-surface.patch.md) | input: modified (2 paths), output: modified (5 paths) |
| [surface.reverse\_normal](changes/schema-surface.reverse_normal.md) | output: modified (5 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (6 paths), output: modified (5 paths) |
| [surface.ruled](changes/schema-surface.ruled.md) | output: modified (5 paths) |
| [surface.stitch](changes/schema-surface.stitch.md) | input: modified (6 paths), output: modified (5 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (3 paths), output: modified (5 paths) |
| [surface.thicken](changes/schema-surface.thicken.md) | input: modified (6 paths), output: modified (5 paths) |
| [surface.trim](changes/schema-surface.trim.md) | input: modified (9 paths), output: modified (5 paths) |
| [surface.unstitch](changes/schema-surface.unstitch.md) | input: modified (2 paths), output: modified (5 paths) |
| [surface.untrim](changes/schema-surface.untrim.md) | input: modified (4 paths), output: modified (5 paths) |
| [timeline.add](changes/schema-timeline.add.md) | input: modified (2 paths) |
| [timeline.delete](changes/schema-timeline.delete.md) | output: modified (6 paths) |
| [timeline.edit](changes/schema-timeline.edit.md) | output: modified (1 paths) |
| [timeline.export\_script](changes/schema-timeline.export_script.md) | input: modified (1 paths), output: modified (2 paths) |
| [timeline.group](changes/schema-timeline.group.md) | input: modified (2 paths) |
| [timeline.inspect](changes/schema-timeline.inspect.md) | input: modified (6 paths), output: modified (8 paths) |
| [timeline.move\_many](changes/schema-timeline.move_many.md) | input: modified (5 paths), output: modified (1 paths) |
| [timeline.move\_to\_group](changes/schema-timeline.move_to_group.md) | input: modified (1 paths) |
| [timeline.paste](changes/schema-timeline.paste.md) | output: modified (1 paths) |
| [timeline.redefine](changes/schema-timeline.redefine.md) | input: modified (1 paths), output: modified (3 paths) |
| [timeline.reorder](changes/schema-timeline.reorder.md) | input: modified (5 paths) |
| [timeline.reorder\_many](changes/schema-timeline.reorder_many.md) | input: modified (5 paths), output: modified (1 paths) |
| [timeline.roll\_to](changes/schema-timeline.roll_to.md) | input: modified (3 paths) |
| [timeline.rollback](changes/schema-timeline.rollback.md) | input: modified (3 paths) |
| [view.apply](changes/schema-view.apply.md) | input: modified (12 paths), output: modified (1 paths) |
| [view.back](changes/schema-view.back.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.bottom](changes/schema-view.bottom.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.frame](changes/schema-view.frame.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.front](changes/schema-view.front.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.graphics\_preset](changes/schema-view.graphics_preset.md) | input: modified (3 paths), output: modified (2 paths) |
| [view.grid](changes/schema-view.grid.md) | input: modified (1 paths) |
| [view.isometric](changes/schema-view.isometric.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.left](changes/schema-view.left.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.list](changes/schema-view.list.md) | output: modified (1 paths) |
| [view.navigate](changes/schema-view.navigate.md) | input: modified (3 paths), output: modified (1 paths) |
| [view.normal\_to](changes/schema-view.normal_to.md) | input: modified (2 paths), output: modified (1 paths) |
| [view.orbit\_mode](changes/schema-view.orbit_mode.md) | input: modified (1 paths) |
| [view.pan\_mode](changes/schema-view.pan_mode.md) | input: modified (1 paths) |
| [view.rename](changes/schema-view.rename.md) | output: modified (1 paths) |
| [view.right](changes/schema-view.right.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.save](changes/schema-view.save.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.set\_home](changes/schema-view.set_home.md) | input: modified (1 paths) |
| [view.spin](changes/schema-view.spin.md) | input: modified (1 paths) |
| [view.status\_details](changes/schema-view.status_details.md) | output: modified (2 paths) |
| [view.status\_items](changes/schema-view.status_items.md) | output: modified (2 paths) |
| [view.top](changes/schema-view.top.md) | input: modified (1 paths), output: modified (1 paths) |
| [view.zoom\_mode](changes/schema-view.zoom_mode.md) | input: modified (1 paths) |
| [weld.create](changes/schema-weld.create.md) | input: modified (31 paths), output: modified (1 paths) |
| [weld.delete](changes/schema-weld.delete.md) | input: modified (3 paths), output: modified (2 paths) |
| [weld.export](changes/schema-weld.export.md) | input: modified (3 paths) |
| [weld.size\_up\_to](changes/schema-weld.size_up_to.md) | input: modified (30 paths) |
| [weld.status](changes/schema-weld.status.md) | output: modified (6 paths) |
