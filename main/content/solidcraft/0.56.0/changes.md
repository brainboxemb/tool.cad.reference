{
  "referenceBackend": "solidcraft",
  "referenceKind": "changes",
  "referenceVersion": "0.56.0",
  "title": "SolidCraft 0.56.0 changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes.html"
}

Registry and typed metadata changes are not a compatibility classification.

[Exact registry JSON diff](../../../solidcraft/0.56.0/changes-from-0.54.1.json)

## Registry changes from 0.54.1

50 added · 0 removed · 69 changed · 959 unchanged.

### Registry: added (50)

| Command | Change summary |
| --- | --- |
| [component.set\_color](changes/registry-component.set_color.md) | New native record |
| [component.set\_link\_parameters](changes/registry-component.set_link_parameters.md) | New native record |
| [drawing.gdt.choices](changes/registry-drawing.gdt.choices.md) | New native record |
| [drawing.gdt.datum.add](changes/registry-drawing.gdt.datum.add.md) | New native record |
| [drawing.gdt.datum.edit](changes/registry-drawing.gdt.datum.edit.md) | New native record |
| [drawing.gdt.datum.inspect](changes/registry-drawing.gdt.datum.inspect.md) | New native record |
| [drawing.gdt.datum.remove](changes/registry-drawing.gdt.datum.remove.md) | New native record |
| [drawing.gdt.frame.add](changes/registry-drawing.gdt.frame.add.md) | New native record |
| [drawing.gdt.frame.edit](changes/registry-drawing.gdt.frame.edit.md) | New native record |
| [drawing.gdt.frame.inspect](changes/registry-drawing.gdt.frame.inspect.md) | New native record |
| [drawing.gdt.frame.remove](changes/registry-drawing.gdt.frame.remove.md) | New native record |
| [drawing.gdt.standard](changes/registry-drawing.gdt.standard.md) | New native record |
| [drawing.hardware\_callout.add](changes/registry-drawing.hardware_callout.add.md) | New native record |
| [drawing.object.move](changes/registry-drawing.object.move.md) | New native record |
| [drawing.symbol.place](changes/registry-drawing.symbol.place.md) | New native record |
| [drawing.symbol.placed.delete](changes/registry-drawing.symbol.placed.delete.md) | New native record |
| [drawing.symbol.placed.edit](changes/registry-drawing.symbol.placed.edit.md) | New native record |
| [drawing.symbol.placed.inspect](changes/registry-drawing.symbol.placed.inspect.md) | New native record |
| [file.save\_all](changes/registry-file.save_all.md) | New native record |
| [file.verify\_export](changes/registry-file.verify_export.md) | New native record |
| [frame.end\_plate](changes/registry-frame.end_plate.md) | New native record |
| [frame.end\_plate.inspect](changes/registry-frame.end_plate.inspect.md) | New native record |
| [gear.edit](changes/registry-gear.edit.md) | New native record |
| [gear.insert](changes/registry-gear.insert.md) | New native record |
| [generator.check](changes/registry-generator.check.md) | New native record |
| [generator.code](changes/registry-generator.code.md) | New native record |
| [generator.insert](changes/registry-generator.insert.md) | New native record |
| [generator.list](changes/registry-generator.list.md) | New native record |
| [generator.parse](changes/registry-generator.parse.md) | New native record |
| [generator.template](changes/registry-generator.template.md) | New native record |
| [inspect.overhang](changes/registry-inspect.overhang.md) | New native record |
| [inspect.overhang.report](changes/registry-inspect.overhang.report.md) | New native record |
| [inspect.thickness](changes/registry-inspect.thickness.md) | New native record |
| [named\_selection.apply](changes/registry-named_selection.apply.md) | New native record |
| [named\_selection.delete](changes/registry-named_selection.delete.md) | New native record |
| [named\_selection.list](changes/registry-named_selection.list.md) | New native record |
| [named\_selection.rename](changes/registry-named_selection.rename.md) | New native record |
| [named\_selection.save](changes/registry-named_selection.save.md) | New native record |
| [named\_selection.update](changes/registry-named_selection.update.md) | New native record |
| [parameters.name\_driven](changes/registry-parameters.name_driven.md) | New native record |
| [route.check](changes/registry-route.check.md) | New native record |
| [select.parallel\_edges](changes/registry-select.parallel_edges.md) | New native record |
| [sheet.jog](changes/registry-sheet.jog.md) | New native record |
| [sketch.group.close](changes/registry-sketch.group.close.md) | New native record |
| [sketch.group.make](changes/registry-sketch.group.make.md) | New native record |
| [sketch.group.open](changes/registry-sketch.group.open.md) | New native record |
| [sketch.group.properties](changes/registry-sketch.group.properties.md) | New native record |
| [sketch.group.ungroup](changes/registry-sketch.group.ungroup.md) | New native record |
| [solid.loft.handles](changes/registry-solid.loft.handles.md) | New native record |
| [surface.loft.handles](changes/registry-surface.loft.handles.md) | New native record |

### Registry: removed (0)

None.

### Registry: changed (69)

| Command | Change summary |
| --- | --- |
| [browser.collapse\_all](changes/registry-browser.collapse_all.md) | params, shortcut |
| [browser.expand\_all](changes/registry-browser.expand_all.md) | params, shortcut |
| [browser.find](changes/registry-browser.find.md) | params |
| [browser.visibility](changes/registry-browser.visibility.md) | params |
| [canvas.to\_sketch](changes/registry-canvas.to_sketch.md) | params |
| [component.insert\_design](changes/registry-component.insert_design.md) | params |
| [component.metadata.set](changes/registry-component.metadata.set.md) | params |
| [component.relink](changes/registry-component.relink.md) | params |
| [construct.plane.at\_angle](changes/registry-construct.plane.at_angle.md) | params |
| [construct.plane.offset](changes/registry-construct.plane.offset.md) | params |
| [diagnostics.report\_issue](changes/registry-diagnostics.report_issue.md) | params |
| [document.metadata.set](changes/registry-document.metadata.set.md) | params |
| [drawing.check](changes/registry-drawing.check.md) | params |
| [drawing.datum](changes/registry-drawing.datum.md) | disabled\_reason, label, panel, planned, tab |
| [drawing.export](changes/registry-drawing.export.md) | params |
| [drawing.gdt](changes/registry-drawing.gdt.md) | disabled\_reason, label, panel, planned |
| [drawing.inspect](changes/registry-drawing.inspect.md) | params |
| [drawing.note.inspect](changes/registry-drawing.note.inspect.md) | params |
| [drawing.set](changes/registry-drawing.set.md) | params |
| [drawing.symbol.delete](changes/registry-drawing.symbol.delete.md) | params |
| [drawing.table.edit](changes/registry-drawing.table.edit.md) | params |
| [drawing.template.save](changes/registry-drawing.template.save.md) | params |
| [drawing.view.auxiliary](changes/registry-drawing.view.auxiliary.md) | params |
| [drawing.view.base](changes/registry-drawing.view.base.md) | params |
| [drawing.view.flat](changes/registry-drawing.view.flat.md) | params |
| [drawing.view.snapshot](changes/registry-drawing.view.snapshot.md) | params |
| [drawing.view.standard](changes/registry-drawing.view.standard.md) | params |
| [file.export](changes/registry-file.export.md) | params |
| [file.export\_sdf](changes/registry-file.export_sdf.md) | params |
| [file.export\_step](changes/registry-file.export_step.md) | params |
| [file.insert\_step](changes/registry-file.insert_step.md) | params |
| [file.move](changes/registry-file.move.md) | params |
| [file.save](changes/registry-file.save.md) | params |
| [file.save\_as](changes/registry-file.save_as.md) | params |
| [file.send\_to\_slicer](changes/registry-file.send_to_slicer.md) | params |
| [inspect.analysis](changes/registry-inspect.analysis.md) | params |
| [inspect.center\_of\_mass](changes/registry-inspect.center_of_mass.md) | params |
| [inspect.clearance](changes/registry-inspect.clearance.md) | params |
| [inspect.machinability](changes/registry-inspect.machinability.md) | params |
| [inspect.section](changes/registry-inspect.section.md) | params |
| [inspect.section.save](changes/registry-inspect.section.save.md) | params |
| [inspect.section.show](changes/registry-inspect.section.show.md) | params |
| [inspect.socket\_reach](changes/registry-inspect.socket_reach.md) | panel, params, tab |
| [joint.edit](changes/registry-joint.edit.md) | params |
| [joint.reach](changes/registry-joint.reach.md) | params |
| [mesh.convert](changes/registry-mesh.convert.md) | params |
| [plugin.install](changes/registry-plugin.install.md) | params |
| [selection.delete](changes/registry-selection.delete.md) | params |
| [sheet.convert](changes/registry-sheet.convert.md) | params |
| [sheet.flat\_pattern](changes/registry-sheet.flat_pattern.md) | params |
| [sketch.break](changes/registry-sketch.break.md) | params |
| [sketch.delete](changes/registry-sketch.delete.md) | params |
| [sketch.equation\_curve](changes/registry-sketch.equation_curve.md) | params |
| [sketch.equation\_curve.edit](changes/registry-sketch.equation_curve.edit.md) | params |
| [sketch.include\_3d](changes/registry-sketch.include_3d.md) | params |
| [sketch.insert\_dxf](changes/registry-sketch.insert_dxf.md) | params |
| [sketch.insert\_svg](changes/registry-sketch.insert_svg.md) | params |
| [sketch.transform](changes/registry-sketch.transform.md) | params |
| [solid.cone](changes/registry-solid.cone.md) | params |
| [solid.extrude](changes/registry-solid.extrude.md) | params |
| [solid.fillet](changes/registry-solid.fillet.md) | params |
| [solid.hole](changes/registry-solid.hole.md) | params |
| [solid.loft](changes/registry-solid.loft.md) | params |
| [solid.pattern.circular](changes/registry-solid.pattern.circular.md) | params |
| [solid.pattern.path](changes/registry-solid.pattern.path.md) | params |
| [solid.pattern.rectangular](changes/registry-solid.pattern.rectangular.md) | params |
| [solid.tab\_slot](changes/registry-solid.tab_slot.md) | params |
| [surface.loft](changes/registry-surface.loft.md) | params |
| [view.navigate](changes/registry-view.navigate.md) | params |

[Exact typed schema JSON diff](../../../solidcraft/0.56.0/schema-changes-from-0.54.1.json)

## Typed schema changes from 0.54.1

50 added · 0 removed · 212 changed · 816 unchanged.

### Typed schema: added (50)

| Command | Change summary |
| --- | --- |
| [component.set\_color](changes/schema-component.set_color.md) | New native record |
| [component.set\_link\_parameters](changes/schema-component.set_link_parameters.md) | New native record |
| [drawing.gdt.choices](changes/schema-drawing.gdt.choices.md) | New native record |
| [drawing.gdt.datum.add](changes/schema-drawing.gdt.datum.add.md) | New native record |
| [drawing.gdt.datum.edit](changes/schema-drawing.gdt.datum.edit.md) | New native record |
| [drawing.gdt.datum.inspect](changes/schema-drawing.gdt.datum.inspect.md) | New native record |
| [drawing.gdt.datum.remove](changes/schema-drawing.gdt.datum.remove.md) | New native record |
| [drawing.gdt.frame.add](changes/schema-drawing.gdt.frame.add.md) | New native record |
| [drawing.gdt.frame.edit](changes/schema-drawing.gdt.frame.edit.md) | New native record |
| [drawing.gdt.frame.inspect](changes/schema-drawing.gdt.frame.inspect.md) | New native record |
| [drawing.gdt.frame.remove](changes/schema-drawing.gdt.frame.remove.md) | New native record |
| [drawing.gdt.standard](changes/schema-drawing.gdt.standard.md) | New native record |
| [drawing.hardware\_callout.add](changes/schema-drawing.hardware_callout.add.md) | New native record |
| [drawing.object.move](changes/schema-drawing.object.move.md) | New native record |
| [drawing.symbol.place](changes/schema-drawing.symbol.place.md) | New native record |
| [drawing.symbol.placed.delete](changes/schema-drawing.symbol.placed.delete.md) | New native record |
| [drawing.symbol.placed.edit](changes/schema-drawing.symbol.placed.edit.md) | New native record |
| [drawing.symbol.placed.inspect](changes/schema-drawing.symbol.placed.inspect.md) | New native record |
| [file.save\_all](changes/schema-file.save_all.md) | New native record |
| [file.verify\_export](changes/schema-file.verify_export.md) | New native record |
| [frame.end\_plate](changes/schema-frame.end_plate.md) | New native record |
| [frame.end\_plate.inspect](changes/schema-frame.end_plate.inspect.md) | New native record |
| [gear.edit](changes/schema-gear.edit.md) | New native record |
| [gear.insert](changes/schema-gear.insert.md) | New native record |
| [generator.check](changes/schema-generator.check.md) | New native record |
| [generator.code](changes/schema-generator.code.md) | New native record |
| [generator.insert](changes/schema-generator.insert.md) | New native record |
| [generator.list](changes/schema-generator.list.md) | New native record |
| [generator.parse](changes/schema-generator.parse.md) | New native record |
| [generator.template](changes/schema-generator.template.md) | New native record |
| [inspect.overhang](changes/schema-inspect.overhang.md) | New native record |
| [inspect.overhang.report](changes/schema-inspect.overhang.report.md) | New native record |
| [inspect.thickness](changes/schema-inspect.thickness.md) | New native record |
| [named\_selection.apply](changes/schema-named_selection.apply.md) | New native record |
| [named\_selection.delete](changes/schema-named_selection.delete.md) | New native record |
| [named\_selection.list](changes/schema-named_selection.list.md) | New native record |
| [named\_selection.rename](changes/schema-named_selection.rename.md) | New native record |
| [named\_selection.save](changes/schema-named_selection.save.md) | New native record |
| [named\_selection.update](changes/schema-named_selection.update.md) | New native record |
| [parameters.name\_driven](changes/schema-parameters.name_driven.md) | New native record |
| [route.check](changes/schema-route.check.md) | New native record |
| [select.parallel\_edges](changes/schema-select.parallel_edges.md) | New native record |
| [sheet.jog](changes/schema-sheet.jog.md) | New native record |
| [sketch.group.close](changes/schema-sketch.group.close.md) | New native record |
| [sketch.group.make](changes/schema-sketch.group.make.md) | New native record |
| [sketch.group.open](changes/schema-sketch.group.open.md) | New native record |
| [sketch.group.properties](changes/schema-sketch.group.properties.md) | New native record |
| [sketch.group.ungroup](changes/schema-sketch.group.ungroup.md) | New native record |
| [solid.loft.handles](changes/schema-solid.loft.handles.md) | New native record |
| [surface.loft.handles](changes/schema-surface.loft.handles.md) | New native record |

### Typed schema: removed (0)

None.

### Typed schema: changed (212)

| Command | Change summary |
| --- | --- |
| [browser.collapse\_all](changes/schema-browser.collapse_all.md) | input: modified (5 paths) |
| [browser.expand\_all](changes/schema-browser.expand_all.md) | input: modified (5 paths) |
| [browser.find](changes/schema-browser.find.md) | input: modified (3 paths), output: modified (2 paths) |
| [browser.visibility](changes/schema-browser.visibility.md) | input: modified (2 paths) |
| [canvas.to\_sketch](changes/schema-canvas.to_sketch.md) | input: modified (4 paths) |
| [component.insert\_design](changes/schema-component.insert_design.md) | input: modified (1 paths) |
| [component.metadata.set](changes/schema-component.metadata.set.md) | input: modified (1 paths) |
| [component.relink](changes/schema-component.relink.md) | input: modified (1 paths) |
| [config.rule](changes/schema-config.rule.md) | input: modified (2 paths) |
| [construct.axis](changes/schema-construct.axis.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.axis.edge](changes/schema-construct.axis.edge.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.axis.normal\_to\_face](changes/schema-construct.axis.normal_to_face.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.axis.through\_cylinder](changes/schema-construct.axis.through_cylinder.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.axis.two\_planes](changes/schema-construct.axis.two_planes.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.axis.two\_points](changes/schema-construct.axis.two_points.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane](changes/schema-construct.plane.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.along\_path](changes/schema-construct.plane.along_path.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.at\_angle](changes/schema-construct.plane.at_angle.md) | input: modified (6 paths), output: modified (1 paths) |
| [construct.plane.axis\_point](changes/schema-construct.plane.axis_point.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.midplane](changes/schema-construct.plane.midplane.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.offset](changes/schema-construct.plane.offset.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.perpendicular](changes/schema-construct.plane.perpendicular.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.square\_to\_line](changes/schema-construct.plane.square_to_line.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.tangent](changes/schema-construct.plane.tangent.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.three\_points](changes/schema-construct.plane.three_points.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.plane.two\_edges](changes/schema-construct.plane.two_edges.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point](changes/schema-construct.point.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point.along\_path](changes/schema-construct.point.along_path.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point.average](changes/schema-construct.point.average.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point.center](changes/schema-construct.point.center.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point.edge\_plane](changes/schema-construct.point.edge_plane.md) | input: modified (2 paths), output: modified (1 paths) |
| [construct.point.three\_planes](changes/schema-construct.point.three_planes.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point.two\_edges](changes/schema-construct.point.two_edges.md) | input: modified (1 paths), output: modified (1 paths) |
| [construct.point.vertex](changes/schema-construct.point.vertex.md) | input: modified (1 paths), output: modified (1 paths) |
| [diagnostics.report\_issue](changes/schema-diagnostics.report_issue.md) | input: modified (1 paths) |
| [document.certify\_geometry](changes/schema-document.certify_geometry.md) | input: modified (1 paths) |
| [document.inspect](changes/schema-document.inspect.md) | output: modified (2 paths) |
| [drawing.check](changes/schema-drawing.check.md) | output: modified (2 paths) |
| [drawing.dimension.add](changes/schema-drawing.dimension.add.md) | input: modified (1 paths) |
| [drawing.export](changes/schema-drawing.export.md) | input: modified (1 paths), output: modified (5 paths) |
| [drawing.note.add](changes/schema-drawing.note.add.md) | output: modified (6 paths) |
| [drawing.note.inspect](changes/schema-drawing.note.inspect.md) | output: modified (6 paths) |
| [drawing.print](changes/schema-drawing.print.md) | output: modified (5 paths) |
| [drawing.set](changes/schema-drawing.set.md) | input: modified (2 paths) |
| [drawing.symbol.delete](changes/schema-drawing.symbol.delete.md) | input: modified (2 paths), output: modified (2 paths) |
| [drawing.table.add](changes/schema-drawing.table.add.md) | input: modified (1 paths) |
| [drawing.table.edit](changes/schema-drawing.table.edit.md) | input: modified (1 paths) |
| [drawing.view.auxiliary](changes/schema-drawing.view.auxiliary.md) | input: modified (2 paths) |
| [drawing.view.base](changes/schema-drawing.view.base.md) | input: modified (2 paths) |
| [drawing.view.detail](changes/schema-drawing.view.detail.md) | input: modified (1 paths) |
| [drawing.view.edit](changes/schema-drawing.view.edit.md) | input: modified (2 paths) |
| [drawing.view.flat](changes/schema-drawing.view.flat.md) | input: modified (2 paths) |
| [drawing.view.inspect](changes/schema-drawing.view.inspect.md) | output: modified (3 paths) |
| [drawing.view.snapshot](changes/schema-drawing.view.snapshot.md) | input: modified (1 paths) |
| [drawing.view.standard](changes/schema-drawing.view.standard.md) | input: modified (3 paths) |
| [face.delete](changes/schema-face.delete.md) | input: modified (1 paths), output: modified (1 paths) |
| [file.copy](changes/schema-file.copy.md) | output: modified (1 paths) |
| [file.export](changes/schema-file.export.md) | input: modified (1 paths), output: modified (2 paths) |
| [file.export\_3mf](changes/schema-file.export_3mf.md) | output: modified (2 paths) |
| [file.export\_obj](changes/schema-file.export_obj.md) | output: modified (2 paths) |
| [file.export\_sdf](changes/schema-file.export_sdf.md) | input: modified (2 paths) |
| [file.export\_step](changes/schema-file.export_step.md) | input: modified (1 paths), output: modified (2 paths) |
| [file.export\_stl](changes/schema-file.export_stl.md) | output: modified (2 paths) |
| [file.insert\_step](changes/schema-file.insert_step.md) | input: modified (13 paths), output: modified (9 paths) |
| [file.move](changes/schema-file.move.md) | output: modified (1 paths) |
| [file.save](changes/schema-file.save.md) | input: modified (1 paths) |
| [file.save\_as](changes/schema-file.save_as.md) | input: modified (1 paths) |
| [form.refined\_weld](changes/schema-form.refined_weld.md) | output: modified (1 paths) |
| [frame.cope](changes/schema-frame.cope.md) | output: modified (1 paths) |
| [frame.end\_cap](changes/schema-frame.end_cap.md) | output: modified (1 paths) |
| [frame.gusset](changes/schema-frame.gusset.md) | output: modified (1 paths) |
| [frame.member](changes/schema-frame.member.md) | input: modified (1 paths), output: modified (1 paths) |
| [frame.multi\_trim](changes/schema-frame.multi_trim.md) | output: modified (1 paths) |
| [frame.plate](changes/schema-frame.plate.md) | output: modified (1 paths) |
| [frame.remove\_member](changes/schema-frame.remove_member.md) | output: modified (1 paths) |
| [frame.rotate\_member](changes/schema-frame.rotate_member.md) | output: modified (1 paths) |
| [frame.trim](changes/schema-frame.trim.md) | output: modified (1 paths) |
| [inspect.accessibility](changes/schema-inspect.accessibility.md) | output: modified (1 paths) |
| [inspect.analysis](changes/schema-inspect.analysis.md) | input: modified (1 paths) |
| [inspect.clearance](changes/schema-inspect.clearance.md) | output: modified (1 paths) |
| [inspect.curvature\_map](changes/schema-inspect.curvature_map.md) | output: modified (1 paths) |
| [inspect.draft](changes/schema-inspect.draft.md) | output: modified (1 paths) |
| [inspect.environment\_map](changes/schema-inspect.environment_map.md) | output: modified (1 paths) |
| [inspect.machinability](changes/schema-inspect.machinability.md) | output: modified (8 paths) |
| [inspect.section](changes/schema-inspect.section.md) | input: modified (2 paths), output: modified (2 paths) |
| [inspect.section.delete](changes/schema-inspect.section.delete.md) | input: modified (1 paths) |
| [inspect.section.list](changes/schema-inspect.section.list.md) | output: modified (1 paths) |
| [inspect.section.save](changes/schema-inspect.section.save.md) | input: modified (1 paths) |
| [inspect.section.show](changes/schema-inspect.section.show.md) | input: modified (3 paths), output: modified (1 paths) |
| [inspect.socket\_reach](changes/schema-inspect.socket_reach.md) | output: modified (1 paths) |
| [inspect.zebra](changes/schema-inspect.zebra.md) | output: modified (1 paths) |
| [joint.edit](changes/schema-joint.edit.md) | input: modified (1 paths) |
| [joint.reach](changes/schema-joint.reach.md) | input: modified (1 paths), output: modified (1 paths) |
| [mesh.convert](changes/schema-mesh.convert.md) | input: modified (3 paths), output: modified (1 paths) |
| [mesh.reduce](changes/schema-mesh.reduce.md) | output: modified (1 paths) |
| [model.threads](changes/schema-model.threads.md) | output: modified (2 paths) |
| [parameters.users](changes/schema-parameters.users.md) | output: modified (1 paths) |
| [plastic.boss](changes/schema-plastic.boss.md) | output: modified (1 paths) |
| [plastic.lip](changes/schema-plastic.lip.md) | output: modified (1 paths) |
| [plastic.rest](changes/schema-plastic.rest.md) | output: modified (1 paths) |
| [plastic.snap\_fit](changes/schema-plastic.snap_fit.md) | output: modified (1 paths) |
| [plugin.edit](changes/schema-plugin.edit.md) | output: modified (2 paths) |
| [plugin.inspect](changes/schema-plugin.inspect.md) | output: modified (1 paths) |
| [plugin.install](changes/schema-plugin.install.md) | output: modified (1 paths) |
| [plugin.list](changes/schema-plugin.list.md) | output: modified (1 paths) |
| [plugin.run](changes/schema-plugin.run.md) | output: modified (2 paths) |
| [selection.delete](changes/schema-selection.delete.md) | input: modified (1 paths), output: modified (4 paths) |
| [shaft\_spline.insert](changes/schema-shaft_spline.insert.md) | output: modified (1 paths) |
| [sheet.bead](changes/schema-sheet.bead.md) | output: modified (1 paths) |
| [sheet.convert](changes/schema-sheet.convert.md) | input: modified (1 paths), output: modified (1 paths) |
| [sheet.corner\_join](changes/schema-sheet.corner_join.md) | output: modified (1 paths) |
| [sheet.flange](changes/schema-sheet.flange.md) | output: modified (1 paths) |
| [sheet.flat\_pattern](changes/schema-sheet.flat_pattern.md) | output: modified (7 paths) |
| [sheet.fold](changes/schema-sheet.fold.md) | output: modified (1 paths) |
| [sheet.hardware](changes/schema-sheet.hardware.md) | output: modified (1 paths) |
| [sheet.hem](changes/schema-sheet.hem.md) | output: modified (1 paths) |
| [sheet.path\_flange](changes/schema-sheet.path_flange.md) | output: modified (1 paths) |
| [sheet.perforate](changes/schema-sheet.perforate.md) | output: modified (1 paths) |
| [sheet.recognize](changes/schema-sheet.recognize.md) | output: modified (1 paths) |
| [sheet.refold](changes/schema-sheet.refold.md) | output: modified (1 paths) |
| [sheet.tab](changes/schema-sheet.tab.md) | output: modified (1 paths) |
| [sheet.unfold](changes/schema-sheet.unfold.md) | output: modified (1 paths) |
| [sketch.break](changes/schema-sketch.break.md) | input: modified (1 paths) |
| [sketch.constraint.coincident](changes/schema-sketch.constraint.coincident.md) | input: modified (1 paths) |
| [sketch.constraint.collinear](changes/schema-sketch.constraint.collinear.md) | input: modified (1 paths) |
| [sketch.constraint.concentric](changes/schema-sketch.constraint.concentric.md) | input: modified (1 paths) |
| [sketch.constraint.curvature](changes/schema-sketch.constraint.curvature.md) | input: modified (5 paths) |
| [sketch.constraint.equal](changes/schema-sketch.constraint.equal.md) | input: modified (5 paths) |
| [sketch.constraint.horizontal](changes/schema-sketch.constraint.horizontal.md) | input: modified (3 paths) |
| [sketch.constraint.horizontal\_vertical](changes/schema-sketch.constraint.horizontal_vertical.md) | input: modified (3 paths) |
| [sketch.constraint.midpoint](changes/schema-sketch.constraint.midpoint.md) | input: modified (1 paths) |
| [sketch.constraint.parallel](changes/schema-sketch.constraint.parallel.md) | input: modified (1 paths) |
| [sketch.constraint.perpendicular](changes/schema-sketch.constraint.perpendicular.md) | input: modified (1 paths) |
| [sketch.constraint.symmetry](changes/schema-sketch.constraint.symmetry.md) | input: modified (1 paths) |
| [sketch.constraint.tangent](changes/schema-sketch.constraint.tangent.md) | input: modified (1 paths) |
| [sketch.constraint.vertical](changes/schema-sketch.constraint.vertical.md) | input: modified (3 paths) |
| [sketch.delete](changes/schema-sketch.delete.md) | input: modified (1 paths) |
| [sketch.equation\_curve](changes/schema-sketch.equation_curve.md) | input: modified (2 paths), output: modified (1 paths) |
| [sketch.equation\_curve.edit](changes/schema-sketch.equation_curve.edit.md) | input: modified (1 paths), output: modified (2 paths) |
| [sketch.extend](changes/schema-sketch.extend.md) | input: modified (5 paths) |
| [sketch.include\_3d](changes/schema-sketch.include_3d.md) | input: modified (1 paths) |
| [sketch.insert\_dxf](changes/schema-sketch.insert_dxf.md) | input: modified (2 paths), output: modified (2 paths) |
| [sketch.insert\_svg](changes/schema-sketch.insert_svg.md) | input: modified (2 paths), output: modified (2 paths) |
| [sketch.transform](changes/schema-sketch.transform.md) | input: modified (2 paths) |
| [sketch.trim](changes/schema-sketch.trim.md) | input: modified (4 paths) |
| [solid.align](changes/schema-solid.align.md) | output: modified (1 paths) |
| [solid.boundary\_fill](changes/schema-solid.boundary_fill.md) | output: modified (1 paths) |
| [solid.bounding\_solid](changes/schema-solid.bounding_solid.md) | output: modified (1 paths) |
| [solid.box](changes/schema-solid.box.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.cell\_grid](changes/schema-solid.cell_grid.md) | output: modified (1 paths) |
| [solid.chamfer](changes/schema-solid.chamfer.md) | output: modified (1 paths) |
| [solid.coil](changes/schema-solid.coil.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.combine](changes/schema-solid.combine.md) | output: modified (1 paths) |
| [solid.cone](changes/schema-solid.cone.md) | input: modified (2 paths), output: modified (1 paths) |
| [solid.cylinder](changes/schema-solid.cylinder.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.dogbone](changes/schema-solid.dogbone.md) | output: modified (1 paths) |
| [solid.dome](changes/schema-solid.dome.md) | output: modified (1 paths) |
| [solid.draft](changes/schema-solid.draft.md) | output: modified (1 paths) |
| [solid.emboss](changes/schema-solid.emboss.md) | output: modified (1 paths) |
| [solid.extrude](changes/schema-solid.extrude.md) | input: modified (6 paths), output: modified (1 paths) |
| [solid.fillet](changes/schema-solid.fillet.md) | input: modified (19 paths), output: modified (1 paths) |
| [solid.finger\_joint](changes/schema-solid.finger_joint.md) | output: modified (1 paths) |
| [solid.mirror](changes/schema-solid.mirror.md) | output: modified (1 paths) |
| [solid.move](changes/schema-solid.move.md) | input: modified (1 paths), output: modified (2 paths) |
| [solid.offset\_face](changes/schema-solid.offset_face.md) | output: modified (1 paths) |
| [solid.pattern.circular](changes/schema-solid.pattern.circular.md) | input: modified (3 paths), output: modified (1 paths) |
| [solid.pattern.path](changes/schema-solid.pattern.path.md) | input: modified (3 paths), output: modified (1 paths) |
| [solid.pattern.rectangular](changes/schema-solid.pattern.rectangular.md) | input: modified (15 paths), output: modified (1 paths) |
| [solid.pipe](changes/schema-solid.pipe.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.press\_pull](changes/schema-solid.press_pull.md) | output: modified (1 paths) |
| [solid.remove](changes/schema-solid.remove.md) | output: modified (1 paths) |
| [solid.replace\_face](changes/schema-solid.replace_face.md) | output: modified (1 paths) |
| [solid.revolve](changes/schema-solid.revolve.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.rib](changes/schema-solid.rib.md) | output: modified (1 paths) |
| [solid.scale](changes/schema-solid.scale.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.shell](changes/schema-solid.shell.md) | output: modified (1 paths) |
| [solid.sphere](changes/schema-solid.sphere.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.split\_body](changes/schema-solid.split_body.md) | output: modified (1 paths) |
| [solid.split\_face](changes/schema-solid.split_face.md) | output: modified (1 paths) |
| [solid.sweep](changes/schema-solid.sweep.md) | input: modified (1 paths), output: modified (1 paths) |
| [solid.tab\_slot](changes/schema-solid.tab_slot.md) | input: modified (6 paths), output: modified (2 paths) |
| [solid.thread](changes/schema-solid.thread.md) | output: modified (2 paths) |
| [solid.torus](changes/schema-solid.torus.md) | input: modified (1 paths), output: modified (1 paths) |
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
| [surface.loft](changes/schema-surface.loft.md) | input: modified (2 paths), output: modified (1 paths) |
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
| [surface.thicken](changes/schema-surface.thicken.md) | input: modified (1 paths), output: modified (1 paths) |
| [surface.trim](changes/schema-surface.trim.md) | output: modified (1 paths) |
| [surface.unstitch](changes/schema-surface.unstitch.md) | output: modified (1 paths) |
| [surface.untrim](changes/schema-surface.untrim.md) | output: modified (1 paths) |
| [timeline.inspect](changes/schema-timeline.inspect.md) | output: modified (1 paths) |
| [timeline.redefine](changes/schema-timeline.redefine.md) | output: modified (2 paths) |
| [view.status\_details](changes/schema-view.status_details.md) | output: modified (1 paths) |
| [view.status\_items](changes/schema-view.status_items.md) | output: modified (1 paths) |
