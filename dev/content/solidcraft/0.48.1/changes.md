{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.48.1",
  "title": "SolidCraft 0.48.1 changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.48.1/changes-from-0.45.0.json)

## Registry changes from 0.45.0

50 added · 3 removed · 78 changed · 738 unchanged.

### Registry: added (50)

| Command | Change summary |
| --- | --- |
| [body.print\_faces](changes/registry-body.print_faces.md) | New native record |
| [config.update\_from\_design](changes/registry-config.update_from_design.md) | New native record |
| [construct.plane.square\_to\_line](changes/registry-construct.plane.square_to_line.md) | New native record |
| [document.activate](changes/registry-document.activate.md) | New native record |
| [document.list](changes/registry-document.list.md) | New native record |
| [drawing.view.detail.planned](changes/registry-drawing.view.detail.planned.md) | New native record |
| [frame.multi\_trim](changes/registry-frame.multi_trim.md) | New native record |
| [frame.plate](changes/registry-frame.plate.md) | New native record |
| [frame.remove\_member](changes/registry-frame.remove_member.md) | New native record |
| [frame.rotate\_member](changes/registry-frame.rotate_member.md) | New native record |
| [inspect.classify\_points](changes/registry-inspect.classify_points.md) | New native record |
| [mesh.reduce](changes/registry-mesh.reduce.md) | New native record |
| [motion.simulate](changes/registry-motion.simulate.md) | New native record |
| [plugin.edit](changes/registry-plugin.edit.md) | New native record |
| [select.invert](changes/registry-select.invert.md) | New native record |
| [select.mode](changes/registry-select.mode.md) | New native record |
| [sheet.tab](changes/registry-sheet.tab.md) | New native record |
| [sketch.rectangle.edge\_center](changes/registry-sketch.rectangle.edge_center.md) | New native record |
| [sketch.spline.fit\_tolerance](changes/registry-sketch.spline.fit_tolerance.md) | New native record |
| [tab.layout.apply](changes/registry-tab.layout.apply.md) | New native record |
| [tab.layout.list](changes/registry-tab.layout.list.md) | New native record |
| [tab.layout.remove](changes/registry-tab.layout.remove.md) | New native record |
| [tab.layout.rename](changes/registry-tab.layout.rename.md) | New native record |
| [tab.layout.save](changes/registry-tab.layout.save.md) | New native record |
| [tab.view.beside](changes/registry-tab.view.beside.md) | New native record |
| [tab.view.close\_others](changes/registry-tab.view.close_others.md) | New native record |
| [tab.view.close\_right](changes/registry-tab.view.close_right.md) | New native record |
| [tab.view.equal\_sizes](changes/registry-tab.view.equal_sizes.md) | New native record |
| [tab.view.layout](changes/registry-tab.view.layout.md) | New native record |
| [tab.view.link](changes/registry-tab.view.link.md) | New native record |
| [tab.view.move\_to\_window](changes/registry-tab.view.move_to_window.md) | New native record |
| [tab.view.pop\_out](changes/registry-tab.view.pop_out.md) | New native record |
| [tab.view.reset\_cameras](changes/registry-tab.view.reset_cameras.md) | New native record |
| [tab.window.clean](changes/registry-tab.window.clean.md) | New native record |
| [tab.window.close](changes/registry-tab.window.close.md) | New native record |
| [tab.window.focus](changes/registry-tab.window.focus.md) | New native record |
| [tab.window.list](changes/registry-tab.window.list.md) | New native record |
| [tab.window.move\_to\_display](changes/registry-tab.window.move_to_display.md) | New native record |
| [tab.window.options](changes/registry-tab.window.options.md) | New native record |
| [tab.window.rename](changes/registry-tab.window.rename.md) | New native record |
| [tab.window.set\_options](changes/registry-tab.window.set_options.md) | New native record |
| [ui.appBarCustomize](changes/registry-ui.appBarCustomize.md) | New native record |
| [ui.appBarReset](changes/registry-ui.appBarReset.md) | New native record |
| [view.browser](changes/registry-view.browser.md) | New native record |
| [view.orbit\_mode](changes/registry-view.orbit_mode.md) | New native record |
| [view.pan\_mode](changes/registry-view.pan_mode.md) | New native record |
| [view.set\_compass](changes/registry-view.set_compass.md) | New native record |
| [view.toolbar\_reset\_all](changes/registry-view.toolbar_reset_all.md) | New native record |
| [view.zoom\_mode](changes/registry-view.zoom_mode.md) | New native record |
| [window.options.use\_as\_default](changes/registry-window.options.use_as_default.md) | New native record |

### Registry: removed (3)

| Command | Change summary |
| --- | --- |
| [drawing.export.planned](changes/registry-drawing.export.planned.md) | Removed native record |
| [storage.get\_blob](changes/registry-storage.get_blob.md) | Removed native record |
| [storage.put\_blob](changes/registry-storage.put_blob.md) | Removed native record |

### Registry: changed (78)

| Command | Change summary |
| --- | --- |
| [appearance.favorite](changes/registry-appearance.favorite.md) | params |
| [appearance.paste](changes/registry-appearance.paste.md) | params |
| [canvas.decal](changes/registry-canvas.decal.md) | params |
| [canvas.insert](changes/registry-canvas.insert.md) | params |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [config.row](changes/registry-config.row.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [document.revision](changes/registry-document.revision.md) | params |
| [drawing.balloon.add](changes/registry-drawing.balloon.add.md) | params |
| [drawing.centre\_mark](changes/registry-drawing.centre_mark.md) | label |
| [drawing.create](changes/registry-drawing.create.md) | params |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params |
| [drawing.dimension.edit](changes/registry-drawing.dimension.edit.md) | params |
| [drawing.dimension.from\_model](changes/registry-drawing.dimension.from_model.md) | params |
| [drawing.dimension.inspect](changes/registry-drawing.dimension.inspect.md) | params |
| [drawing.export](changes/registry-drawing.export.md) | panel, params, tab |
| [drawing.note.add](changes/registry-drawing.note.add.md) | params |
| [drawing.note.edit](changes/registry-drawing.note.edit.md) | params |
| [drawing.note.inspect](changes/registry-drawing.note.inspect.md) | params |
| [drawing.print](changes/registry-drawing.print.md) | disabled\_reason, icon, params, planned, shortcut |
| [drawing.sketch.create](changes/registry-drawing.sketch.create.md) | params |
| [drawing.sketch.edit](changes/registry-drawing.sketch.edit.md) | params |
| [drawing.sketch.inspect](changes/registry-drawing.sketch.inspect.md) | params |
| [drawing.template.apply](changes/registry-drawing.template.apply.md) | params |
| [drawing.template.save](changes/registry-drawing.template.save.md) | params |
| [drawing.view.detail](changes/registry-drawing.view.detail.md) | disabled\_reason, icon, panel, params, planned, tab |
| [drawing.view.section](changes/registry-drawing.view.section.md) | params |
| [face.delete](changes/registry-face.delete.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_stl](changes/registry-file.export_stl.md) | params |
| [file.insert\_mesh](changes/registry-file.insert_mesh.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [file.new](changes/registry-file.new.md) | params |
| [file.save](changes/registry-file.save.md) | params |
| [file.save\_as](changes/registry-file.save_as.md) | params |
| [frame.member](changes/registry-frame.member.md) | params |
| [inspect.compare\_picture](changes/registry-inspect.compare_picture.md) | params |
| [joint.create](changes/registry-joint.create.md) | params |
| [joint.edit](changes/registry-joint.edit.md) | params |
| [joint.limits](changes/registry-joint.limits.md) | params |
| [joint.list](changes/registry-joint.list.md) | params |
| [joint.reach](changes/registry-joint.reach.md) | params |
| [model.faces](changes/registry-model.faces.md) | params |
| [model.mesh](changes/registry-model.mesh.md) | params |
| [plugin.install](changes/registry-plugin.install.md) | params |
| [plugin.run](changes/registry-plugin.run.md) | params |
| [plugin.tools](changes/registry-plugin.tools.md) | params |
| [pointcloud.insert](changes/registry-pointcloud.insert.md) | params |
| [selection.delete](changes/registry-selection.delete.md) | params |
| [sheet.export\_dxf](changes/registry-sheet.export_dxf.md) | params |
| [sheet.flange](changes/registry-sheet.flange.md) | params |
| [sheet.fold](changes/registry-sheet.fold.md) | params |
| [sheet.manage\_rules](changes/registry-sheet.manage_rules.md) | params |
| [sheet.unfold](changes/registry-sheet.unfold.md) | params |
| [sketch.constraint.midpoint](changes/registry-sketch.constraint.midpoint.md) | params |
| [sketch.copy](changes/registry-sketch.copy.md) | params |
| [sketch.create](changes/registry-sketch.create.md) | params |
| [sketch.edit](changes/registry-sketch.edit.md) | params |
| [sketch.fillet](changes/registry-sketch.fillet.md) | params |
| [sketch.move](changes/registry-sketch.move.md) | params |
| [sketch.polygon.circumscribed](changes/registry-sketch.polygon.circumscribed.md) | params |
| [sketch.rectangle.center](changes/registry-sketch.rectangle.center.md) | params |
| [sketch.rectangle.two\_point](changes/registry-sketch.rectangle.two_point.md) | params |
| [sketch.scale](changes/registry-sketch.scale.md) | params |
| [sketch.toggle\_diameter](changes/registry-sketch.toggle_diameter.md) | params |
| [solid.cell\_grid](changes/registry-solid.cell_grid.md) | params |
| [solid.coil](changes/registry-solid.coil.md) | params |
| [solid.emboss](changes/registry-solid.emboss.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.pattern.path](changes/registry-solid.pattern.path.md) | params |
| [solid.pattern.rectangular](changes/registry-solid.pattern.rectangular.md) | params |
| [solid.sweep](changes/registry-solid.sweep.md) | params |
| [storage.get](changes/registry-storage.get.md) | params |
| [surface.trim](changes/registry-surface.trim.md) | params |
| [tab.view.activate](changes/registry-tab.view.activate.md) | params |
| [tab.view.open](changes/registry-tab.view.open.md) | params |
| [view.pick](changes/registry-view.pick.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.48.1/schema-changes-from-0.45.0.json)

## Typed schema changes from 0.45.0

50 added · 3 removed · 751 changed · 65 unchanged.

### Typed schema: added (50)

| Command | Change summary |
| --- | --- |
| [body.print\_faces](changes/schema-body.print_faces.md) | New native record |
| [config.update\_from\_design](changes/schema-config.update_from_design.md) | New native record |
| [construct.plane.square\_to\_line](changes/schema-construct.plane.square_to_line.md) | New native record |
| [document.activate](changes/schema-document.activate.md) | New native record |
| [document.list](changes/schema-document.list.md) | New native record |
| [drawing.view.detail.planned](changes/schema-drawing.view.detail.planned.md) | New native record |
| [frame.multi\_trim](changes/schema-frame.multi_trim.md) | New native record |
| [frame.plate](changes/schema-frame.plate.md) | New native record |
| [frame.remove\_member](changes/schema-frame.remove_member.md) | New native record |
| [frame.rotate\_member](changes/schema-frame.rotate_member.md) | New native record |
| [inspect.classify\_points](changes/schema-inspect.classify_points.md) | New native record |
| [mesh.reduce](changes/schema-mesh.reduce.md) | New native record |
| [motion.simulate](changes/schema-motion.simulate.md) | New native record |
| [plugin.edit](changes/schema-plugin.edit.md) | New native record |
| [select.invert](changes/schema-select.invert.md) | New native record |
| [select.mode](changes/schema-select.mode.md) | New native record |
| [sheet.tab](changes/schema-sheet.tab.md) | New native record |
| [sketch.rectangle.edge\_center](changes/schema-sketch.rectangle.edge_center.md) | New native record |
| [sketch.spline.fit\_tolerance](changes/schema-sketch.spline.fit_tolerance.md) | New native record |
| [tab.layout.apply](changes/schema-tab.layout.apply.md) | New native record |
| [tab.layout.list](changes/schema-tab.layout.list.md) | New native record |
| [tab.layout.remove](changes/schema-tab.layout.remove.md) | New native record |
| [tab.layout.rename](changes/schema-tab.layout.rename.md) | New native record |
| [tab.layout.save](changes/schema-tab.layout.save.md) | New native record |
| [tab.view.beside](changes/schema-tab.view.beside.md) | New native record |
| [tab.view.close\_others](changes/schema-tab.view.close_others.md) | New native record |
| [tab.view.close\_right](changes/schema-tab.view.close_right.md) | New native record |
| [tab.view.equal\_sizes](changes/schema-tab.view.equal_sizes.md) | New native record |
| [tab.view.layout](changes/schema-tab.view.layout.md) | New native record |
| [tab.view.link](changes/schema-tab.view.link.md) | New native record |
| [tab.view.move\_to\_window](changes/schema-tab.view.move_to_window.md) | New native record |
| [tab.view.pop\_out](changes/schema-tab.view.pop_out.md) | New native record |
| [tab.view.reset\_cameras](changes/schema-tab.view.reset_cameras.md) | New native record |
| [tab.window.clean](changes/schema-tab.window.clean.md) | New native record |
| [tab.window.close](changes/schema-tab.window.close.md) | New native record |
| [tab.window.focus](changes/schema-tab.window.focus.md) | New native record |
| [tab.window.list](changes/schema-tab.window.list.md) | New native record |
| [tab.window.move\_to\_display](changes/schema-tab.window.move_to_display.md) | New native record |
| [tab.window.options](changes/schema-tab.window.options.md) | New native record |
| [tab.window.rename](changes/schema-tab.window.rename.md) | New native record |
| [tab.window.set\_options](changes/schema-tab.window.set_options.md) | New native record |
| [ui.appBarCustomize](changes/schema-ui.appBarCustomize.md) | New native record |
| [ui.appBarReset](changes/schema-ui.appBarReset.md) | New native record |
| [view.browser](changes/schema-view.browser.md) | New native record |
| [view.orbit\_mode](changes/schema-view.orbit_mode.md) | New native record |
| [view.pan\_mode](changes/schema-view.pan_mode.md) | New native record |
| [view.set\_compass](changes/schema-view.set_compass.md) | New native record |
| [view.toolbar\_reset\_all](changes/schema-view.toolbar_reset_all.md) | New native record |
| [view.zoom\_mode](changes/schema-view.zoom_mode.md) | New native record |
| [window.options.use\_as\_default](changes/schema-window.options.use_as_default.md) | New native record |

### Typed schema: removed (3)

| Command | Change summary |
| --- | --- |
| [drawing.export.planned](changes/schema-drawing.export.planned.md) | Removed native record |
| [storage.get\_blob](changes/schema-storage.get_blob.md) | Removed native record |
| [storage.put\_blob](changes/schema-storage.put_blob.md) | Removed native record |

### Typed schema: changed (751)

| Command | Change summary |
| --- | --- |
| [appearance.assign](changes/schema-appearance.assign.md) | output: modified (4 paths) |
| [appearance.chain](changes/schema-appearance.chain.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [appearance.copy](changes/schema-appearance.copy.md) | output: modified (3 paths) |
| [appearance.favorite](changes/schema-appearance.favorite.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [appearance.library](changes/schema-appearance.library.md) | output: modified (4 paths) |
| [appearance.list](changes/schema-appearance.list.md) | output: modified (9 paths) |
| [appearance.paint](changes/schema-appearance.paint.md) | output: modified (3 paths) |
| [appearance.paste](changes/schema-appearance.paste.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [appearance.pick\_up](changes/schema-appearance.pick_up.md) | output: modified (3 paths) |
| [appearance.replace](changes/schema-appearance.replace.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [assembly.bom](changes/schema-assembly.bom.md) | output: modified (2 paths) |
| [assembly.constraint.create](changes/schema-assembly.constraint.create.md) | input: modified (1 paths), output: modified (3 paths) |
| [assembly.constraint.edit](changes/schema-assembly.constraint.edit.md) | output: modified (3 paths) |
| [assembly.mass\_properties](changes/schema-assembly.mass_properties.md) | output: modified (6 paths) |
| [body.print\_face](changes/schema-body.print_face.md) | output: modified (1 paths) |
| [body.rename](changes/schema-body.rename.md) | output: modified (2 paths) |
| [body.repair](changes/schema-body.repair.md) | output: modified (5 paths) |
| [browser.collapse\_all](changes/schema-browser.collapse_all.md) | output: modified (1 paths) |
| [browser.expand\_all](changes/schema-browser.expand_all.md) | output: modified (1 paths) |
| [browser.find](changes/schema-browser.find.md) | output: modified (2 paths) |
| [browser.group](changes/schema-browser.group.md) | output: modified (1 paths) |
| [browser.move](changes/schema-browser.move.md) | output: modified (1 paths) |
| [browser.order](changes/schema-browser.order.md) | output: modified (1 paths) |
| [browser.rename\_group](changes/schema-browser.rename_group.md) | output: modified (1 paths) |
| [browser.reparent](changes/schema-browser.reparent.md) | output: modified (1 paths) |
| [browser.toggle\_planes](changes/schema-browser.toggle_planes.md) | output: modified (2 paths) |
| [browser.toggle\_reference](changes/schema-browser.toggle_reference.md) | output: modified (2 paths) |
| [browser.ungroup](changes/schema-browser.ungroup.md) | output: modified (1 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | output: modified (2 paths) |
| [canvas.calibrate](changes/schema-canvas.calibrate.md) | output: modified (1 paths) |
| [canvas.decal](changes/schema-canvas.decal.md) | input: modified (5 paths), output: modified (2 paths) |
| [canvas.delete](changes/schema-canvas.delete.md) | output: modified (1 paths) |
| [canvas.edit](changes/schema-canvas.edit.md) | output: modified (1 paths) |
| [canvas.frame\_sketch](changes/schema-canvas.frame_sketch.md) | output: modified (1 paths) |
| [canvas.insert](changes/schema-canvas.insert.md) | input: modified (5 paths), output: modified (2 paths) |
| [canvas.straighten](changes/schema-canvas.straighten.md) | output: modified (1 paths) |
| [canvas.to\_sketch](changes/schema-canvas.to_sketch.md) | output: modified (2 paths) |
| [component.activate](changes/schema-component.activate.md) | output: modified (1 paths) |
| [component.break\_link](changes/schema-component.break_link.md) | output: modified (1 paths) |
| [component.capture\_position](changes/schema-component.capture_position.md) | output: modified (1 paths) |
| [component.copies](changes/schema-component.copies.md) | output: modified (2 paths) |
| [component.create](changes/schema-component.create.md) | output: modified (1 paths) |
| [component.cycle\_color](changes/schema-component.cycle_color.md) | output: modified (1 paths) |
| [component.delete](changes/schema-component.delete.md) | output: modified (1 paths) |
| [component.edit\_in\_place](changes/schema-component.edit_in_place.md) | output: modified (1 paths) |
| [component.extract](changes/schema-component.extract.md) | output: modified (2 paths) |
| [component.finish\_edit](changes/schema-component.finish_edit.md) | output: modified (1 paths) |
| [component.from\_bodies](changes/schema-component.from_bodies.md) | output: modified (2 paths) |
| [component.hide\_history](changes/schema-component.hide_history.md) | output: modified (1 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | output: modified (2 paths) |
| [component.links](changes/schema-component.links.md) | output: modified (2 paths) |
| [component.list](changes/schema-component.list.md) | output: modified (4 paths) |
| [component.metadata](changes/schema-component.metadata.md) | output: modified (1 paths) |
| [component.metadata.set](changes/schema-component.metadata.set.md) | output: modified (1 paths) |
| [component.move\_bodies](changes/schema-component.move_bodies.md) | output: modified (1 paths) |
| [component.move\_features](changes/schema-component.move_features.md) | output: modified (1 paths) |
| [component.move\_sketches](changes/schema-component.move_sketches.md) | output: modified (1 paths) |
| [component.move\_sketches.to\_parts](changes/schema-component.move_sketches.to_parts.md) | output: modified (3 paths) |
| [component.paste\_new](changes/schema-component.paste_new.md) | output: modified (1 paths) |
| [component.properties](changes/schema-component.properties.md) | output: modified (5 paths) |
| [component.relink](changes/schema-component.relink.md) | output: modified (2 paths) |
| [component.rename](changes/schema-component.rename.md) | output: modified (1 paths) |
| [component.replace\_with\_link](changes/schema-component.replace_with_link.md) | output: modified (1 paths) |
| [component.revert\_position](changes/schema-component.revert_position.md) | output: modified (1 paths) |
| [component.show\_history](changes/schema-component.show_history.md) | output: modified (1 paths) |
| [component.unlock](changes/schema-component.unlock.md) | output: modified (1 paths) |
| [component.update\_links](changes/schema-component.update_links.md) | output: modified (2 paths) |
| [config.activate](changes/schema-config.activate.md) | output: modified (3 paths) |
| [config.column](changes/schema-config.column.md) | output: modified (3 paths) |
| [config.configure](changes/schema-config.configure.md) | output: modified (3 paths) |
| [config.preview](changes/schema-config.preview.md) | output: modified (3 paths) |
| [config.row](changes/schema-config.row.md) | input: modified (1 paths), output: modified (3 paths) |
| [config.rule](changes/schema-config.rule.md) | output: modified (3 paths) |
| [config.rules](changes/schema-config.rules.md) | output: modified (3 paths) |
| [config.table](changes/schema-config.table.md) | output: modified (3 paths) |
| [construct.axis](changes/schema-construct.axis.md) | output: modified (3 paths) |
| [construct.axis.edge](changes/schema-construct.axis.edge.md) | output: modified (3 paths) |
| [construct.axis.normal\_to\_face](changes/schema-construct.axis.normal_to_face.md) | output: modified (3 paths) |
| [construct.axis.through\_cylinder](changes/schema-construct.axis.through_cylinder.md) | output: modified (3 paths) |
| [construct.axis.two\_planes](changes/schema-construct.axis.two_planes.md) | output: modified (3 paths) |
| [construct.axis.two\_points](changes/schema-construct.axis.two_points.md) | output: modified (3 paths) |
| [construct.plane](changes/schema-construct.plane.md) | output: modified (3 paths) |
| [construct.plane.along\_path](changes/schema-construct.plane.along_path.md) | output: modified (3 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | output: modified (3 paths) |
| [construct.plane.axis\_point](changes/schema-construct.plane.axis_point.md) | output: modified (3 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | output: modified (3 paths) |
| [construct.plane.offset](changes/schema-construct.plane.offset.md) | output: modified (3 paths) |
| [construct.plane.perpendicular](changes/schema-construct.plane.perpendicular.md) | output: modified (3 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | output: modified (3 paths) |
| [construct.plane.three\_points](changes/schema-construct.plane.three_points.md) | output: modified (3 paths) |
| [construct.plane.two\_edges](changes/schema-construct.plane.two_edges.md) | output: modified (3 paths) |
| [construct.point](changes/schema-construct.point.md) | output: modified (3 paths) |
| [construct.point.along\_path](changes/schema-construct.point.along_path.md) | output: modified (3 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | output: modified (3 paths) |
| [construct.point.edge\_plane](changes/schema-construct.point.edge_plane.md) | output: modified (3 paths) |
| [construct.point.three\_planes](changes/schema-construct.point.three_planes.md) | output: modified (3 paths) |
| [construct.point.two\_edges](changes/schema-construct.point.two_edges.md) | output: modified (3 paths) |
| [construct.point.vertex](changes/schema-construct.point.vertex.md) | output: modified (3 paths) |
| [contact.check](changes/schema-contact.check.md) | output: modified (2 paths) |
| [contact.create](changes/schema-contact.create.md) | output: modified (1 paths) |
| [contact.disable\_all](changes/schema-contact.disable_all.md) | output: modified (1 paths) |
| [contact.edit](changes/schema-contact.edit.md) | output: modified (2 paths) |
| [contact.enable\_all](changes/schema-contact.enable_all.md) | output: modified (1 paths) |
| [contact.enable\_sets](changes/schema-contact.enable_sets.md) | output: modified (1 paths) |
| [contact.list](changes/schema-contact.list.md) | output: modified (2 paths) |
| [diagnostics.crash\_report](changes/schema-diagnostics.crash_report.md) | output: modified (1 paths) |
| [diagnostics.crash\_reports](changes/schema-diagnostics.crash_reports.md) | output: modified (2 paths) |
| [diagnostics.crash\_reports.clear](changes/schema-diagnostics.crash_reports.clear.md) | output: modified (1 paths) |
| [diagnostics.crash\_test](changes/schema-diagnostics.crash_test.md) | output: modified (1 paths) |
| [diagnostics.profile](changes/schema-diagnostics.profile.md) | output: modified (3 paths) |
| [diagnostics.report\_issue](changes/schema-diagnostics.report_issue.md) | output: modified (1 paths) |
| [diagnostics.report\_issue\_status](changes/schema-diagnostics.report_issue_status.md) | output: modified (1 paths) |
| [diagnostics.validation](changes/schema-diagnostics.validation.md) | output: modified (1 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (6 paths), output: modified (11 paths) |
| [doc.recover](changes/schema-doc.recover.md) | output: modified (1 paths) |
| [doc.recovery\_discard](changes/schema-doc.recovery_discard.md) | output: modified (1 paths) |
| [doc.recovery\_list](changes/schema-doc.recovery_list.md) | output: modified (2 paths) |
| [document.inspect](changes/schema-document.inspect.md) | output: modified (16 paths) |
| [document.metadata](changes/schema-document.metadata.md) | output: modified (1 paths) |
| [document.metadata.remove](changes/schema-document.metadata.remove.md) | output: modified (1 paths) |
| [document.metadata.set](changes/schema-document.metadata.set.md) | output: modified (1 paths) |
| [document.revision](changes/schema-document.revision.md) | output: modified (2 paths) |
| [document.units](changes/schema-document.units.md) | output: modified (1 paths) |
| [drawing.balloon.add](changes/schema-drawing.balloon.add.md) | input: modified (1 paths), output: modified (2 paths) |
| [drawing.balloon.edit](changes/schema-drawing.balloon.edit.md) | output: modified (1 paths) |
| [drawing.balloon.inspect](changes/schema-drawing.balloon.inspect.md) | output: modified (2 paths) |
| [drawing.balloon.repair](changes/schema-drawing.balloon.repair.md) | output: modified (2 paths) |
| [drawing.break.preview](changes/schema-drawing.break.preview.md) | output: modified (2 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (6 paths) |
| [drawing.create](changes/schema-drawing.create.md) | input: modified (1 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (1 paths), output: modified (7 paths) |
| [drawing.dimension.edit](changes/schema-drawing.dimension.edit.md) | output: modified (1 paths) |
| [drawing.dimension.from\_model](changes/schema-drawing.dimension.from_model.md) | output: modified (4 paths) |
| [drawing.dimension.inspect](changes/schema-drawing.dimension.inspect.md) | output: modified (7 paths) |
| [drawing.dimension.repair](changes/schema-drawing.dimension.repair.md) | output: modified (7 paths) |
| [drawing.export](changes/schema-drawing.export.md) | input: modified (9 paths), output: modified (20 paths) |
| [drawing.fill.delete](changes/schema-drawing.fill.delete.md) | output: modified (1 paths) |
| [drawing.fill.edit](changes/schema-drawing.fill.edit.md) | output: modified (4 paths) |
| [drawing.fill.inspect](changes/schema-drawing.fill.inspect.md) | output: modified (4 paths) |
| [drawing.fill.profiles](changes/schema-drawing.fill.profiles.md) | output: modified (3 paths) |
| [drawing.image.add](changes/schema-drawing.image.add.md) | output: modified (1 paths) |
| [drawing.note.add](changes/schema-drawing.note.add.md) | input: modified (1 paths), output: modified (7 paths) |
| [drawing.note.edit](changes/schema-drawing.note.edit.md) | input: modified (1 paths), output: modified (1 paths) |
| [drawing.note.inspect](changes/schema-drawing.note.inspect.md) | output: modified (7 paths) |
| [drawing.pattern.delete](changes/schema-drawing.pattern.delete.md) | output: modified (1 paths) |
| [drawing.pattern.import](changes/schema-drawing.pattern.import.md) | output: modified (3 paths) |
| [drawing.pattern.inspect](changes/schema-drawing.pattern.inspect.md) | output: modified (3 paths) |
| [drawing.print](changes/schema-drawing.print.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [drawing.revise](changes/schema-drawing.revise.md) | output: modified (4 paths) |
| [drawing.revision.add](changes/schema-drawing.revision.add.md) | output: modified (4 paths) |
| [drawing.revision.delete](changes/schema-drawing.revision.delete.md) | output: modified (4 paths) |
| [drawing.revision.edit](changes/schema-drawing.revision.edit.md) | output: modified (4 paths) |
| [drawing.revision.tag.add](changes/schema-drawing.revision.tag.add.md) | output: modified (4 paths) |
| [drawing.revision.tag.delete](changes/schema-drawing.revision.tag.delete.md) | output: modified (4 paths) |
| [drawing.revision.tag.edit](changes/schema-drawing.revision.tag.edit.md) | output: modified (4 paths) |
| [drawing.scene](changes/schema-drawing.scene.md) | output: modified (17 paths) |
| [drawing.scene.hit](changes/schema-drawing.scene.hit.md) | output: modified (2 paths) |
| [drawing.scene.line](changes/schema-drawing.scene.line.md) | output: modified (3 paths) |
| [drawing.sheet.add](changes/schema-drawing.sheet.add.md) | output: modified (4 paths) |
| [drawing.sheet.delete](changes/schema-drawing.sheet.delete.md) | output: modified (4 paths) |
| [drawing.sheet.reorder](changes/schema-drawing.sheet.reorder.md) | output: modified (4 paths) |
| [drawing.sheet.set](changes/schema-drawing.sheet.set.md) | output: modified (4 paths) |
| [drawing.sketch.create](changes/schema-drawing.sketch.create.md) | input: modified (2 paths), output: modified (4 paths) |
| [drawing.sketch.edit](changes/schema-drawing.sketch.edit.md) | input: modified (1 paths), output: modified (4 paths) |
| [drawing.sketch.fill](changes/schema-drawing.sketch.fill.md) | output: modified (4 paths) |
| [drawing.sketch.inspect](changes/schema-drawing.sketch.inspect.md) | output: modified (4 paths) |
| [drawing.status](changes/schema-drawing.status.md) | output: modified (3 paths) |
| [drawing.symbol.define](changes/schema-drawing.symbol.define.md) | output: modified (1 paths) |
| [drawing.symbol.delete](changes/schema-drawing.symbol.delete.md) | output: modified (1 paths) |
| [drawing.symbol.edit](changes/schema-drawing.symbol.edit.md) | output: modified (1 paths) |
| [drawing.table.add](changes/schema-drawing.table.add.md) | output: modified (1 paths) |
| [drawing.table.delete](changes/schema-drawing.table.delete.md) | output: modified (1 paths) |
| [drawing.table.edit](changes/schema-drawing.table.edit.md) | output: modified (1 paths) |
| [drawing.table.inspect](changes/schema-drawing.table.inspect.md) | output: modified (4 paths) |
| [drawing.template.apply](changes/schema-drawing.template.apply.md) | input: modified (1 paths), output: modified (4 paths) |
| [drawing.template.list](changes/schema-drawing.template.list.md) | output: modified (2 paths) |
| [drawing.template.save](changes/schema-drawing.template.save.md) | output: modified (3 paths) |
| [drawing.title\_block.logo](changes/schema-drawing.title_block.logo.md) | output: modified (1 paths) |
| [drawing.update](changes/schema-drawing.update.md) | output: modified (1 paths) |
| [drawing.view.auxiliary](changes/schema-drawing.view.auxiliary.md) | output: modified (4 paths) |
| [drawing.view.base](changes/schema-drawing.view.base.md) | input: modified (2 paths), output: modified (4 paths) |
| [drawing.view.copy\_to\_sheet](changes/schema-drawing.view.copy_to_sheet.md) | output: modified (3 paths) |
| [drawing.view.detail](changes/schema-drawing.view.detail.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (2 paths), output: modified (3 paths) |
| [drawing.view.flat](changes/schema-drawing.view.flat.md) | input: modified (2 paths), output: modified (4 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (17 paths) |
| [drawing.view.move](changes/schema-drawing.view.move.md) | output: modified (4 paths) |
| [drawing.view.move\_to\_sheet](changes/schema-drawing.view.move_to_sheet.md) | output: modified (3 paths) |
| [drawing.view.projected](changes/schema-drawing.view.projected.md) | output: modified (4 paths) |
| [drawing.view.projection\_for](changes/schema-drawing.view.projection_for.md) | output: modified (3 paths) |
| [drawing.view.section](changes/schema-drawing.view.section.md) | output: modified (4 paths) |
| [drawing.view.snapshot](changes/schema-drawing.view.snapshot.md) | input: modified (2 paths), output: modified (19 paths) |
| [drawing.view.standard](changes/schema-drawing.view.standard.md) | input: modified (2 paths), output: modified (4 paths) |
| [edit.checkpoint](changes/schema-edit.checkpoint.md) | output: modified (1 paths) |
| [edit.redo](changes/schema-edit.redo.md) | output: modified (1 paths) |
| [edit.repeat](changes/schema-edit.repeat.md) | output: modified (1 paths) |
| [edit.restore\_checkpoint](changes/schema-edit.restore_checkpoint.md) | output: modified (1 paths) |
| [edit.undo](changes/schema-edit.undo.md) | output: modified (1 paths) |
| [engine.commands](changes/schema-engine.commands.md) | output: modified (1 paths) |
| [engine.describe](changes/schema-engine.describe.md) | output: modified (1 paths) |
| [explode.create](changes/schema-explode.create.md) | output: modified (2 paths) |
| [explode.delete](changes/schema-explode.delete.md) | output: modified (1 paths) |
| [explode.list](changes/schema-explode.list.md) | output: modified (2 paths) |
| [explode.show](changes/schema-explode.show.md) | output: modified (1 paths) |
| [expr.evaluate](changes/schema-expr.evaluate.md) | output: modified (2 paths) |
| [face.delete](changes/schema-face.delete.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [file.copy](changes/schema-file.copy.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (14 paths), output: modified (6 paths) |
| [file.export\_3mf](changes/schema-file.export_3mf.md) | output: modified (2 paths) |
| [file.export\_obj](changes/schema-file.export_obj.md) | output: modified (2 paths) |
| [file.export\_sdf](changes/schema-file.export_sdf.md) | output: modified (1 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | output: modified (2 paths) |
| [file.export\_stl](changes/schema-file.export_stl.md) | input: modified (3 paths), output: modified (2 paths) |
| [file.export\_urdf](changes/schema-file.export_urdf.md) | output: modified (1 paths) |
| [file.export\_view\_dxf](changes/schema-file.export_view_dxf.md) | output: modified (3 paths) |
| [file.gerber\_files](changes/schema-file.gerber_files.md) | output: modified (2 paths) |
| [file.gpg\_keys](changes/schema-file.gpg_keys.md) | output: modified (2 paths) |
| [file.import](changes/schema-file.import.md) | output: modified (3 paths) |
| [file.import\_cache\_clear](changes/schema-file.import_cache_clear.md) | output: modified (1 paths) |
| [file.insert\_gerber](changes/schema-file.insert_gerber.md) | output: modified (1 paths) |
| [file.insert\_mesh](changes/schema-file.insert_mesh.md) | input: modified (2 paths), output: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (2 paths), output: modified (4 paths) |
| [file.move](changes/schema-file.move.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [file.new](changes/schema-file.new.md) | input: modified (2 paths), output: modified (2 paths) |
| [file.save](changes/schema-file.save.md) | output: modified (2 paths) |
| [file.save\_as](changes/schema-file.save_as.md) | output: modified (2 paths) |
| [file.save\_mesh](changes/schema-file.save_mesh.md) | output: modified (1 paths) |
| [file.slicers](changes/schema-file.slicers.md) | output: modified (2 paths) |
| [file.trash](changes/schema-file.trash.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [file.verify](changes/schema-file.verify.md) | output: modified (2 paths) |
| [frame.end\_cap](changes/schema-frame.end_cap.md) | output: modified (3 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (26 paths), output: modified (3 paths) |
| [frame.profile.insert](changes/schema-frame.profile.insert.md) | output: modified (5 paths) |
| [frame.profile.list](changes/schema-frame.profile.list.md) | output: modified (4 paths) |
| [frame.profile.properties](changes/schema-frame.profile.properties.md) | output: modified (2 paths) |
| [inspect.accessibility](changes/schema-inspect.accessibility.md) | output: modified (2 paths) |
| [inspect.analysis](changes/schema-inspect.analysis.md) | output: modified (1 paths) |
| [inspect.center\_of\_mass](changes/schema-inspect.center_of_mass.md) | output: modified (3 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | output: modified (6 paths) |
| [inspect.colored\_components](changes/schema-inspect.colored_components.md) | output: modified (1 paths) |
| [inspect.compare](changes/schema-inspect.compare.md) | output: modified (9 paths) |
| [inspect.continuity](changes/schema-inspect.continuity.md) | output: modified (6 paths) |
| [inspect.curvature\_comb](changes/schema-inspect.curvature_comb.md) | output: modified (3 paths) |
| [inspect.curvature\_map](changes/schema-inspect.curvature_map.md) | output: modified (2 paths) |
| [inspect.draft](changes/schema-inspect.draft.md) | output: modified (2 paths) |
| [inspect.environment\_map](changes/schema-inspect.environment_map.md) | output: modified (2 paths) |
| [inspect.interference](changes/schema-inspect.interference.md) | output: modified (6 paths) |
| [inspect.isocurve](changes/schema-inspect.isocurve.md) | output: modified (3 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | output: modified (11 paths) |
| [inspect.minimum\_radius](changes/schema-inspect.minimum_radius.md) | output: modified (2 paths) |
| [inspect.parameter\_sweep](changes/schema-inspect.parameter_sweep.md) | output: modified (9 paths) |
| [inspect.parameter\_variants](changes/schema-inspect.parameter_variants.md) | output: modified (10 paths) |
| [inspect.section](changes/schema-inspect.section.md) | output: modified (3 paths) |
| [inspect.silhouette](changes/schema-inspect.silhouette.md) | output: modified (1 paths) |
| [inspect.zebra](changes/schema-inspect.zebra.md) | output: modified (2 paths) |
| [joint.as\_built](changes/schema-joint.as_built.md) | input: modified (1 paths), output: modified (3 paths) |
| [joint.cam](changes/schema-joint.cam.md) | input: modified (1 paths), output: modified (4 paths) |
| [joint.create](changes/schema-joint.create.md) | input: modified (6 paths), output: modified (3 paths) |
| [joint.delete](changes/schema-joint.delete.md) | output: modified (4 paths) |
| [joint.drive](changes/schema-joint.drive.md) | output: modified (8 paths) |
| [joint.edit](changes/schema-joint.edit.md) | input: modified (6 paths), output: modified (3 paths) |
| [joint.find\_limits](changes/schema-joint.find_limits.md) | output: modified (5 paths) |
| [joint.gear](changes/schema-joint.gear.md) | output: modified (3 paths) |
| [joint.inspect](changes/schema-joint.inspect.md) | output: modified (19 paths) |
| [joint.limits](changes/schema-joint.limits.md) | output: modified (4 paths) |
| [joint.list](changes/schema-joint.list.md) | output: modified (20 paths) |
| [joint.motion\_link](changes/schema-joint.motion_link.md) | output: modified (3 paths) |
| [joint.origin](changes/schema-joint.origin.md) | input: modified (3 paths), output: modified (1 paths) |
| [joint.rack\_pinion](changes/schema-joint.rack_pinion.md) | output: modified (3 paths) |
| [joint.reach](changes/schema-joint.reach.md) | input: modified (3 paths), output: modified (8 paths) |
| [joint.rigid\_group](changes/schema-joint.rigid_group.md) | output: modified (1 paths) |
| [joint.screw](changes/schema-joint.screw.md) | output: modified (3 paths) |
| [joint.solve](changes/schema-joint.solve.md) | output: modified (4 paths) |
| [joint.sweep](changes/schema-joint.sweep.md) | output: modified (5 paths) |
| [layout.apply](changes/schema-layout.apply.md) | output: modified (15 paths) |
| [layout.get](changes/schema-layout.get.md) | output: modified (17 paths) |
| [layout.reset](changes/schema-layout.reset.md) | output: modified (15 paths) |
| [layout.save](changes/schema-layout.save.md) | output: modified (16 paths) |
| [layout.workspace.select](changes/schema-layout.workspace.select.md) | output: modified (16 paths) |
| [library.apply](changes/schema-library.apply.md) | output: modified (1 paths) |
| [library.export](changes/schema-library.export.md) | output: modified (1 paths) |
| [library.inspect](changes/schema-library.inspect.md) | output: modified (1 paths) |
| [material.assign](changes/schema-material.assign.md) | output: modified (1 paths) |
| [material.create](changes/schema-material.create.md) | output: modified (6 paths) |
| [material.delete](changes/schema-material.delete.md) | output: modified (1 paths) |
| [material.edit](changes/schema-material.edit.md) | output: modified (6 paths) |
| [material.inspect](changes/schema-material.inspect.md) | output: modified (6 paths) |
| [material.list](changes/schema-material.list.md) | output: modified (8 paths) |
| [material.properties.directional](changes/schema-material.properties.directional.md) | output: modified (3 paths) |
| [material.properties.validate](changes/schema-material.properties.validate.md) | output: modified (3 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | output: modified (3 paths) |
| [model.body\_features](changes/schema-model.body_features.md) | output: modified (3 paths) |
| [model.edges](changes/schema-model.edges.md) | output: modified (2 paths) |
| [model.faces](changes/schema-model.faces.md) | output: modified (4 paths) |
| [model.mesh](changes/schema-model.mesh.md) | output: modified (1 paths) |
| [model.threads](changes/schema-model.threads.md) | output: modified (2 paths) |
| [motion.delete](changes/schema-motion.delete.md) | output: modified (1 paths) |
| [motion.export](changes/schema-motion.export.md) | output: modified (7 paths) |
| [motion.export\_animation](changes/schema-motion.export_animation.md) | output: modified (1 paths) |
| [motion.interference](changes/schema-motion.interference.md) | output: modified (2 paths) |
| [motion.list](changes/schema-motion.list.md) | output: modified (3 paths) |
| [motion.play](changes/schema-motion.play.md) | output: modified (8 paths) |
| [motion.plot](changes/schema-motion.plot.md) | output: modified (3 paths) |
| [motion.study](changes/schema-motion.study.md) | output: modified (1 paths) |
| [motion.trace](changes/schema-motion.trace.md) | output: modified (3 paths) |
| [motion.trace.edit](changes/schema-motion.trace.edit.md) | output: modified (1 paths) |
| [motion.trace.keep](changes/schema-motion.trace.keep.md) | input: modified (1 paths), output: modified (3 paths) |
| [note.add](changes/schema-note.add.md) | output: modified (1 paths) |
| [note.delete](changes/schema-note.delete.md) | output: modified (1 paths) |
| [note.list](changes/schema-note.list.md) | output: modified (2 paths) |
| [note.update](changes/schema-note.update.md) | output: modified (1 paths) |
| [occurrence.align](changes/schema-occurrence.align.md) | output: modified (1 paths) |
| [occurrence.bom\_type](changes/schema-occurrence.bom_type.md) | output: modified (1 paths) |
| [occurrence.copy](changes/schema-occurrence.copy.md) | output: modified (1 paths) |
| [occurrence.drag](changes/schema-occurrence.drag.md) | output: modified (1 paths) |
| [occurrence.ground](changes/schema-occurrence.ground.md) | output: modified (3 paths) |
| [occurrence.move](changes/schema-occurrence.move.md) | output: modified (1 paths) |
| [occurrence.properties](changes/schema-occurrence.properties.md) | output: modified (5 paths) |
| [panel.action](changes/schema-panel.action.md) | output: modified (15 paths) |
| [panel.activate](changes/schema-panel.activate.md) | output: modified (15 paths) |
| [panel.close](changes/schema-panel.close.md) | output: modified (15 paths) |
| [panel.collapse](changes/schema-panel.collapse.md) | output: modified (15 paths) |
| [panel.dismiss](changes/schema-panel.dismiss.md) | output: modified (15 paths) |
| [panel.float](changes/schema-panel.float.md) | output: modified (15 paths) |
| [panel.focus](changes/schema-panel.focus.md) | output: modified (15 paths) |
| [panel.focus.next](changes/schema-panel.focus.next.md) | output: modified (15 paths) |
| [panel.focus.previous](changes/schema-panel.focus.previous.md) | output: modified (15 paths) |
| [panel.list](changes/schema-panel.list.md) | output: modified (19 paths) |
| [panel.move](changes/schema-panel.move.md) | output: modified (15 paths) |
| [panel.move.next\_zone](changes/schema-panel.move.next_zone.md) | output: modified (15 paths) |
| [panel.native\_close](changes/schema-panel.native_close.md) | output: modified (15 paths) |
| [panel.open](changes/schema-panel.open.md) | output: modified (15 paths) |
| [panel.peek](changes/schema-panel.peek.md) | output: modified (15 paths) |
| [panel.popout](changes/schema-panel.popout.md) | output: modified (15 paths) |
| [panel.reset\_pair](changes/schema-panel.reset_pair.md) | output: modified (15 paths) |
| [panel.resize](changes/schema-panel.resize.md) | output: modified (15 paths) |
| [panel.resize\_pair](changes/schema-panel.resize_pair.md) | output: modified (15 paths) |
| [panel.sash.down](changes/schema-panel.sash.down.md) | output: modified (15 paths) |
| [panel.sash.left](changes/schema-panel.sash.left.md) | output: modified (15 paths) |
| [panel.sash.reset](changes/schema-panel.sash.reset.md) | output: modified (15 paths) |
| [panel.sash.right](changes/schema-panel.sash.right.md) | output: modified (15 paths) |
| [panel.sash.up](changes/schema-panel.sash.up.md) | output: modified (15 paths) |
| [panel.toggle](changes/schema-panel.toggle.md) | output: modified (15 paths) |
| [parameters.add](changes/schema-parameters.add.md) | output: modified (2 paths) |
| [parameters.change](changes/schema-parameters.change.md) | output: modified (6 paths) |
| [parameters.comment](changes/schema-parameters.comment.md) | output: modified (1 paths) |
| [parameters.complete](changes/schema-parameters.complete.md) | output: modified (2 paths) |
| [parameters.delete](changes/schema-parameters.delete.md) | output: modified (1 paths) |
| [parameters.export](changes/schema-parameters.export.md) | output: modified (1 paths) |
| [parameters.favorite](changes/schema-parameters.favorite.md) | output: modified (1 paths) |
| [parameters.graph](changes/schema-parameters.graph.md) | output: modified (1 paths) |
| [parameters.import](changes/schema-parameters.import.md) | output: modified (2 paths) |
| [parameters.list](changes/schema-parameters.list.md) | output: modified (2 paths) |
| [parameters.move](changes/schema-parameters.move.md) | output: modified (1 paths) |
| [parameters.rename](changes/schema-parameters.rename.md) | output: modified (1 paths) |
| [parameters.users](changes/schema-parameters.users.md) | output: modified (3 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | output: modified (1 paths) |
| [parts.insert](changes/schema-parts.insert.md) | output: modified (1 paths) |
| [parts.library](changes/schema-parts.library.md) | output: modified (2 paths) |
| [parts.resize](changes/schema-parts.resize.md) | output: modified (1 paths) |
| [parts.seats](changes/schema-parts.seats.md) | output: modified (3 paths) |
| [plastic.assign\_rule](changes/schema-plastic.assign_rule.md) | output: modified (1 paths) |
| [plastic.boss](changes/schema-plastic.boss.md) | output: modified (3 paths) |
| [plastic.lip](changes/schema-plastic.lip.md) | output: modified (3 paths) |
| [plastic.manage\_rules](changes/schema-plastic.manage_rules.md) | output: modified (5 paths) |
| [plastic.rest](changes/schema-plastic.rest.md) | output: modified (3 paths) |
| [plastic.rules](changes/schema-plastic.rules.md) | output: modified (5 paths) |
| [plastic.snap\_fit](changes/schema-plastic.snap_fit.md) | output: modified (3 paths) |
| [plugin.check](changes/schema-plugin.check.md) | output: modified (13 paths) |
| [plugin.grants](changes/schema-plugin.grants.md) | output: modified (4 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (46 paths) |
| [plugin.install](changes/schema-plugin.install.md) | input: modified (1 paths), output: modified (41 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (50 paths) |
| [plugin.remove](changes/schema-plugin.remove.md) | output: modified (1 paths) |
| [plugin.revoke](changes/schema-plugin.revoke.md) | output: modified (1 paths) |
| [plugin.run](changes/schema-plugin.run.md) | input: modified (4 paths), output: modified (7 paths) |
| [plugin.tools](changes/schema-plugin.tools.md) | output: modified (5 paths) |
| [pointcloud.delete](changes/schema-pointcloud.delete.md) | output: modified (1 paths) |
| [pointcloud.deviation](changes/schema-pointcloud.deviation.md) | output: modified (3 paths) |
| [pointcloud.edit](changes/schema-pointcloud.edit.md) | output: modified (1 paths) |
| [pointcloud.insert](changes/schema-pointcloud.insert.md) | input: modified (3 paths), output: modified (1 paths) |
| [pointcloud.list](changes/schema-pointcloud.list.md) | output: modified (5 paths) |
| [pointcloud.reload](changes/schema-pointcloud.reload.md) | output: modified (1 paths) |
| [render.aging.describe](changes/schema-render.aging.describe.md) | output: modified (1 paths) |
| [render.backends](changes/schema-render.backends.md) | output: modified (2 paths) |
| [render.batch](changes/schema-render.batch.md) | output: modified (1 paths) |
| [render.camera.fit](changes/schema-render.camera.fit.md) | output: modified (2 paths) |
| [render.camera.get](changes/schema-render.camera.get.md) | output: modified (2 paths) |
| [render.camera.set](changes/schema-render.camera.set.md) | output: modified (2 paths) |
| [render.cancel](changes/schema-render.cancel.md) | output: modified (7 paths) |
| [render.coat.bind](changes/schema-render.coat.bind.md) | output: modified (1 paths) |
| [render.coat.unbind](changes/schema-render.coat.unbind.md) | output: modified (1 paths) |
| [render.compare](changes/schema-render.compare.md) | output: modified (2 paths) |
| [render.compare.divider](changes/schema-render.compare.divider.md) | output: modified (1 paths) |
| [render.effects.describe](changes/schema-render.effects.describe.md) | output: modified (1 paths) |
| [render.environment.set](changes/schema-render.environment.set.md) | output: modified (1 paths) |
| [render.export](changes/schema-render.export.md) | output: modified (3 paths) |
| [render.hdr.inspect](changes/schema-render.hdr.inspect.md) | output: modified (1 paths) |
| [render.library.appearance.apply](changes/schema-render.library.appearance.apply.md) | output: modified (6 paths) |
| [render.library.describe](changes/schema-render.library.describe.md) | output: modified (5 paths) |
| [render.library.environment.apply](changes/schema-render.library.environment.apply.md) | output: modified (1 paths) |
| [render.library.list](changes/schema-render.library.list.md) | output: modified (3 paths) |
| [render.library.physical.prepare](changes/schema-render.library.physical.prepare.md) | output: modified (4 paths) |
| [render.library.preview](changes/schema-render.library.preview.md) | output: modified (1 paths) |
| [render.library.studio.apply](changes/schema-render.library.studio.apply.md) | output: modified (2 paths) |
| [render.library.studio.prepare](changes/schema-render.library.studio.prepare.md) | output: modified (4 paths) |
| [render.library.surface.bind](changes/schema-render.library.surface.bind.md) | output: modified (1 paths) |
| [render.library.surface.prepare](changes/schema-render.library.surface.prepare.md) | output: modified (2 paths) |
| [render.library.surface.unbind](changes/schema-render.library.surface.unbind.md) | output: modified (1 paths) |
| [render.library.targets](changes/schema-render.library.targets.md) | output: modified (5 paths) |
| [render.lights.add](changes/schema-render.lights.add.md) | output: modified (4 paths) |
| [render.lights.duplicate](changes/schema-render.lights.duplicate.md) | output: modified (4 paths) |
| [render.lights.list](changes/schema-render.lights.list.md) | output: modified (3 paths) |
| [render.lights.mute](changes/schema-render.lights.mute.md) | output: modified (1 paths) |
| [render.lights.remove](changes/schema-render.lights.remove.md) | output: modified (4 paths) |
| [render.lights.set](changes/schema-render.lights.set.md) | output: modified (4 paths) |
| [render.lights.solo](changes/schema-render.lights.solo.md) | output: modified (1 paths) |
| [render.optics.bind](changes/schema-render.optics.bind.md) | output: modified (1 paths) |
| [render.optics.unbind](changes/schema-render.optics.unbind.md) | output: modified (1 paths) |
| [render.output.size](changes/schema-render.output.size.md) | output: modified (1 paths) |
| [render.preflight](changes/schema-render.preflight.md) | output: modified (4 paths) |
| [render.preflight.copy](changes/schema-render.preflight.copy.md) | output: modified (1 paths) |
| [render.preset.apply](changes/schema-render.preset.apply.md) | output: modified (1 paths) |
| [render.preset.resolve](changes/schema-render.preset.resolve.md) | output: modified (1 paths) |
| [render.quality.prepare](changes/schema-render.quality.prepare.md) | output: modified (7 paths) |
| [render.result.close](changes/schema-render.result.close.md) | output: modified (2 paths) |
| [render.result.copy](changes/schema-render.result.copy.md) | output: modified (3 paths) |
| [render.result.discard](changes/schema-render.result.discard.md) | output: modified (1 paths) |
| [render.result.pin](changes/schema-render.result.pin.md) | output: modified (3 paths) |
| [render.result.regrade](changes/schema-render.result.regrade.md) | output: modified (5 paths) |
| [render.result.select](changes/schema-render.result.select.md) | output: modified (1 paths) |
| [render.result.view](changes/schema-render.result.view.md) | output: modified (2 paths) |
| [render.scene](changes/schema-render.scene.md) | output: modified (3 paths) |
| [render.settings.apply](changes/schema-render.settings.apply.md) | output: modified (2 paths) |
| [render.settings.capture\_hdr](changes/schema-render.settings.capture_hdr.md) | output: modified (2 paths) |
| [render.settings.get](changes/schema-render.settings.get.md) | output: modified (2 paths) |
| [render.settings.set](changes/schema-render.settings.set.md) | output: modified (1 paths) |
| [render.shot.duplicate](changes/schema-render.shot.duplicate.md) | output: modified (1 paths) |
| [render.shot.remove](changes/schema-render.shot.remove.md) | output: modified (1 paths) |
| [render.shot.rename](changes/schema-render.shot.rename.md) | output: modified (1 paths) |
| [render.stage.backdrop](changes/schema-render.stage.backdrop.md) | output: modified (1 paths) |
| [render.stage.clear](changes/schema-render.stage.clear.md) | output: modified (1 paths) |
| [render.stage.ground](changes/schema-render.stage.ground.md) | output: modified (1 paths) |
| [render.start](changes/schema-render.start.md) | output: modified (5 paths) |
| [render.status](changes/schema-render.status.md) | output: modified (7 paths) |
| [render.surface.import](changes/schema-render.surface.import.md) | output: modified (1 paths) |
| [render.texture.list](changes/schema-render.texture.list.md) | output: modified (2 paths) |
| [render.texture.remove](changes/schema-render.texture.remove.md) | output: modified (1 paths) |
| [select.all](changes/schema-select.all.md) | output: modified (1 paths) |
| [select.clear](changes/schema-select.clear.md) | output: modified (1 paths) |
| [select.filter](changes/schema-select.filter.md) | output: modified (1 paths) |
| [select.same\_look](changes/schema-select.same_look.md) | output: modified (1 paths) |
| [select.set](changes/schema-select.set.md) | output: modified (1 paths) |
| [select.sharp\_edges](changes/schema-select.sharp_edges.md) | output: modified (1 paths) |
| [selection.delete](changes/schema-selection.delete.md) | input: modified (3 paths), output: modified (7 paths) |
| [selection.get](changes/schema-selection.get.md) | output: modified (2 paths) |
| [settings.profile.apply](changes/schema-settings.profile.apply.md) | output: modified (1 paths) |
| [settings.profile.delete](changes/schema-settings.profile.delete.md) | output: modified (1 paths) |
| [settings.profile.export](changes/schema-settings.profile.export.md) | output: modified (1 paths) |
| [settings.profile.import](changes/schema-settings.profile.import.md) | output: modified (1 paths) |
| [settings.profile.list](changes/schema-settings.profile.list.md) | output: modified (1 paths) |
| [settings.profile.rename](changes/schema-settings.profile.rename.md) | output: modified (1 paths) |
| [settings.profile.save](changes/schema-settings.profile.save.md) | output: modified (1 paths) |
| [sheet.convert](changes/schema-sheet.convert.md) | output: modified (3 paths) |
| [sheet.export\_bend\_table](changes/schema-sheet.export_bend_table.md) | output: modified (1 paths) |
| [sheet.export\_dxf](changes/schema-sheet.export_dxf.md) | input: modified (2 paths), output: modified (2 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (1 paths), output: modified (3 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | input: modified (1 paths), output: modified (9 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | output: modified (3 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | output: modified (3 paths) |
| [sheet.manage\_rules](changes/schema-sheet.manage_rules.md) | output: modified (4 paths) |
| [sheet.measure\_body](changes/schema-sheet.measure_body.md) | output: modified (1 paths) |
| [sheet.path\_flange](changes/schema-sheet.path_flange.md) | output: modified (3 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | output: modified (3 paths) |
| [sheet.recognize](changes/schema-sheet.recognize.md) | output: modified (3 paths) |
| [sheet.refold](changes/schema-sheet.refold.md) | input: modified (2 paths), output: modified (3 paths) |
| [sheet.rule\_library](changes/schema-sheet.rule_library.md) | output: modified (3 paths) |
| [sheet.rules](changes/schema-sheet.rules.md) | output: modified (4 paths) |
| [sheet.unfold](changes/schema-sheet.unfold.md) | input: modified (2 paths), output: modified (3 paths) |
| [sketch.arc.center\_point](changes/schema-sketch.arc.center_point.md) | output: modified (2 paths) |
| [sketch.arc.tangent](changes/schema-sketch.arc.tangent.md) | output: modified (1 paths) |
| [sketch.arc.three\_point](changes/schema-sketch.arc.three_point.md) | output: modified (2 paths) |
| [sketch.arc3d](changes/schema-sketch.arc3d.md) | output: modified (2 paths) |
| [sketch.auto\_constrain](changes/schema-sketch.auto_constrain.md) | output: modified (1 paths) |
| [sketch.auto\_constrain\_from\_datum](changes/schema-sketch.auto_constrain_from_datum.md) | output: modified (1 paths) |
| [sketch.auto\_project](changes/schema-sketch.auto_project.md) | output: modified (1 paths) |
| [sketch.blend\_curve](changes/schema-sketch.blend_curve.md) | output: modified (1 paths) |
| [sketch.break](changes/schema-sketch.break.md) | output: modified (2 paths) |
| [sketch.break\_link](changes/schema-sketch.break_link.md) | output: modified (1 paths) |
| [sketch.cancel](changes/schema-sketch.cancel.md) | output: modified (4 paths) |
| [sketch.centerline](changes/schema-sketch.centerline.md) | output: modified (1 paths) |
| [sketch.chain](changes/schema-sketch.chain.md) | output: modified (1 paths) |
| [sketch.chamfer.distance\_angle](changes/schema-sketch.chamfer.distance_angle.md) | output: modified (2 paths) |
| [sketch.chamfer.equal\_distance](changes/schema-sketch.chamfer.equal_distance.md) | output: modified (2 paths) |
| [sketch.chamfer.two\_distance](changes/schema-sketch.chamfer.two_distance.md) | output: modified (2 paths) |
| [sketch.circle.center](changes/schema-sketch.circle.center.md) | output: modified (2 paths) |
| [sketch.circle.three\_point](changes/schema-sketch.circle.three_point.md) | output: modified (2 paths) |
| [sketch.circle.three\_tangent](changes/schema-sketch.circle.three_tangent.md) | output: modified (1 paths) |
| [sketch.circle.two\_point](changes/schema-sketch.circle.two_point.md) | output: modified (2 paths) |
| [sketch.circle.two\_tangent](changes/schema-sketch.circle.two_tangent.md) | output: modified (1 paths) |
| [sketch.conic](changes/schema-sketch.conic.md) | output: modified (1 paths) |
| [sketch.constrainer](changes/schema-sketch.constrainer.md) | output: modified (1 paths) |
| [sketch.constraint.along\_axis](changes/schema-sketch.constraint.along_axis.md) | output: modified (1 paths) |
| [sketch.constraint.coincident](changes/schema-sketch.constraint.coincident.md) | output: modified (3 paths) |
| [sketch.constraint.collinear](changes/schema-sketch.constraint.collinear.md) | output: modified (1 paths) |
| [sketch.constraint.concentric](changes/schema-sketch.constraint.concentric.md) | output: modified (1 paths) |
| [sketch.constraint.curvature](changes/schema-sketch.constraint.curvature.md) | output: modified (1 paths) |
| [sketch.constraint.equal](changes/schema-sketch.constraint.equal.md) | output: modified (3 paths) |
| [sketch.constraint.fix](changes/schema-sketch.constraint.fix.md) | output: modified (2 paths) |
| [sketch.constraint.horizontal\_vertical](changes/schema-sketch.constraint.horizontal_vertical.md) | output: modified (1 paths) |
| [sketch.constraint.midpoint](changes/schema-sketch.constraint.midpoint.md) | input: modified (3 paths), output: modified (1 paths) |
| [sketch.constraint.on\_plane](changes/schema-sketch.constraint.on_plane.md) | output: modified (1 paths) |
| [sketch.constraint.parallel](changes/schema-sketch.constraint.parallel.md) | output: modified (1 paths) |
| [sketch.constraint.perpendicular](changes/schema-sketch.constraint.perpendicular.md) | output: modified (1 paths) |
| [sketch.constraint.polygon](changes/schema-sketch.constraint.polygon.md) | output: modified (1 paths) |
| [sketch.constraint.symmetry](changes/schema-sketch.constraint.symmetry.md) | output: modified (1 paths) |
| [sketch.constraint.tangent](changes/schema-sketch.constraint.tangent.md) | output: modified (3 paths) |
| [sketch.construction](changes/schema-sketch.construction.md) | output: modified (2 paths) |
| [sketch.construction\_line](changes/schema-sketch.construction_line.md) | output: modified (2 paths) |
| [sketch.construction\_line.angle](changes/schema-sketch.construction_line.angle.md) | output: modified (2 paths) |
| [sketch.construction\_line.bisector](changes/schema-sketch.construction_line.bisector.md) | output: modified (2 paths) |
| [sketch.construction\_line.horizontal](changes/schema-sketch.construction_line.horizontal.md) | output: modified (2 paths) |
| [sketch.construction\_line.parallel](changes/schema-sketch.construction_line.parallel.md) | output: modified (2 paths) |
| [sketch.construction\_line.perpendicular](changes/schema-sketch.construction_line.perpendicular.md) | output: modified (2 paths) |
| [sketch.construction\_line.tangent\_at](changes/schema-sketch.construction_line.tangent_at.md) | output: modified (2 paths) |
| [sketch.construction\_line.tangent\_external](changes/schema-sketch.construction_line.tangent_external.md) | output: modified (2 paths) |
| [sketch.construction\_line.tangent\_two](changes/schema-sketch.construction_line.tangent_two.md) | output: modified (2 paths) |
| [sketch.construction\_line.vertical](changes/schema-sketch.construction_line.vertical.md) | output: modified (2 paths) |
| [sketch.copy](changes/schema-sketch.copy.md) | output: modified (2 paths) |
| [sketch.create](changes/schema-sketch.create.md) | input: modified (1 paths), output: modified (6 paths) |
| [sketch.cut](changes/schema-sketch.cut.md) | output: modified (2 paths) |
| [sketch.delete](changes/schema-sketch.delete.md) | output: modified (2 paths) |
| [sketch.dimension](changes/schema-sketch.dimension.md) | output: modified (1 paths) |
| [sketch.dimension\_text](changes/schema-sketch.dimension_text.md) | output: modified (2 paths) |
| [sketch.drag](changes/schema-sketch.drag.md) | output: modified (2 paths) |
| [sketch.drag\_end](changes/schema-sketch.drag_end.md) | output: modified (2 paths) |
| [sketch.draw.dimensioned](changes/schema-sketch.draw.dimensioned.md) | input: modified (2 paths), output: modified (1 paths) |
| [sketch.drawing\_bounds](changes/schema-sketch.drawing_bounds.md) | output: modified (2 paths) |
| [sketch.edit](changes/schema-sketch.edit.md) | input: modified (1 paths), output: modified (3 paths) |
| [sketch.edit\_text](changes/schema-sketch.edit_text.md) | output: modified (4 paths) |
| [sketch.ellipse](changes/schema-sketch.ellipse.md) | output: modified (1 paths) |
| [sketch.equation\_curve](changes/schema-sketch.equation_curve.md) | output: modified (1 paths) |
| [sketch.equation\_curve.edit](changes/schema-sketch.equation_curve.edit.md) | output: modified (1 paths) |
| [sketch.export\_dxf](changes/schema-sketch.export_dxf.md) | output: modified (2 paths) |
| [sketch.extend](changes/schema-sketch.extend.md) | output: modified (1 paths) |
| [sketch.fillet](changes/schema-sketch.fillet.md) | output: modified (2 paths) |
| [sketch.finish](changes/schema-sketch.finish.md) | output: modified (5 paths) |
| [sketch.finish\_auto\_constrain](changes/schema-sketch.finish_auto_constrain.md) | output: modified (1 paths) |
| [sketch.fit\_curves\_to\_section](changes/schema-sketch.fit_curves_to_section.md) | output: modified (1 paths) |
| [sketch.glyphs](changes/schema-sketch.glyphs.md) | output: modified (2 paths) |
| [sketch.include\_3d](changes/schema-sketch.include_3d.md) | output: modified (2 paths) |
| [sketch.infinite](changes/schema-sketch.infinite.md) | output: modified (1 paths) |
| [sketch.insert\_airfoil](changes/schema-sketch.insert_airfoil.md) | output: modified (3 paths) |
| [sketch.insert\_dxf](changes/schema-sketch.insert_dxf.md) | output: modified (3 paths) |
| [sketch.insert\_svg](changes/schema-sketch.insert_svg.md) | output: modified (3 paths) |
| [sketch.inspect](changes/schema-sketch.inspect.md) | output: modified (11 paths) |
| [sketch.intersect](changes/schema-sketch.intersect.md) | output: modified (2 paths) |
| [sketch.intersection\_curve](changes/schema-sketch.intersection_curve.md) | output: modified (1 paths) |
| [sketch.isoparametric\_curve](changes/schema-sketch.isoparametric_curve.md) | output: modified (1 paths) |
| [sketch.line](changes/schema-sketch.line.md) | output: modified (2 paths) |
| [sketch.line.midpoint](changes/schema-sketch.line.midpoint.md) | output: modified (1 paths) |
| [sketch.line3d](changes/schema-sketch.line3d.md) | output: modified (2 paths) |
| [sketch.loose\_ends](changes/schema-sketch.loose_ends.md) | output: modified (4 paths) |
| [sketch.loose\_ends.tie](changes/schema-sketch.loose_ends.tie.md) | output: modified (3 paths) |
| [sketch.mirror](changes/schema-sketch.mirror.md) | output: modified (2 paths) |
| [sketch.move](changes/schema-sketch.move.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.move3d](changes/schema-sketch.move3d.md) | output: modified (1 paths) |
| [sketch.move\_point](changes/schema-sketch.move_point.md) | output: modified (2 paths) |
| [sketch.move\_points](changes/schema-sketch.move_points.md) | output: modified (3 paths) |
| [sketch.offset](changes/schema-sketch.offset.md) | output: modified (3 paths) |
| [sketch.offset.break](changes/schema-sketch.offset.break.md) | output: modified (1 paths) |
| [sketch.options](changes/schema-sketch.options.md) | output: modified (4 paths) |
| [sketch.paste](changes/schema-sketch.paste.md) | output: modified (1 paths) |
| [sketch.pattern.circular](changes/schema-sketch.pattern.circular.md) | output: modified (2 paths) |
| [sketch.pattern.rectangular](changes/schema-sketch.pattern.rectangular.md) | output: modified (2 paths) |
| [sketch.point](changes/schema-sketch.point.md) | output: modified (2 paths) |
| [sketch.point.divide](changes/schema-sketch.point.divide.md) | output: modified (2 paths) |
| [sketch.point3d](changes/schema-sketch.point3d.md) | output: modified (2 paths) |
| [sketch.polygon.circumscribed](changes/schema-sketch.polygon.circumscribed.md) | input: modified (10 paths), output: modified (2 paths) |
| [sketch.polygon.edge](changes/schema-sketch.polygon.edge.md) | output: modified (2 paths) |
| [sketch.polygon.inscribed](changes/schema-sketch.polygon.inscribed.md) | output: modified (2 paths) |
| [sketch.project](changes/schema-sketch.project.md) | output: modified (2 paths) |
| [sketch.project\_to\_surface](changes/schema-sketch.project_to_surface.md) | output: modified (2 paths) |
| [sketch.rectangle.center](changes/schema-sketch.rectangle.center.md) | input: modified (7 paths), output: modified (4 paths) |
| [sketch.rectangle.rounded](changes/schema-sketch.rectangle.rounded.md) | input: modified (1 paths), output: modified (3 paths) |
| [sketch.rectangle.three\_point](changes/schema-sketch.rectangle.three_point.md) | output: modified (2 paths) |
| [sketch.rectangle.two\_point](changes/schema-sketch.rectangle.two_point.md) | input: modified (7 paths), output: modified (4 paths) |
| [sketch.redefine](changes/schema-sketch.redefine.md) | output: modified (3 paths) |
| [sketch.replace](changes/schema-sketch.replace.md) | output: modified (1 paths) |
| [sketch.scale](changes/schema-sketch.scale.md) | output: modified (1 paths) |
| [sketch.slot.arc\_center](changes/schema-sketch.slot.arc_center.md) | output: modified (1 paths) |
| [sketch.slot.arc\_three\_point](changes/schema-sketch.slot.arc_three_point.md) | output: modified (1 paths) |
| [sketch.slot.center\_point](changes/schema-sketch.slot.center_point.md) | output: modified (2 paths) |
| [sketch.slot.center\_to\_center](changes/schema-sketch.slot.center_to_center.md) | output: modified (2 paths) |
| [sketch.slot.overall](changes/schema-sketch.slot.overall.md) | output: modified (2 paths) |
| [sketch.snap](changes/schema-sketch.snap.md) | output: modified (2 paths) |
| [sketch.solve](changes/schema-sketch.solve.md) | output: modified (1 paths) |
| [sketch.spline.control\_knots](changes/schema-sketch.spline.control_knots.md) | output: modified (1 paths) |
| [sketch.spline.control\_point](changes/schema-sketch.spline.control_point.md) | output: modified (1 paths) |
| [sketch.spline.control\_point\_5](changes/schema-sketch.spline.control_point_5.md) | output: modified (1 paths) |
| [sketch.spline.fit\_point](changes/schema-sketch.spline.fit_point.md) | output: modified (1 paths) |
| [sketch.spline.handles](changes/schema-sketch.spline.handles.md) | output: modified (1 paths) |
| [sketch.spline.insert\_point](changes/schema-sketch.spline.insert_point.md) | output: modified (1 paths) |
| [sketch.spline.remove\_point](changes/schema-sketch.spline.remove_point.md) | output: modified (1 paths) |
| [sketch.spline.reset\_handles](changes/schema-sketch.spline.reset_handles.md) | output: modified (1 paths) |
| [sketch.spline.reverse](changes/schema-sketch.spline.reverse.md) | output: modified (1 paths) |
| [sketch.spline3d](changes/schema-sketch.spline3d.md) | output: modified (2 paths) |
| [sketch.spun\_profile](changes/schema-sketch.spun_profile.md) | output: modified (1 paths) |
| [sketch.text](changes/schema-sketch.text.md) | output: modified (2 paths) |
| [sketch.toggle\_diameter](changes/schema-sketch.toggle_diameter.md) | input: modified (2 paths), output: modified (1 paths) |
| [sketch.toggle\_driven](changes/schema-sketch.toggle_driven.md) | output: modified (1 paths) |
| [sketch.transform](changes/schema-sketch.transform.md) | output: modified (1 paths) |
| [sketch.trim](changes/schema-sketch.trim.md) | output: modified (3 paths) |
| [sketch.trim.path](changes/schema-sketch.trim.path.md) | output: modified (3 paths) |
| [solid.align](changes/schema-solid.align.md) | input: modified (1 paths), output: modified (3 paths) |
| [solid.boundary\_fill](changes/schema-solid.boundary_fill.md) | output: modified (3 paths) |
| [solid.bounding\_solid](changes/schema-solid.bounding_solid.md) | output: modified (3 paths) |
| [solid.box](changes/schema-solid.box.md) | output: modified (3 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | input: modified (8 paths), output: modified (3 paths) |
| [solid.chamfer](changes/schema-solid.chamfer.md) | output: modified (3 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (2 paths), output: modified (3 paths) |
| [solid.combine](changes/schema-solid.combine.md) | output: modified (3 paths) |
| [solid.cone](changes/schema-solid.cone.md) | output: modified (3 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | input: modified (6 paths), output: modified (3 paths) |
| [solid.draft](changes/schema-solid.draft.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | input: modified (1 paths), output: modified (3 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (1 paths), output: modified (3 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | output: modified (4 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | output: modified (3 paths) |
| [solid.move](changes/schema-solid.move.md) | output: modified (4 paths) |
| [solid.offset\_face](changes/schema-solid.offset_face.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | output: modified (4 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: modified (2 paths), output: modified (4 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: modified (10 paths), output: modified (4 paths) |
| [solid.pipe](changes/schema-solid.pipe.md) | output: modified (3 paths) |
| [solid.press\_pull](changes/schema-solid.press_pull.md) | output: modified (5 paths) |
| [solid.remove](changes/schema-solid.remove.md) | output: modified (3 paths) |
| [solid.replace\_face](changes/schema-solid.replace_face.md) | output: modified (3 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | output: modified (3 paths) |
| [solid.rib](changes/schema-solid.rib.md) | output: modified (3 paths) |
| [solid.scale](changes/schema-solid.scale.md) | output: modified (3 paths) |
| [solid.shell](changes/schema-solid.shell.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [solid.sphere](changes/schema-solid.sphere.md) | output: modified (3 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (3 paths), output: modified (3 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | output: modified (3 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (4 paths), output: modified (3 paths) |
| [solid.torus](changes/schema-solid.torus.md) | output: modified (3 paths) |
| [solid.web](changes/schema-solid.web.md) | output: modified (3 paths) |
| [storage.delete\_blob](changes/schema-storage.delete_blob.md) | output: modified (1 paths) |
| [storage.get](changes/schema-storage.get.md) | input: modified (2 paths), output: modified (9 paths) |
| [storage.list](changes/schema-storage.list.md) | output: modified (2 paths) |
| [storage.patch](changes/schema-storage.patch.md) | output: modified (1 paths) |
| [storage.set](changes/schema-storage.set.md) | output: modified (1 paths) |
| [surface.blend](changes/schema-surface.blend.md) | output: modified (3 paths) |
| [surface.boundary](changes/schema-surface.boundary.md) | output: modified (3 paths) |
| [surface.extend](changes/schema-surface.extend.md) | output: modified (3 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | output: modified (3 paths) |
| [surface.fair](changes/schema-surface.fair.md) | output: modified (3 paths) |
| [surface.loft](changes/schema-surface.loft.md) | output: modified (3 paths) |
| [surface.match](changes/schema-surface.match.md) | output: modified (3 paths) |
| [surface.offset](changes/schema-surface.offset.md) | output: modified (3 paths) |
| [surface.patch](changes/schema-surface.patch.md) | output: modified (4 paths) |
| [surface.reverse\_normal](changes/schema-surface.reverse_normal.md) | output: modified (3 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | output: modified (3 paths) |
| [surface.ruled](changes/schema-surface.ruled.md) | output: modified (3 paths) |
| [surface.stitch](changes/schema-surface.stitch.md) | output: modified (3 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | output: modified (3 paths) |
| [surface.thicken](changes/schema-surface.thicken.md) | output: modified (3 paths) |
| [surface.trim](changes/schema-surface.trim.md) | input: modified (1 paths), output: modified (3 paths) |
| [surface.unstitch](changes/schema-surface.unstitch.md) | output: modified (3 paths) |
| [surface.untrim](changes/schema-surface.untrim.md) | output: modified (3 paths) |
| [tab.view.activate](changes/schema-tab.view.activate.md) | input: modified (1 paths), output: modified (12 paths) |
| [tab.view.close](changes/schema-tab.view.close.md) | output: modified (12 paths) |
| [tab.view.duplicate](changes/schema-tab.view.duplicate.md) | output: modified (12 paths) |
| [tab.view.list](changes/schema-tab.view.list.md) | output: modified (12 paths) |
| [tab.view.move](changes/schema-tab.view.move.md) | output: modified (12 paths) |
| [tab.view.open](changes/schema-tab.view.open.md) | input: modified (3 paths), output: modified (12 paths) |
| [tab.view.rename](changes/schema-tab.view.rename.md) | output: modified (12 paths) |
| [tab.view.reopen](changes/schema-tab.view.reopen.md) | output: modified (12 paths) |
| [timeline.add](changes/schema-timeline.add.md) | output: modified (1 paths) |
| [timeline.compute\_all](changes/schema-timeline.compute_all.md) | output: modified (1 paths) |
| [timeline.copy](changes/schema-timeline.copy.md) | output: modified (1 paths) |
| [timeline.delete](changes/schema-timeline.delete.md) | output: modified (2 paths) |
| [timeline.dependents](changes/schema-timeline.dependents.md) | output: modified (1 paths) |
| [timeline.edit](changes/schema-timeline.edit.md) | output: modified (1 paths) |
| [timeline.export\_script](changes/schema-timeline.export_script.md) | output: modified (4 paths) |
| [timeline.group](changes/schema-timeline.group.md) | output: modified (1 paths) |
| [timeline.inspect](changes/schema-timeline.inspect.md) | output: modified (7 paths) |
| [timeline.move\_many](changes/schema-timeline.move_many.md) | output: modified (1 paths) |
| [timeline.move\_to\_group](changes/schema-timeline.move_to_group.md) | output: modified (1 paths) |
| [timeline.paste](changes/schema-timeline.paste.md) | output: modified (3 paths) |
| [timeline.play](changes/schema-timeline.play.md) | output: modified (1 paths) |
| [timeline.redefine](changes/schema-timeline.redefine.md) | input: modified (1 paths), output: modified (1 paths) |
| [timeline.rename](changes/schema-timeline.rename.md) | output: modified (1 paths) |
| [timeline.rename\_group](changes/schema-timeline.rename_group.md) | output: modified (1 paths) |
| [timeline.reorder](changes/schema-timeline.reorder.md) | output: modified (2 paths) |
| [timeline.reorder\_many](changes/schema-timeline.reorder_many.md) | output: modified (2 paths) |
| [timeline.roll\_to](changes/schema-timeline.roll_to.md) | output: modified (1 paths) |
| [timeline.rollback](changes/schema-timeline.rollback.md) | output: modified (1 paths) |
| [timeline.suppress](changes/schema-timeline.suppress.md) | output: modified (2 paths) |
| [timeline.ungroup](changes/schema-timeline.ungroup.md) | output: modified (1 paths) |
| [ui.assistant](changes/schema-ui.assistant.md) | output: modified (1 paths) |
| [ui.dialog\_ok](changes/schema-ui.dialog_ok.md) | output: modified (1 paths) |
| [ui.palette](changes/schema-ui.palette.md) | output: modified (1 paths) |
| [ui.toggle\_visibility](changes/schema-ui.toggle_visibility.md) | output: modified (1 paths) |
| [view.ambient\_occlusion](changes/schema-view.ambient_occlusion.md) | output: modified (1 paths) |
| [view.angle\_readout](changes/schema-view.angle_readout.md) | output: modified (1 paths) |
| [view.apply](changes/schema-view.apply.md) | output: modified (2 paths) |
| [view.back](changes/schema-view.back.md) | output: modified (2 paths) |
| [view.bottom](changes/schema-view.bottom.md) | output: modified (2 paths) |
| [view.delete](changes/schema-view.delete.md) | output: modified (1 paths) |
| [view.fit](changes/schema-view.fit.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [view.front](changes/schema-view.front.md) | output: modified (2 paths) |
| [view.graphics\_preset](changes/schema-view.graphics_preset.md) | output: modified (1 paths) |
| [view.grid](changes/schema-view.grid.md) | output: modified (1 paths) |
| [view.ground\_shadow](changes/schema-view.ground_shadow.md) | output: modified (1 paths) |
| [view.history\_layout](changes/schema-view.history_layout.md) | output: modified (1 paths) |
| [view.home](changes/schema-view.home.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [view.isometric](changes/schema-view.isometric.md) | output: modified (2 paths) |
| [view.layout](changes/schema-view.layout.md) | output: modified (1 paths) |
| [view.left](changes/schema-view.left.md) | output: modified (2 paths) |
| [view.list](changes/schema-view.list.md) | output: modified (2 paths) |
| [view.navigate](changes/schema-view.navigate.md) | output: modified (2 paths) |
| [view.navigation\_bar](changes/schema-view.navigation_bar.md) | output: modified (1 paths) |
| [view.navigator](changes/schema-view.navigator.md) | output: modified (1 paths) |
| [view.next\_tab](changes/schema-view.next_tab.md) | output: modified (1 paths) |
| [view.normal\_to](changes/schema-view.normal_to.md) | output: modified (2 paths) |
| [view.origin\_axes\_across\_view](changes/schema-view.origin_axes_across_view.md) | output: modified (1 paths) |
| [view.perspective](changes/schema-view.perspective.md) | output: modified (1 paths) |
| [view.pick](changes/schema-view.pick.md) | input: modified (3 paths), output: modified (1 paths) |
| [view.previous\_tab](changes/schema-view.previous_tab.md) | output: modified (1 paths) |
| [view.rename](changes/schema-view.rename.md) | output: modified (1 paths) |
| [view.render\_browser](changes/schema-view.render_browser.md) | output: modified (2 paths) |
| [view.render\_dock](changes/schema-view.render_dock.md) | output: modified (1 paths) |
| [view.render\_focus](changes/schema-view.render_focus.md) | output: modified (1 paths) |
| [view.render\_frame](changes/schema-view.render_frame.md) | output: modified (1 paths) |
| [view.render\_inspector](changes/schema-view.render_inspector.md) | output: modified (1 paths) |
| [view.render\_live](changes/schema-view.render_live.md) | output: modified (1 paths) |
| [view.render\_select](changes/schema-view.render_select.md) | output: modified (1 paths) |
| [view.render\_stage](changes/schema-view.render_stage.md) | input: introduced (1 paths), output: introduced (1 paths) |
| [view.ribbon\_tabs\_only](changes/schema-view.ribbon_tabs_only.md) | output: modified (1 paths) |
| [view.right](changes/schema-view.right.md) | output: modified (2 paths) |
| [view.save](changes/schema-view.save.md) | output: modified (1 paths) |
| [view.shots\_strip](changes/schema-view.shots_strip.md) | output: modified (1 paths) |
| [view.spin](changes/schema-view.spin.md) | output: modified (1 paths) |
| [view.status\_details](changes/schema-view.status_details.md) | output: modified (7 paths) |
| [view.status\_items](changes/schema-view.status_items.md) | output: modified (5 paths) |
| [view.tool](changes/schema-view.tool.md) | output: modified (1 paths) |
| [view.tool.zoom](changes/schema-view.tool.zoom.md) | output: modified (1 paths) |
| [view.top](changes/schema-view.top.md) | output: modified (2 paths) |
| [view.visual\_style](changes/schema-view.visual_style.md) | output: modified (1 paths) |
