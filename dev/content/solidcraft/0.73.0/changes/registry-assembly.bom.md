{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.bom — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-assembly.bom.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.bom.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Assembly", "in_menu": true, "label": "Bill of Materials", "tab": "Parts & Tables"}, {"group": "Check", "in_menu": true, "label": "Bill of Materials", "tab": "Inspect"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"component?: id or name (default the design); levels?: flat (default: every part at any depth, counted through its subassemblies) | top (the component's direct children, subassemblies as one row each) | all (as top, each subassembly's own rows listed after it, to any depth: items 1.1, 1.1.1, as in the CSV); show_purchased_contents?: true (in all, a purchased part's contents listed under it too); show_suppressed_parts?: true (a part a configuration switches off, with no bodies and a suppressed feature of its own, listed as placed; by default it counts nowhere); group_by?: [\"part_number\"] (default; components without a part number get a row per definition) | [\"definition\"]; group_children?: true (a component with a part number is one row, the parts placed inside it listed under it as children: [{item, part_number, description, revision, each, count, definition, material, mass_g?}], not as rows of their own); mass?: true (measures each part: mass_g, what one of the row's parts weighs in grams with what is placed inside it, except what the list shows as rows of their own beside it (in parts only a part's contents are rows of their own, but not a folded part's or a purchased one's, and of an inseparable one's only its purchased parts are), so the rows add up to the assembly; a reference placement adds nothing; null when nothing in it has a body, a body can't be measured or the row's definitions differ); path?: write a .csv (columns item, part_number, description, revision, count, definition, material, quantity, finish, and mass_g with mass) or .json file (children as items 1.1, 1.2…); format?: csv|json (default from the path). Each placement counts as its occurrence's bom_type, else its component's: phantom has no row (what it holds counts here; its own bodies, if it has any, are a row of their own), reference counts nowhere, purchased and inseparable are one row (in flat, an inseparable one's purchased parts are listed too, under it with group_children and a part number); placements of one component that count as different types are different rows → rows: [{item, part_number, description, revision, bom_type, count, definition, finish (the part's finish property, else a free property named finish), material (the physical materials of the definitions' own bodies, \"; \" between them; a row that weighs what is placed inside it shows the one material all of that shares, else \"\"), mass_g?, quantity? (when its definitions have a bom_quantity: what its placements add up to, a number with quantity_unit pieces or mm, a placement without one counting 1 piece; null with quantity_unknown mixed (pieces and a length) or invalid (a quantity that no longer evaluates)), components, properties, children?, static? ([\"material\"]: a value typed in for the component, shown in place of the worked-out one)}] sorted by part number, total_occurrences (children included), total_mass_g (with mass: what the assembly weighs, measured from the design rather than added up from rows; null when unknown), numbered (the view's item numbers are saved: assembly.bom.renumber). In a numbered view each level is listed by item number and a row says provisional (its number not saved yet: a row added since shows the next number at its level, saved by the next change), locked and duplicate when true"
```

**0.73.0**

```json
"component?: id or name (default the design); levels?: flat (default: every part at any depth, counted through its subassemblies) | top (the component's direct children, subassemblies as one row each) | all (as top, each subassembly's own rows listed after it, to any depth: items 1.1, 1.1.1, as in the CSV); show_purchased_contents?: true (in all, a purchased part's contents listed under it too); show_suppressed_parts?: true (a part a configuration switches off, with no bodies and a suppressed feature of its own, or a suppressed linked design with all its parts, listed as placed; by default it counts nowhere); group_by?: [\"part_number\"] (default; components without a part number get a row per definition) | [\"definition\"]; group_children?: true (a component with a part number is one row, the parts placed inside it listed under it as children: [{item, part_number, description, revision, each, count, definition, material, mass_g?}], not as rows of their own); mass?: true (measures each part: mass_g, what one of the row's parts weighs in grams with what is placed inside it, except what the list shows as rows of their own beside it (in parts only a part's contents are rows of their own, but not a folded part's or a purchased one's, and of an inseparable one's only its purchased parts are), so the rows add up to the assembly; a reference placement adds nothing; null when nothing in it has a body, a body can't be measured or the row's definitions differ); path?: write a .csv (columns item, part_number, description, revision, count, definition, material, quantity, finish, and mass_g with mass) or .json file (children as items 1.1, 1.2…); format?: csv|json (default from the path). Each placement counts as its occurrence's bom_type, else its component's: phantom has no row (what it holds counts here; its own bodies, if it has any, are a row of their own), reference counts nowhere, purchased and inseparable are one row (in flat, an inseparable one's purchased parts are listed too, under it with group_children and a part number); placements of one component that count as different types are different rows → rows: [{item, part_number, description, revision, bom_type, count, definition, finish (the part's finish property, else a free property named finish), material (the physical materials of the definitions' own bodies, \"; \" between them; a row that weighs what is placed inside it shows the one material all of that shares, else \"\"), mass_g?, quantity? (when its definitions have a bom_quantity: what its placements add up to, a number with quantity_unit pieces or mm, a placement without one counting 1 piece; null with quantity_unknown mixed (pieces and a length) or invalid (a quantity that no longer evaluates)), components, properties, children?, static? ([\"material\"]: a value typed in for the component, shown in place of the worked-out one)}] sorted by part number, total_occurrences (children included), total_mass_g (with mass: what the assembly weighs, measured from the design rather than added up from rows; null when unknown), numbered (the view's item numbers are saved: assembly.bom.renumber), warnings? (older links whose suppressed parts may be counted until Update Links reads them). In a numbered view each level is listed by item number and a row says provisional (its number not saved yet: a row added since shows the next number at its level, saved by the next change), locked and duplicate when true"
```

Native metadata comparison only; runtime compatibility is not verified.
