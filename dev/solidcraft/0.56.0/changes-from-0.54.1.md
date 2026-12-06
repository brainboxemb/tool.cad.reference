# 0.54.1 → 0.56.0

Registry comparison; not a runtime compatibility guarantee.

## Added (50)

- `component.set_color`
- `component.set_link_parameters`
- `drawing.gdt.choices`
- `drawing.gdt.datum.add`
- `drawing.gdt.datum.edit`
- `drawing.gdt.datum.inspect`
- `drawing.gdt.datum.remove`
- `drawing.gdt.frame.add`
- `drawing.gdt.frame.edit`
- `drawing.gdt.frame.inspect`
- `drawing.gdt.frame.remove`
- `drawing.gdt.standard`
- `drawing.hardware_callout.add`
- `drawing.object.move`
- `drawing.symbol.place`
- `drawing.symbol.placed.delete`
- `drawing.symbol.placed.edit`
- `drawing.symbol.placed.inspect`
- `file.save_all`
- `file.verify_export`
- `frame.end_plate`
- `frame.end_plate.inspect`
- `gear.edit`
- `gear.insert`
- `generator.check`
- `generator.code`
- `generator.insert`
- `generator.list`
- `generator.parse`
- `generator.template`
- `inspect.overhang`
- `inspect.overhang.report`
- `inspect.thickness`
- `named_selection.apply`
- `named_selection.delete`
- `named_selection.list`
- `named_selection.rename`
- `named_selection.save`
- `named_selection.update`
- `parameters.name_driven`
- `route.check`
- `select.parallel_edges`
- `sheet.jog`
- `sketch.group.close`
- `sketch.group.make`
- `sketch.group.open`
- `sketch.group.properties`
- `sketch.group.ungroup`
- `solid.loft.handles`
- `surface.loft.handles`

## Removed (0)

None.

## Changed (69)

- `browser.collapse_all`: params, shortcut
- `browser.expand_all`: params, shortcut
- `browser.find`: params
- `browser.visibility`: params
- `canvas.to_sketch`: params
- `component.insert_design`: params
- `component.metadata.set`: params
- `component.relink`: params
- `construct.plane.at_angle`: params
- `construct.plane.offset`: params
- `diagnostics.report_issue`: params
- `document.metadata.set`: params
- `drawing.check`: params
- `drawing.datum`: disabled_reason, label, panel, planned, tab
- `drawing.export`: params
- `drawing.gdt`: disabled_reason, label, panel, planned
- `drawing.inspect`: params
- `drawing.note.inspect`: params
- `drawing.set`: params
- `drawing.symbol.delete`: params
- `drawing.table.edit`: params
- `drawing.template.save`: params
- `drawing.view.auxiliary`: params
- `drawing.view.base`: params
- `drawing.view.flat`: params
- `drawing.view.snapshot`: params
- `drawing.view.standard`: params
- `file.export`: params
- `file.export_sdf`: params
- `file.export_step`: params
- `file.insert_step`: params
- `file.move`: params
- `file.save`: params
- `file.save_as`: params
- `file.send_to_slicer`: params
- `inspect.analysis`: params
- `inspect.center_of_mass`: params
- `inspect.clearance`: params
- `inspect.machinability`: params
- `inspect.section`: params
- `inspect.section.save`: params
- `inspect.section.show`: params
- `inspect.socket_reach`: panel, params, tab
- `joint.edit`: params
- `joint.reach`: params
- `mesh.convert`: params
- `plugin.install`: params
- `selection.delete`: params
- `sheet.convert`: params
- `sheet.flat_pattern`: params
- `sketch.break`: params
- `sketch.delete`: params
- `sketch.equation_curve`: params
- `sketch.equation_curve.edit`: params
- `sketch.include_3d`: params
- `sketch.insert_dxf`: params
- `sketch.insert_svg`: params
- `sketch.transform`: params
- `solid.cone`: params
- `solid.extrude`: params
- `solid.fillet`: params
- `solid.hole`: params
- `solid.loft`: params
- `solid.pattern.circular`: params
- `solid.pattern.path`: params
- `solid.pattern.rectangular`: params
- `solid.tab_slot`: params
- `surface.loft`: params
- `view.navigate`: params

Unchanged: 959. See JSON for exact before/after values.
