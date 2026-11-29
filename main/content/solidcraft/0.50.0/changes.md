{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.50.0",
  "title": "SolidCraft 0.50.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.50.0/changes-from-0.49.0.json)

## Registry changes from 0.49.0

44 added · 0 removed · 72 changed · 814 unchanged.

### Registry: added (44)

| Command | Change summary |
| --- | --- |
| [browser.isolate](changes/registry-browser.isolate.md) | New native record |
| [browser.unisolate](changes/registry-browser.unisolate.md) | New native record |
| [drawing.auto\_center\_mark.exclude](changes/registry-drawing.auto_center_mark.exclude.md) | New native record |
| [drawing.auto\_center\_mark.include](changes/registry-drawing.auto_center_mark.include.md) | New native record |
| [drawing.auto\_center\_mark.inspect](changes/registry-drawing.auto_center_mark.inspect.md) | New native record |
| [drawing.auto\_center\_mark.set](changes/registry-drawing.auto_center_mark.set.md) | New native record |
| [drawing.balloon.delete](changes/registry-drawing.balloon.delete.md) | New native record |
| [drawing.center\_line.add](changes/registry-drawing.center_line.add.md) | New native record |
| [drawing.center\_line.edit](changes/registry-drawing.center_line.edit.md) | New native record |
| [drawing.center\_line.inspect](changes/registry-drawing.center_line.inspect.md) | New native record |
| [drawing.center\_line.remove](changes/registry-drawing.center_line.remove.md) | New native record |
| [drawing.center\_mark.add](changes/registry-drawing.center_mark.add.md) | New native record |
| [drawing.center\_mark.edit](changes/registry-drawing.center_mark.edit.md) | New native record |
| [drawing.center\_mark.inspect](changes/registry-drawing.center_mark.inspect.md) | New native record |
| [drawing.center\_mark.remove](changes/registry-drawing.center_mark.remove.md) | New native record |
| [drawing.note.delete](changes/registry-drawing.note.delete.md) | New native record |
| [file.export\_mjcf](changes/registry-file.export_mjcf.md) | New native record |
| [inspect.section.delete](changes/registry-inspect.section.delete.md) | New native record |
| [inspect.section.list](changes/registry-inspect.section.list.md) | New native record |
| [inspect.section.rename](changes/registry-inspect.section.rename.md) | New native record |
| [inspect.section.save](changes/registry-inspect.section.save.md) | New native record |
| [inspect.section.show](changes/registry-inspect.section.show.md) | New native record |
| [pulley.insert](changes/registry-pulley.insert.md) | New native record |
| [select.boundary](changes/registry-select.boundary.md) | New native record |
| [select.edge\_loop](changes/registry-select.edge_loop.md) | New native record |
| [sketch.create3d](changes/registry-sketch.create3d.md) | New native record |
| [sketch.freeze\_link](changes/registry-sketch.freeze_link.md) | New native record |
| [sketch.link\_visibility](changes/registry-sketch.link_visibility.md) | New native record |
| [sketch.merge\_lines](changes/registry-sketch.merge_lines.md) | New native record |
| [sketch.references](changes/registry-sketch.references.md) | New native record |
| [sketch.remove\_link](changes/registry-sketch.remove_link.md) | New native record |
| [sketch.repair\_link](changes/registry-sketch.repair_link.md) | New native record |
| [sketch.resume\_link](changes/registry-sketch.resume_link.md) | New native record |
| [sketch.spline.control\_polygon](changes/registry-sketch.spline.control_polygon.md) | New native record |
| [sketch.update\_references](changes/registry-sketch.update_references.md) | New native record |
| [solid.dome](changes/registry-solid.dome.md) | New native record |
| [surface.midsurface](changes/registry-surface.midsurface.md) | New native record |
| [surface.midsurface\_analyze](changes/registry-surface.midsurface_analyze.md) | New native record |
| [view.isolate\_others](changes/registry-view.isolate_others.md) | New native record |
| [view.parts\_library](changes/registry-view.parts_library.md) | New native record |
| [view.plane\_size](changes/registry-view.plane_size.md) | New native record |
| [view.reset\_home](changes/registry-view.reset_home.md) | New native record |
| [view.scale\_bar](changes/registry-view.scale_bar.md) | New native record |
| [view.set\_home](changes/registry-view.set_home.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (72)

| Command | Change summary |
| --- | --- |
| [assembly.bom](changes/registry-assembly.bom.md) | params |
| [browser.visibility](changes/registry-browser.visibility.md) | params |
| [canvas.to\_sketch](changes/registry-canvas.to_sketch.md) | params |
| [component.break\_link](changes/registry-component.break_link.md) | params |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [component.links](changes/registry-component.links.md) | params |
| [component.metadata](changes/registry-component.metadata.md) | params |
| [component.metadata.set](changes/registry-component.metadata.set.md) | params |
| [component.relink](changes/registry-component.relink.md) | params |
| [component.update\_links](changes/registry-component.update_links.md) | params |
| [construct.plane.tangent](changes/registry-construct.plane.tangent.md) | params |
| [doc.open](changes/registry-doc.open.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.dimension.add](changes/registry-drawing.dimension.add.md) | params |
| [drawing.export](changes/registry-drawing.export.md) | params |
| [drawing.properties](changes/registry-drawing.properties.md) | params |
| [drawing.scene](changes/registry-drawing.scene.md) | params |
| [drawing.sheet.delete](changes/registry-drawing.sheet.delete.md) | params |
| [drawing.status](changes/registry-drawing.status.md) | params |
| [drawing.view.copy\_to\_sheet](changes/registry-drawing.view.copy_to_sheet.md) | params |
| [drawing.view.inspect](changes/registry-drawing.view.inspect.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_3mf](changes/registry-file.export_3mf.md) | params |
| [file.export\_obj](changes/registry-file.export_obj.md) | params |
| [file.export\_sdf](changes/registry-file.export_sdf.md) | params |
| [file.export\_stl](changes/registry-file.export_stl.md) | params |
| [file.export\_urdf](changes/registry-file.export_urdf.md) | params |
| [file.export\_urdf\_options](changes/registry-file.export_urdf_options.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [file.send\_to\_slicer](changes/registry-file.send_to_slicer.md) | params |
| [frame.member](changes/registry-frame.member.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [inspect.measure](changes/registry-inspect.measure.md) | params |
| [parts.insert](changes/registry-parts.insert.md) | params |
| [parts.resize](changes/registry-parts.resize.md) | params |
| [plugin.remove](changes/registry-plugin.remove.md) | params |
| [selection.delete](changes/registry-selection.delete.md) | params |
| [sheet.flange](changes/registry-sheet.flange.md) | params |
| [sheet.manage\_rules](changes/registry-sheet.manage_rules.md) | params |
| [sketch.constraint.coincident](changes/registry-sketch.constraint.coincident.md) | params |
| [sketch.constraint.collinear](changes/registry-sketch.constraint.collinear.md) | params |
| [sketch.constraint.on\_plane](changes/registry-sketch.constraint.on_plane.md) | params |
| [sketch.constraint.parallel](changes/registry-sketch.constraint.parallel.md) | params |
| [sketch.constraint.perpendicular](changes/registry-sketch.constraint.perpendicular.md) | params |
| [sketch.delete](changes/registry-sketch.delete.md) | params |
| [sketch.dimension](changes/registry-sketch.dimension.md) | params |
| [sketch.equation\_curve](changes/registry-sketch.equation_curve.md) | params |
| [sketch.equation\_curve.edit](changes/registry-sketch.equation_curve.edit.md) | params |
| [sketch.fillet](changes/registry-sketch.fillet.md) | params |
| [sketch.include\_3d](changes/registry-sketch.include_3d.md) | params |
| [sketch.intersect](changes/registry-sketch.intersect.md) | params |
| [sketch.options](changes/registry-sketch.options.md) | params |
| [sketch.project](changes/registry-sketch.project.md) | params |
| [sketch.redefine](changes/registry-sketch.redefine.md) | params |
| [sketch.spline.control\_point](changes/registry-sketch.spline.control_point.md) | params |
| [sketch.spline.control\_point\_5](changes/registry-sketch.spline.control_point_5.md) | params |
| [solid.coil](changes/registry-solid.coil.md) | params |
| [solid.combine](changes/registry-solid.combine.md) | params |
| [solid.emboss](changes/registry-solid.emboss.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.loft](changes/registry-solid.loft.md) | params |
| [solid.thread](changes/registry-solid.thread.md) | params |
| [surface.extend](changes/registry-surface.extend.md) | params |
| [surface.extrude](changes/registry-surface.extrude.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [surface.offset](changes/registry-surface.offset.md) | params |
| [surface.revolve](changes/registry-surface.revolve.md) | params |
| [surface.ruled](changes/registry-surface.ruled.md) | params |
| [surface.sweep](changes/registry-surface.sweep.md) | params |
| [surface.trim](changes/registry-surface.trim.md) | params |
| [view.navigate](changes/registry-view.navigate.md) | params |
| [view.pick](changes/registry-view.pick.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.50.0/schema-changes-from-0.49.0.json)

## Typed schema changes from 0.49.0

44 added · 0 removed · 81 changed · 805 unchanged.

### Typed schema: added (44)

| Command | Change summary |
| --- | --- |
| [browser.isolate](changes/schema-browser.isolate.md) | New native record |
| [browser.unisolate](changes/schema-browser.unisolate.md) | New native record |
| [drawing.auto\_center\_mark.exclude](changes/schema-drawing.auto_center_mark.exclude.md) | New native record |
| [drawing.auto\_center\_mark.include](changes/schema-drawing.auto_center_mark.include.md) | New native record |
| [drawing.auto\_center\_mark.inspect](changes/schema-drawing.auto_center_mark.inspect.md) | New native record |
| [drawing.auto\_center\_mark.set](changes/schema-drawing.auto_center_mark.set.md) | New native record |
| [drawing.balloon.delete](changes/schema-drawing.balloon.delete.md) | New native record |
| [drawing.center\_line.add](changes/schema-drawing.center_line.add.md) | New native record |
| [drawing.center\_line.edit](changes/schema-drawing.center_line.edit.md) | New native record |
| [drawing.center\_line.inspect](changes/schema-drawing.center_line.inspect.md) | New native record |
| [drawing.center\_line.remove](changes/schema-drawing.center_line.remove.md) | New native record |
| [drawing.center\_mark.add](changes/schema-drawing.center_mark.add.md) | New native record |
| [drawing.center\_mark.edit](changes/schema-drawing.center_mark.edit.md) | New native record |
| [drawing.center\_mark.inspect](changes/schema-drawing.center_mark.inspect.md) | New native record |
| [drawing.center\_mark.remove](changes/schema-drawing.center_mark.remove.md) | New native record |
| [drawing.note.delete](changes/schema-drawing.note.delete.md) | New native record |
| [file.export\_mjcf](changes/schema-file.export_mjcf.md) | New native record |
| [inspect.section.delete](changes/schema-inspect.section.delete.md) | New native record |
| [inspect.section.list](changes/schema-inspect.section.list.md) | New native record |
| [inspect.section.rename](changes/schema-inspect.section.rename.md) | New native record |
| [inspect.section.save](changes/schema-inspect.section.save.md) | New native record |
| [inspect.section.show](changes/schema-inspect.section.show.md) | New native record |
| [pulley.insert](changes/schema-pulley.insert.md) | New native record |
| [select.boundary](changes/schema-select.boundary.md) | New native record |
| [select.edge\_loop](changes/schema-select.edge_loop.md) | New native record |
| [sketch.create3d](changes/schema-sketch.create3d.md) | New native record |
| [sketch.freeze\_link](changes/schema-sketch.freeze_link.md) | New native record |
| [sketch.link\_visibility](changes/schema-sketch.link_visibility.md) | New native record |
| [sketch.merge\_lines](changes/schema-sketch.merge_lines.md) | New native record |
| [sketch.references](changes/schema-sketch.references.md) | New native record |
| [sketch.remove\_link](changes/schema-sketch.remove_link.md) | New native record |
| [sketch.repair\_link](changes/schema-sketch.repair_link.md) | New native record |
| [sketch.resume\_link](changes/schema-sketch.resume_link.md) | New native record |
| [sketch.spline.control\_polygon](changes/schema-sketch.spline.control_polygon.md) | New native record |
| [sketch.update\_references](changes/schema-sketch.update_references.md) | New native record |
| [solid.dome](changes/schema-solid.dome.md) | New native record |
| [surface.midsurface](changes/schema-surface.midsurface.md) | New native record |
| [surface.midsurface\_analyze](changes/schema-surface.midsurface_analyze.md) | New native record |
| [view.isolate\_others](changes/schema-view.isolate_others.md) | New native record |
| [view.parts\_library](changes/schema-view.parts_library.md) | New native record |
| [view.plane\_size](changes/schema-view.plane_size.md) | New native record |
| [view.reset\_home](changes/schema-view.reset_home.md) | New native record |
| [view.scale\_bar](changes/schema-view.scale_bar.md) | New native record |
| [view.set\_home](changes/schema-view.set_home.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (81)

| Command | Change summary |
| --- | --- |
| [assembly.bom](changes/schema-assembly.bom.md) | output: modified (2 paths) |
| [browser.toggle\_planes](changes/schema-browser.toggle_planes.md) | input: modified (1 paths) |
| [browser.toggle\_reference](changes/schema-browser.toggle_reference.md) | input: modified (1 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | input: modified (2 paths) |
| [canvas.to\_sketch](changes/schema-canvas.to_sketch.md) | input: modified (4 paths) |
| [component.capture\_position](changes/schema-component.capture_position.md) | input: modified (3 paths), output: modified (1 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (2 paths) |
| [component.links](changes/schema-component.links.md) | output: modified (2 paths) |
| [component.metadata](changes/schema-component.metadata.md) | output: modified (2 paths) |
| [component.metadata.set](changes/schema-component.metadata.set.md) | input: modified (1 paths) |
| [component.relink](changes/schema-component.relink.md) | input: modified (2 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | input: modified (2 paths) |
| [doc.open](changes/schema-doc.open.md) | input: modified (7 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (2 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (2 paths) |
| [drawing.export](changes/schema-drawing.export.md) | input: modified (2 paths), output: modified (2 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (2 paths) |
| [drawing.scene](changes/schema-drawing.scene.md) | output: modified (3 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (2 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (5 paths), output: modified (2 paths) |
| [file.export\_3mf](changes/schema-file.export_3mf.md) | input: modified (1 paths) |
| [file.export\_obj](changes/schema-file.export_obj.md) | input: modified (1 paths) |
| [file.export\_sdf](changes/schema-file.export_sdf.md) | input: modified (1 paths) |
| [file.export\_stl](changes/schema-file.export_stl.md) | input: modified (1 paths) |
| [file.export\_urdf](changes/schema-file.export_urdf.md) | input: modified (3 paths) |
| [file.export\_urdf\_options](changes/schema-file.export_urdf_options.md) | input: modified (3 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | output: modified (2 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (2 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | output: modified (2 paths) |
| [inspect.interference](changes/schema-inspect.interference.md) | output: modified (2 paths) |
| [inspect.measure](changes/schema-inspect.measure.md) | input: modified (3 paths) |
| [model.threads](changes/schema-model.threads.md) | output: modified (2 paths) |
| [parts.fastener](changes/schema-parts.fastener.md) | input: modified (1 paths), output: modified (1 paths) |
| [parts.insert](changes/schema-parts.insert.md) | input: modified (1 paths), output: modified (1 paths) |
| [parts.library](changes/schema-parts.library.md) | output: modified (2 paths) |
| [parts.resize](changes/schema-parts.resize.md) | input: modified (1 paths), output: modified (1 paths) |
| [plugin.check](changes/schema-plugin.check.md) | output: modified (6 paths) |
| [plugin.edit](changes/schema-plugin.edit.md) | output: modified (3 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (32 paths) |
| [plugin.install](changes/schema-plugin.install.md) | output: modified (11 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (30 paths) |
| [plugin.remove](changes/schema-plugin.remove.md) | input: modified (1 paths) |
| [plugin.run](changes/schema-plugin.run.md) | output: modified (3 paths) |
| [selection.delete](changes/schema-selection.delete.md) | input: modified (1 paths), output: modified (2 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | input: modified (5 paths) |
| [sheet.manage\_rules](changes/schema-sheet.manage_rules.md) | input: modified (2 paths), output: modified (4 paths) |
| [sheet.rules](changes/schema-sheet.rules.md) | output: modified (4 paths) |
| [sketch.constraint.fix](changes/schema-sketch.constraint.fix.md) | output: modified (1 paths) |
| [sketch.constraint.on\_plane](changes/schema-sketch.constraint.on_plane.md) | input: modified (5 paths) |
| [sketch.constraint.parallel](changes/schema-sketch.constraint.parallel.md) | input: modified (7 paths) |
| [sketch.delete](changes/schema-sketch.delete.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.dimension](changes/schema-sketch.dimension.md) | input: modified (2 paths) |
| [sketch.equation\_curve](changes/schema-sketch.equation_curve.md) | input: modified (1 paths) |
| [sketch.fillet](changes/schema-sketch.fillet.md) | input: modified (1 paths) |
| [sketch.include\_3d](changes/schema-sketch.include_3d.md) | input: modified (1 paths) |
| [sketch.intersect](changes/schema-sketch.intersect.md) | input: modified (1 paths) |
| [sketch.options](changes/schema-sketch.options.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.project](changes/schema-sketch.project.md) | input: modified (1 paths) |
| [sketch.spline.control\_point](changes/schema-sketch.spline.control_point.md) | input: modified (1 paths) |
| [sketch.spline.control\_point\_5](changes/schema-sketch.spline.control_point_5.md) | input: modified (1 paths) |
| [solid.boundary\_fill](changes/schema-solid.boundary_fill.md) | input: modified (1 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (9 paths) |
| [solid.combine](changes/schema-solid.combine.md) | input: modified (9 paths) |
| [solid.cone](changes/schema-solid.cone.md) | input: modified (6 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | input: modified (4 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (2 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | input: modified (1 paths) |
| [solid.scale](changes/schema-solid.scale.md) | input: modified (9 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | input: modified (1 paths) |
| [surface.extend](changes/schema-surface.extend.md) | input: modified (3 paths) |
| [surface.extrude](changes/schema-surface.extrude.md) | input: modified (9 paths) |
| [surface.loft](changes/schema-surface.loft.md) | input: modified (1 paths) |
| [surface.offset](changes/schema-surface.offset.md) | input: modified (1 paths) |
| [surface.revolve](changes/schema-surface.revolve.md) | input: modified (2 paths) |
| [surface.ruled](changes/schema-surface.ruled.md) | input: modified (1 paths) |
| [surface.sweep](changes/schema-surface.sweep.md) | input: modified (1 paths) |
| [surface.trim](changes/schema-surface.trim.md) | input: modified (2 paths) |
| [view.navigate](changes/schema-view.navigate.md) | input: modified (2 paths) |
| [view.pick](changes/schema-view.pick.md) | output: modified (1 paths) |
| [view.status\_details](changes/schema-view.status_details.md) | output: modified (2 paths) |
| [view.status\_items](changes/schema-view.status_items.md) | output: modified (2 paths) |
