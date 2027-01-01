{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.revert_saved",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.revert_saved.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.revert_saved.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.revert_saved.json)

## Input JSON Schema

Read the active design again from the file it was opened or saved as, as File \> Revert to Saved does. It takes nothing and never asks: unsaved changes are lost.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read the active design again from the file it was opened or saved as, as File > Revert to\nSaved does. It takes nothing and never asks: unsaved changes are lost.",
  "title": "RevertSavedParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.revert\_saved\` replies: what \`doc.open\` says of the file, and the design's new id.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | The id the design has from now on. The one it had before the revert names no open design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type ImportedDesign

` object `

What an importer made: the new design, and what it could not carry over.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The importer that read it, as \`plugin\_id.entry\`. |  |
| ` loss_report ` | [` LossReport `](#output-json-schema-type-lossreport) | Yes | What could not be carried over: a summary and one item per loss. |  |
| ` name ` | ` string ` | Yes | The new design's name. |  |
| ` path ` | ` string ` | Yes | The file imported. |  |
| ` plugin ` | ` string ` | Yes | That importer plugin's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


#### Output JSON Schema type LossItem

` object `

One thing an importer could not carry over as it was.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` message ` | ` string ` | Yes |  |  |
| ` severity ` | [` LossSeverity `](#output-json-schema-type-lossseverity) | Yes |  |  |
| ` subject ` | ` string ` | Yes | What it is about: a feature, body or part name. May be empty. | default: ` "" ` |
| ` code ` | ` string ` | No | The importer's stable code for this kind of loss, for bug reports. Shown under Details. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` title ` | ` string ` | No | What kind of loss it is, in the user's words, the same for every item of that kind ("Parts of the file kept as they are"): the host shows one line per title with its count. May be empty; the item then stands on its own. |  |


#### Output JSON Schema type LossReport

` object `

What an importer returns besides the design: what it could not carry over. The host shows the summary and items to the user; \`details\` is the importer's own data, kept for programs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array ` of ([` LossItem `](#output-json-schema-type-lossitem)) | Yes |  | default: ` [] ` |
| ` summary ` | ` string ` | Yes |  | default: ` "" ` |
| ` details ` | ` any ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LossSeverity

` string `

How bad one loss is: kept with a note, carried over in a lesser form, or left out. enum: ` ["info", "degraded", "dropped"] `


#### Output JSON Schema type NewerFileReport

` object `

What \`doc.open\` says about a design a newer SolidCraft saved.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | ` integer ` | Yes | The design file format it was saved in. | minimum: ` 0 `; format: ` "uint32" ` |
| ` not_understood ` | ` array ` of (` string `) | Yes | What this version couldn't read, by name; saving keeps it. |  |
| ` notice ` | ` string ` | Yes | What to tell the user. |  |
| ` reads_up_to ` | ` integer ` | Yes | The newest format this version reads. | minimum: ` 0 `; format: ` "uint32" ` |
| ` unknown_changes ` | ` array ` of (` string `) | Yes | The format changes it names that this version doesn't know. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OpenElsewhere

` object `

Another SolidCraft that has the design open, from its lock file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` app ` | ` string ` | Yes | The SolidCraft version that holds the lock. |  |
| ` host ` | ` string ` | Yes | The computer's name. |  |
| ` opened ` | ` integer ` | Yes | When it opened the design (Unix seconds). | minimum: ` 0 `; format: ` "uint64" ` |
| ` user ` | ` string ` | Yes | The user's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OpenFileResult

` object `

What \`drawing.open\_file\` returns, and \`doc.open\` with a drawing file as \`drawing\_file\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design file it draws. |  |
| ` drawing ` | ` string ` | Yes | The drawing's id in the design, now the drawing open. |  |
| ` name ` | ` string ` | Yes | The drawing's name. |  |
| ` path ` | ` string ` | Yes | The drawing file. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type OpenedDesign

` object `

What \`doc.open\` returns when it loads a design from its file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | The design's name. |  |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` print_faces_left_out ` | ` array ` of (` string `) | Yes | The bodies the opened design shows, by their shown names (each placement of a component by its own), whose print faces (\`body.print\_face\`) the file held and the design opened without, because print faces are not kept (#11512). Empty when there were none or they are kept. |  |
| ` drawing_file ` | [` OpenFileResult `](#output-json-schema-type-openfileresult) \| ` null ` | No | Only when a drawing file (\`.scdwg\`) was opened: the drawing, now open on the design it draws. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` link_warning ` | ` string \| null ` | No | The component dependency check's warning, also included in \`warnings\`. |  |
| ` newer_file ` | [` NewerFileReport `](#output-json-schema-type-newerfilereport) \| ` null ` | No | Only when a newer SolidCraft saved the design: it opened all the same, and what this version can't read is named here and kept by saving. |  |
| ` open_elsewhere ` | [` OpenElsewhere `](#output-json-schema-type-openelsewhere) \| ` null ` | No | Only when another SolidCraft has the design open (its lock file is fresh). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` read_only ` | ` boolean \| null ` | No | Only with \`read\_only\`, or when the file is read-only on disk: true. |  |
| ` read_only_on_disk ` | ` boolean \| null ` | No | Only when the design opened read-only because its file is read-only on disk (a file a PDM checked in, mode 444, or the read-only attribute on Windows): true. |  |
| ` signature ` | [` SignatureReport `](#output-json-schema-type-signaturereport) \| ` null ` | No | With \`verify: true\`, when the file carries a signature: what verification found. |  |
| ` warnings ` | ` array \| null ` | No | Notices about component link cycles, then with \`newer\_file\` its notice and a line for each part this version didn't read. Also what reading a linked design said, and, when a lock file left by an app that is gone (its process ended, its process id now belongs to another program, or it was not refreshed for three minutes) stood beside the design, a line saying so and whether it was removed (it is left in place when the design opens read-only). |  |


#### Output JSON Schema type OpenedDrawing

` object `

What \`doc.open\` returns for a \`.dxf\` or \`.svg\` drawing: what \`sketch.insert\_dxf\` or \`sketch.insert\_svg\` returned for it, and the new design's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created_sketch ` | ` integer \| null ` | Yes | The sketch made for it; null when one was already being edited. | minimum: ` 0 `; format: ` "uint64" ` |
| ` curves ` | ` integer ` | Yes | How many curves were added. | minimum: ` 0 `; format: ` "uint" ` |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` info ` | ` not specified ` | Yes | The sketch's solve report, \`\{solved, dof\}\`, or null when it has none. |  |
| ` name ` | ` string ` | Yes | The design's name. |  |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` sketch ` | ` integer ` | Yes | The sketch that holds the drawing. | minimum: ` 0 `; format: ` "uint64" ` |
| ` texts ` | ` integer ` | Yes | How many texts were added. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Warnings from the drawing importer (for example, unmirrored text letters on a single flip). |  |


#### Output JSON Schema type OpenedFile

` object `

What \`doc.open\` returns for a STEP, IGES, FreeCAD, Rhino, 3MF, STL, OBJ or glTF file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies the file made, by name. |  |
| ` component ` | ` integer ` | Yes | The component made for the file (its id); it is the one being worked in. | minimum: ` 0 `; format: ` "uint64" ` |
| ` component_name ` | ` string ` | Yes | The component's name. |  |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer \| null ` | Yes | The component's occurrence in the design; null when it has none. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the reading could not carry over, then each part SMLib's check of the parts finds needs repair (when the session waits for that check). |  |
| ` board_path ` | ` string \| null ` | No | A KiCad PCB opened from a project file: the board file that was read. |  |
| ` board_solid ` | ` boolean \| null ` | No | A KiCad PCB whose substrate came in as a solid rather than a mesh. |  |
| ` content_sha256 ` | ` string \| null ` | No | STEP and IGES only: the SHA-256 of the file's exact bytes, as lower-case hex. |  |
| ` exporter ` | ` string \| null ` | No | STEP and IGES only, when the program that wrote the file is known to have a fixed up direction: its name. |  |
| ` exporter_up ` | ` string \| null ` | No | With \`exporter\`: the direction that program's files have up, \`z\` or \`y\`. |  |
| ` features_added ` | ` array \| null ` | No | A FreeCAD file only, with \`history\`: the ids of the features the rebuild added (with \`sketches\`, the sketches). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` history ` | ` string \| null ` | No | A FreeCAD file only: \`"features"\` when its sketches and features were rebuilt; \`"sketches"\` when its sketches came in beside its solids, or alone when it has none; absent when its solids came in alone as one Import feature. |  |
| ` import_reused ` | ` boolean \| null ` | No | STEP and IGES only: true when an unchanged earlier import was reused from the local saved-model cache, false when the file was imported afresh. |  |
| ` moved_to_origin ` | ` array \| null ` | No | A mesh file opened with \`origin\`: the shift \[x, y, z\] that moved it to the origin. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pmi ` | [` PmiRead `](#output-json-schema-type-pmiread) \| ` null ` | No | A STEP file opened with \`pmi: true\`: what of its semantic PMI came in. |  |
| ` representations ` | ` array ` of ([` StepRepresentation `](#output-json-schema-type-steprepresentation)) | No | A STEP file that gives several shapes of a part, naming all but one as alternatives: every shape of each such part, and which one its bodies come from. |  |
| ` rigid_members ` | ` integer \| null ` | No | How many occurrences the import's rigid group holds together; only when there are subcomponents. | minimum: ` 0 `; format: ` "uint" ` |
| ` stand_up ` | ` integer \| null ` | No | Only when \`up\` turned the file Y up to Z up: the occurrence that was turned. | minimum: ` 0 `; format: ` "uint64" ` |
| ` step_tasks ` | ` array ` of ([` StepTask `](#output-json-schema-type-steptask)) | No | Source work instructions from an AP242 Edition 4 text file. See \`file.insert\_step\`. |  |
| ` subcomponents ` | ` integer \| null ` | No | How many components below it an assembly's parts and sub-assemblies made; only when there are some. | minimum: ` 0 `; format: ` "uint" ` |
| ` system ` | ` string \| null ` | No | STEP and IGES only: the system that wrote the file, as its header says. |  |


#### Output JSON Schema type OpenedPointCloud

` object `

What \`doc.open\` returns for a point cloud file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds ` | ` array \| null ` | Yes | The box round the cloud in the design, \`\[\[x, y, z\], \[x, y, z\]\]\` in mm; null for no points. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cloud ` | ` integer ` | Yes | The cloud's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` errors ` | ` integer ` | Yes | Always 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | Always 0: a point cloud is not a feature. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The file opened. |  |
| ` points ` | ` integer ` | Yes | How many points were kept. | minimum: ` 0 `; format: ` "uint" ` |
| ` source_points ` | ` integer ` | Yes | How many points the file has. | minimum: ` 0 `; format: ` "uint64" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What the reading could not carry over. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type PmiRead

` object `

What \`file.insert\_step\` with \`pmi: true\` brought in of the file's semantic PMI.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` integer ` | Yes | Datums added, each on its datum feature's faces or edges. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerances ` | ` integer ` | Yes | Feature control frames added. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_read ` | ` array ` of (` string `) | No | Each datum, tolerance or dimension of the file not brought in, with why. |  |
| ` plane ` | ` integer \| null ` | No | The annotation plane they were put on, on the component of the bodies they are on (the first of \`planes\` when several components have some); none when nothing came in. | minimum: ` 0 `; format: ` "uint64" ` |
| ` planes ` | ` array ` of (` integer `) | No | Every annotation plane made, one on each component that has some. Only when there are several. |  |
| ` table_sources ` | ` array ` of ([` PmiTableSource `](#output-json-schema-type-pmitablesource)) | No | Source records of STEP tables, without applying defaults or adding annotations. |  |


#### Output JSON Schema type PmiTableLink

` object `

One link. A target outside the table records may name a dimension, unit, view or shape.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | ` string ` | Yes | Role within its owner, such as row, cell, dimension or range. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` problem ` | ` string \| null ` | No | Why this reference is unresolved. |  |
| ` target ` | ` integer \| null ` | No | File instance number when the slot contains a reference. | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type PmiTableMeasure

` object `

A measure in the original file, with its own unit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` quantity ` | ` string ` | Yes | Type of the measure. |  |
| ` unit ` | ` string ` | Yes | Stated unit name or SI prefix and base. |  |
| ` unit_id ` | ` integer ` | Yes | Source record of the unit. | minimum: ` 0 `; format: ` "uint64" ` |
| ` value ` | ` number ` | Yes | Number before unit conversion. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PmiTableSource

` object `

One instance of the source file. IDs are local to this file, not model IDs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | STEP instance number. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | ` string ` | Yes | Long STEP entity name. |  |
| ` links ` | ` array ` of ([` PmiTableLink `](#output-json-schema-type-pmitablelink)) | Yes | Outgoing references, preserving the slots of missing members. |  |
| ` referenced_by ` | ` array ` of (` integer `) | Yes | Source records here that explicitly refer to this one. Empty without a known association. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` measure ` | [` PmiTableMeasure `](#output-json-schema-type-pmitablemeasure) \| ` null ` | No | A value in its source unit, never an effective tolerance. |  |
| ` name ` | ` string \| null ` | No | Name of the item, representation or relationship. |  |
| ` ordered ` | ` boolean \| null ` | No | True for a list, false for a set. Absent when unknown or inapplicable. |  |
| ` problem ` | ` string \| null ` | No | Why the instance itself is incomplete or ambiguous. |  |
| ` text ` | ` string \| null ` | No | Description of a text item. |  |


#### Output JSON Schema type RepresentationKind

` "exact" ` \| ` "tessellated" `

What a shape of a STEP file is made of.

- ` oneOf 1 ` — ` "exact" `: Exact solids or surfaces.
- ` oneOf 2 ` — ` "tessellated" `: Triangles only.

#### Output JSON Schema type RepresentationStatus

` "used" ` \| ` "left_out" `

Whether a shape of a STEP file came in.

- ` oneOf 1 ` — ` "used" `: The part's bodies were made of it.
- ` oneOf 2 ` — ` "left_out" `: It shows the same part once more, and is not in the design.

#### Output JSON Schema type ReusedDesign

` object `

The desktop window reused an open tab. The counts describe the design in memory.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` already_open ` | ` boolean ` | Yes | True when the window found the design in an existing tab. |  |
| ` dirty ` | ` boolean ` | Yes | Whether this tab has unsaved changes. A clean tab can still differ from a file changed on disk. |  |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the tab holds, including unsaved edits. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | The design's name in the tab. |  |
| ` path ` | ` string ` | Yes | The file the tab has open. |  |
| ` reloaded ` | ` boolean ` | Yes | False when the window kept the tab's design without loading the file again. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` read_only ` | ` boolean ` | No | True when the tab is read-only. Left out otherwise. |  |
| ` read_only_on_disk ` | ` boolean ` | No | True when the tab is read-only because its file is read-only on disk, not because the open asked for it. Left out otherwise. |  |


#### Output JSON Schema type SignatureRecord

` object `

One signed save, as a signature check reports it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` covered ` | ` boolean ` | Yes | This record covers the file's current content. |  |
| ` format ` | ` string ` | Yes | The design format that save wrote. |  |
| ` key_id ` | ` string ` | Yes | The OpenPGP signing key's fingerprint, or the COSE key's SHA-256, in hex. |  |
| ` method ` | ` string ` | Yes | \`ed25519\` for a COSE record, \`openpgp\` for a GnuPG one. |  |
| ` author ` | ` string \| null ` | No | The name the signer wrote, if any. |  |
| ` created ` | ` integer \| null ` | No | The signer's clock, in Unix seconds, if it wrote one; not authenticated. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` user_id ` | ` string \| null ` | No | The OpenPGP key's primary user id. |  |


#### Output JSON Schema type SignatureReport

` object `

What a signature check found: the reply of \`file.verify\`, and part of \`doc.open\`'s when it verified the design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` records ` | ` array ` of ([` SignatureRecord `](#output-json-schema-type-signaturerecord)) | Yes | The records, oldest first; the last is the newest save. |  |
| ` status ` | ` string ` | Yes | \`unsigned\`, \`valid\`, \`not\_covered\`, \`invalid\` or \`unsupported\`. |  |
| ` truncated ` | ` boolean ` | Yes | Older records were dropped: the history is incomplete but the newest record names this file's first record. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why the signature is invalid or unsupported. |  |


#### Output JSON Schema type StepRepresentation

` object `

One shape of a part a STEP file gives several shapes of.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` RepresentationKind `](#output-json-schema-type-representationkind) | Yes | What the shape is made of. |  |
| ` part ` | ` string ` | Yes | The part's name in the file. |  |
| ` status ` | [` RepresentationStatus `](#output-json-schema-type-representationstatus) | Yes | Whether it came in. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name ` | ` string \| null ` | No | The shape's own name in the file (\`LOD\_1\`); left out when it has none. |  |


#### Output JSON Schema type StepTask

` object `

A supplied task, relationship, condition or target. References never denote design objects.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Part 21 entity number within this file. | minimum: ` 0 `; format: ` "uint64" ` |
| ` issues ` | ` array ` of (` string `) | Yes | Missing and unsupported references or invalid records. Conditions are never evaluated. |  |
| ` kind ` | ` string ` | Yes | STEP entity type, including the distinction between concurrent and simultaneous groups. |  |
| ` references ` | ` object ` | Yes | Named references, each with one entity number or the members of a SET in id order. |  |
| ` text ` | ` object ` | Yes | Literal attributes, including relationship names and condition descriptions. |  |
| ` cycle ` | ` string \| null ` | No | For links in cycles: \`loop\_return\` leaving a loop element, or \`unmarked\` for a cycle without one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` source_file ` | ` string \| null ` | No | For STEP XML, the selected part file relative to the assembly. All references stay in that file. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ImportedDesign": {
      "description": "What an importer made: the new design, and what it could not carry over.",
      "properties": {
        "bodies": {
          "description": "How many bodies it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The importer that read it, as `plugin_id.entry`.",
          "type": "string"
        },
        "loss_report": {
          "$ref": "#/$defs/LossReport",
          "description": "What could not be carried over: a summary and one item per loss."
        },
        "name": {
          "description": "The new design's name.",
          "type": "string"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file imported.",
          "type": "string"
        },
        "plugin": {
          "description": "That importer plugin's name.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "format",
        "plugin",
        "name",
        "features",
        "errors",
        "bodies",
        "loss_report"
      ],
      "type": "object"
    },
    "LossItem": {
      "additionalProperties": false,
      "description": "One thing an importer could not carry over as it was.",
      "properties": {
        "code": {
          "description": "The importer's stable code for this kind of loss, for bug reports. Shown under Details.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "type": "string"
        },
        "severity": {
          "$ref": "#/$defs/LossSeverity"
        },
        "subject": {
          "default": "",
          "description": "What it is about: a feature, body or part name. May be empty.",
          "type": "string"
        },
        "title": {
          "description": "What kind of loss it is, in the user's words, the same for every item of that kind\n(\"Parts of the file kept as they are\"): the host shows one line per title with its count.\nMay be empty; the item then stands on its own.",
          "type": "string"
        }
      },
      "required": [
        "severity",
        "subject",
        "message"
      ],
      "type": "object"
    },
    "LossReport": {
      "additionalProperties": false,
      "description": "What an importer returns besides the design: what it could not carry over. The host shows\nthe summary and items to the user; `details` is the importer's own data, kept for programs.",
      "properties": {
        "details": true,
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "items": {
          "default": [],
          "items": {
            "$ref": "#/$defs/LossItem"
          },
          "type": "array"
        },
        "summary": {
          "default": "",
          "type": "string"
        }
      },
      "required": [
        "summary",
        "items"
      ],
      "type": "object"
    },
    "LossSeverity": {
      "description": "How bad one loss is: kept with a note, carried over in a lesser form, or left out.",
      "enum": [
        "info",
        "degraded",
        "dropped"
      ],
      "type": "string"
    },
    "NewerFileReport": {
      "description": "What `doc.open` says about a design a newer SolidCraft saved.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The design file format it was saved in.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "not_understood": {
          "description": "What this version couldn't read, by name; saving keeps it.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "notice": {
          "description": "What to tell the user.",
          "type": "string"
        },
        "reads_up_to": {
          "description": "The newest format this version reads.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "unknown_changes": {
          "description": "The format changes it names that this version doesn't know.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "format",
        "reads_up_to",
        "unknown_changes",
        "not_understood",
        "notice"
      ],
      "type": "object"
    },
    "OpenElsewhere": {
      "description": "Another SolidCraft that has the design open, from its lock file.",
      "properties": {
        "app": {
          "description": "The SolidCraft version that holds the lock.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "host": {
          "description": "The computer's name.",
          "type": "string"
        },
        "opened": {
          "description": "When it opened the design (Unix seconds).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "user": {
          "description": "The user's name.",
          "type": "string"
        }
      },
      "required": [
        "host",
        "user",
        "app",
        "opened"
      ],
      "type": "object"
    },
    "OpenFileResult": {
      "description": "What `drawing.open_file` returns, and `doc.open` with a drawing file as `drawing_file`.",
      "properties": {
        "design": {
          "description": "The design file it draws.",
          "type": "string"
        },
        "drawing": {
          "description": "The drawing's id in the design, now the drawing open.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The drawing's name.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The drawing file.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "drawing",
        "name",
        "design"
      ],
      "type": "object"
    },
    "OpenedDesign": {
      "description": "What `doc.open` returns when it loads a design from its file.",
      "properties": {
        "drawing_file": {
          "anyOf": [
            {
              "$ref": "#/$defs/OpenFileResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "Only when a drawing file (`.scdwg`) was opened: the drawing, now open on the design it draws."
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "link_warning": {
          "description": "The component dependency check's warning, also included in `warnings`.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The design's name.",
          "type": "string"
        },
        "newer_file": {
          "anyOf": [
            {
              "$ref": "#/$defs/NewerFileReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "Only when a newer SolidCraft saved the design: it opened all the same, and what this\nversion can't read is named here and kept by saving."
        },
        "open_elsewhere": {
          "anyOf": [
            {
              "$ref": "#/$defs/OpenElsewhere"
            },
            {
              "type": "null"
            }
          ],
          "description": "Only when another SolidCraft has the design open (its lock file is fresh)."
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "print_faces_left_out": {
          "description": "The bodies the opened design shows, by their shown names (each placement of a component\nby its own), whose print faces (`body.print_face`) the file held and the design opened\nwithout, because print faces are not kept (#11512). Empty when there were none or they\nare kept.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "read_only": {
          "description": "Only with `read_only`, or when the file is read-only on disk: true.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "read_only_on_disk": {
          "description": "Only when the design opened read-only because its file is read-only on disk (a file a PDM\nchecked in, mode 444, or the read-only attribute on Windows): true.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "signature": {
          "anyOf": [
            {
              "$ref": "#/$defs/SignatureReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `verify: true`, when the file carries a signature: what verification found."
        },
        "warnings": {
          "description": "Notices about component link cycles, then with `newer_file` its notice and a line for each\npart this version didn't read. Also what reading a linked design said, and, when a lock\nfile left by an app that is gone (its process ended, its process id now belongs to another\nprogram, or it was not refreshed for three minutes) stood beside the design, a line saying\nso and whether it was removed (it is left in place when the design opens read-only).",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "name",
        "print_faces_left_out"
      ],
      "type": "object"
    },
    "OpenedDrawing": {
      "description": "What `doc.open` returns for a `.dxf` or `.svg` drawing: what `sketch.insert_dxf` or\n`sketch.insert_svg` returned for it, and the new design's.",
      "properties": {
        "created_sketch": {
          "description": "The sketch made for it; null when one was already being edited.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "curves": {
          "description": "How many curves were added.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "info": {
          "description": "The sketch's solve report, `{solved, dof}`, or null when it has none."
        },
        "name": {
          "description": "The design's name.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch that holds the drawing.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "texts": {
          "description": "How many texts were added.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "warnings": {
          "description": "Warnings from the drawing importer (for example, unmirrored text letters on a single flip).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "sketch",
        "created_sketch",
        "curves",
        "texts",
        "info",
        "path",
        "name",
        "features",
        "errors"
      ],
      "type": "object"
    },
    "OpenedFile": {
      "description": "What `doc.open` returns for a STEP, IGES, FreeCAD, Rhino, 3MF, STL, OBJ or glTF file.",
      "properties": {
        "board_path": {
          "description": "A KiCad PCB opened from a project file: the board file that was read.",
          "type": [
            "string",
            "null"
          ]
        },
        "board_solid": {
          "description": "A KiCad PCB whose substrate came in as a solid rather than a mesh.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "bodies": {
          "description": "The bodies the file made, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The component made for the file (its id); it is the one being worked in.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "component_name": {
          "description": "The component's name.",
          "type": "string"
        },
        "content_sha256": {
          "description": "STEP and IGES only: the SHA-256 of the file's exact bytes, as lower-case hex.",
          "type": [
            "string",
            "null"
          ]
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "exporter": {
          "description": "STEP and IGES only, when the program that wrote the file is known to have a fixed up\ndirection: its name.",
          "type": [
            "string",
            "null"
          ]
        },
        "exporter_up": {
          "description": "With `exporter`: the direction that program's files have up, `z` or `y`.",
          "type": [
            "string",
            "null"
          ]
        },
        "features": {
          "description": "How many features the design has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features_added": {
          "description": "A FreeCAD file only, with `history`: the ids of the features the rebuild added (with\n`sketches`, the sketches).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "history": {
          "description": "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt;\n`\"sketches\"` when its sketches came in beside its solids, or alone when it has none;\nabsent when its solids came in alone as one Import feature.",
          "type": [
            "string",
            "null"
          ]
        },
        "import_reused": {
          "description": "STEP and IGES only: true when an unchanged earlier import was reused from the local\nsaved-model cache, false when the file was imported afresh.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "moved_to_origin": {
          "description": "A mesh file opened with `origin`: the shift [x, y, z] that moved it to the origin.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "occurrence": {
          "description": "The component's occurrence in the design; null when it has none.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "pmi": {
          "anyOf": [
            {
              "$ref": "#/$defs/PmiRead"
            },
            {
              "type": "null"
            }
          ],
          "description": "A STEP file opened with `pmi: true`: what of its semantic PMI came in."
        },
        "representations": {
          "description": "A STEP file that gives several shapes of a part, naming all but one as alternatives: every\nshape of each such part, and which one its bodies come from.",
          "items": {
            "$ref": "#/$defs/StepRepresentation"
          },
          "type": "array"
        },
        "rigid_members": {
          "description": "How many occurrences the import's rigid group holds together; only when there are subcomponents.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "stand_up": {
          "description": "Only when `up` turned the file Y up to Z up: the occurrence that was turned.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "step_tasks": {
          "description": "Source work instructions from an AP242 Edition 4 text file. See `file.insert_step`.",
          "items": {
            "$ref": "#/$defs/StepTask"
          },
          "type": "array"
        },
        "subcomponents": {
          "description": "How many components below it an assembly's parts and sub-assemblies made; only when there\nare some.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "system": {
          "description": "STEP and IGES only: the system that wrote the file, as its header says.",
          "type": [
            "string",
            "null"
          ]
        },
        "warnings": {
          "description": "What the reading could not carry over, then each part SMLib's check of the parts finds\nneeds repair (when the session waits for that check).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "bodies",
        "warnings",
        "component",
        "component_name",
        "occurrence"
      ],
      "type": "object"
    },
    "OpenedPointCloud": {
      "description": "What `doc.open` returns for a point cloud file.",
      "properties": {
        "bounds": {
          "description": "The box round the cloud in the design, `[[x, y, z], [x, y, z]]` in mm; null for no points.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "cloud": {
          "description": "The cloud's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "errors": {
          "description": "Always 0.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "Always 0: a point cloud is not a feature.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "description": "The file opened.",
          "type": "string"
        },
        "points": {
          "description": "How many points were kept.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "source_points": {
          "description": "How many points the file has.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "warnings": {
          "description": "What the reading could not carry over.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "cloud",
        "points",
        "source_points",
        "bounds",
        "warnings"
      ],
      "type": "object"
    },
    "PmiRead": {
      "description": "What `file.insert_step` with `pmi: true` brought in of the file's semantic PMI.",
      "properties": {
        "datums": {
          "description": "Datums added, each on its datum feature's faces or edges.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "not_read": {
          "description": "Each datum, tolerance or dimension of the file not brought in, with why.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "plane": {
          "description": "The annotation plane they were put on, on the component of the bodies they are on (the first\nof `planes` when several components have some); none when nothing came in.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "planes": {
          "description": "Every annotation plane made, one on each component that has some. Only when there are several.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "table_sources": {
          "description": "Source records of STEP tables, without applying defaults or adding annotations.",
          "items": {
            "$ref": "#/$defs/PmiTableSource"
          },
          "type": "array"
        },
        "tolerances": {
          "description": "Feature control frames added.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "datums",
        "tolerances"
      ],
      "type": "object"
    },
    "PmiTableLink": {
      "description": "One link. A target outside the table records may name a dimension, unit, view or shape.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "problem": {
          "description": "Why this reference is unresolved.",
          "type": [
            "string",
            "null"
          ]
        },
        "role": {
          "description": "Role within its owner, such as row, cell, dimension or range.",
          "type": "string"
        },
        "target": {
          "description": "File instance number when the slot contains a reference.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "role"
      ],
      "type": "object"
    },
    "PmiTableMeasure": {
      "description": "A measure in the original file, with its own unit.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "quantity": {
          "description": "Type of the measure.",
          "type": "string"
        },
        "unit": {
          "description": "Stated unit name or SI prefix and base.",
          "type": "string"
        },
        "unit_id": {
          "description": "Source record of the unit.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "description": "Number before unit conversion.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "quantity",
        "value",
        "unit_id",
        "unit"
      ],
      "type": "object"
    },
    "PmiTableSource": {
      "description": "One instance of the source file. IDs are local to this file, not model IDs.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "STEP instance number.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "kind": {
          "description": "Long STEP entity name.",
          "type": "string"
        },
        "links": {
          "description": "Outgoing references, preserving the slots of missing members.",
          "items": {
            "$ref": "#/$defs/PmiTableLink"
          },
          "type": "array"
        },
        "measure": {
          "anyOf": [
            {
              "$ref": "#/$defs/PmiTableMeasure"
            },
            {
              "type": "null"
            }
          ],
          "description": "A value in its source unit, never an effective tolerance."
        },
        "name": {
          "description": "Name of the item, representation or relationship.",
          "type": [
            "string",
            "null"
          ]
        },
        "ordered": {
          "description": "True for a list, false for a set. Absent when unknown or inapplicable.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "problem": {
          "description": "Why the instance itself is incomplete or ambiguous.",
          "type": [
            "string",
            "null"
          ]
        },
        "referenced_by": {
          "description": "Source records here that explicitly refer to this one. Empty without a known association.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "text": {
          "description": "Description of a text item.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "kind",
        "links",
        "referenced_by"
      ],
      "type": "object"
    },
    "RepresentationKind": {
      "description": "What a shape of a STEP file is made of.",
      "oneOf": [
        {
          "const": "exact",
          "description": "Exact solids or surfaces.",
          "type": "string"
        },
        {
          "const": "tessellated",
          "description": "Triangles only.",
          "type": "string"
        }
      ]
    },
    "RepresentationStatus": {
      "description": "Whether a shape of a STEP file came in.",
      "oneOf": [
        {
          "const": "used",
          "description": "The part's bodies were made of it.",
          "type": "string"
        },
        {
          "const": "left_out",
          "description": "It shows the same part once more, and is not in the design.",
          "type": "string"
        }
      ]
    },
    "ReusedDesign": {
      "description": "The desktop window reused an open tab. The counts describe the design in memory.",
      "properties": {
        "already_open": {
          "description": "True when the window found the design in an existing tab.",
          "type": "boolean"
        },
        "dirty": {
          "description": "Whether this tab has unsaved changes. A clean tab can still differ from a file changed on disk.",
          "type": "boolean"
        },
        "errors": {
          "description": "How many of them failed to evaluate.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "features": {
          "description": "How many features the tab holds, including unsaved edits.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The design's name in the tab.",
          "type": "string"
        },
        "path": {
          "description": "The file the tab has open.",
          "type": "string"
        },
        "read_only": {
          "description": "True when the tab is read-only. Left out otherwise.",
          "type": "boolean"
        },
        "read_only_on_disk": {
          "description": "True when the tab is read-only because its file is read-only on disk, not because the open\nasked for it. Left out otherwise.",
          "type": "boolean"
        },
        "reloaded": {
          "description": "False when the window kept the tab's design without loading the file again.",
          "type": "boolean"
        }
      },
      "required": [
        "path",
        "features",
        "errors",
        "name",
        "already_open",
        "reloaded",
        "dirty"
      ],
      "type": "object"
    },
    "SignatureRecord": {
      "description": "One signed save, as a signature check reports it.",
      "properties": {
        "author": {
          "description": "The name the signer wrote, if any.",
          "type": [
            "string",
            "null"
          ]
        },
        "covered": {
          "description": "This record covers the file's current content.",
          "type": "boolean"
        },
        "created": {
          "description": "The signer's clock, in Unix seconds, if it wrote one; not authenticated.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The design format that save wrote.",
          "type": "string"
        },
        "key_id": {
          "description": "The OpenPGP signing key's fingerprint, or the COSE key's SHA-256, in hex.",
          "type": "string"
        },
        "method": {
          "description": "`ed25519` for a COSE record, `openpgp` for a GnuPG one.",
          "type": "string"
        },
        "user_id": {
          "description": "The OpenPGP key's primary user id.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "method",
        "key_id",
        "format",
        "covered"
      ],
      "type": "object"
    },
    "SignatureReport": {
      "description": "What a signature check found: the reply of `file.verify`, and part of `doc.open`'s when it\nverified the design.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why the signature is invalid or unsupported.",
          "type": [
            "string",
            "null"
          ]
        },
        "records": {
          "description": "The records, oldest first; the last is the newest save.",
          "items": {
            "$ref": "#/$defs/SignatureRecord"
          },
          "type": "array"
        },
        "status": {
          "description": "`unsigned`, `valid`, `not_covered`, `invalid` or `unsupported`.",
          "type": "string"
        },
        "truncated": {
          "description": "Older records were dropped: the history is incomplete but the newest record names this\nfile's first record.",
          "type": "boolean"
        }
      },
      "required": [
        "status",
        "truncated",
        "records"
      ],
      "type": "object"
    },
    "StepRepresentation": {
      "description": "One shape of a part a STEP file gives several shapes of.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/RepresentationKind",
          "description": "What the shape is made of."
        },
        "name": {
          "description": "The shape's own name in the file (`LOD_1`); left out when it has none.",
          "type": [
            "string",
            "null"
          ]
        },
        "part": {
          "description": "The part's name in the file.",
          "type": "string"
        },
        "status": {
          "$ref": "#/$defs/RepresentationStatus",
          "description": "Whether it came in."
        }
      },
      "required": [
        "part",
        "kind",
        "status"
      ],
      "type": "object"
    },
    "StepTask": {
      "description": "A supplied task, relationship, condition or target. References never denote design objects.",
      "properties": {
        "cycle": {
          "description": "For links in cycles: `loop_return` leaving a loop element, or `unmarked` for a cycle without one.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Part 21 entity number within this file.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "issues": {
          "description": "Missing and unsupported references or invalid records. Conditions are never evaluated.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "kind": {
          "description": "STEP entity type, including the distinction between concurrent and simultaneous groups.",
          "type": "string"
        },
        "references": {
          "additionalProperties": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "description": "Named references, each with one entity number or the members of a SET in id order.",
          "type": "object"
        },
        "source_file": {
          "description": "For STEP XML, the selected part file relative to the assembly. All references stay in that file.",
          "type": [
            "string",
            "null"
          ]
        },
        "text": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "Literal attributes, including relationship names and condition descriptions.",
          "type": "object"
        }
      },
      "required": [
        "id",
        "kind",
        "text",
        "references",
        "issues"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/OpenedDesign",
      "description": "A SolidCraft design."
    },
    {
      "$ref": "#/$defs/ReusedDesign",
      "description": "The desktop window reused the design already open in a tab."
    },
    {
      "$ref": "#/$defs/OpenedDrawing",
      "description": "A `.dxf` or `.svg` drawing."
    },
    {
      "$ref": "#/$defs/OpenedPointCloud",
      "description": "A point cloud."
    },
    {
      "$ref": "#/$defs/OpenedFile",
      "description": "A STEP, IGES, FreeCAD, Rhino or mesh file."
    },
    {
      "$ref": "#/$defs/ImportedDesign",
      "description": "A file an importer plugin made into a new, unsaved design, with its loss report."
    }
  ],
  "description": "What `file.revert_saved` replies: what `doc.open` says of the file, and the design's new id.",
  "properties": {
    "document_id": {
      "description": "The id the design has from now on. The one it had before the revert names no open design.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "document_id"
  ],
  "title": "RevertedDesign",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ reads the active design again from the file it was opened or saved as, as File > Revert to Saved does, and answers as doc.open does, with document_id, the id the design has from now on. It never asks: unsaved changes are lost, and the history with them. A design with no file yet, and a file that is gone or unreadable, are refused and leave the design as it is
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "file.revert_saved",
  "label": "Revert to Saved",
  "panel": "",
  "params": "→ reads the active design again from the file it was opened or saved as, as File > Revert to Saved does, and answers as doc.open does, with document_id, the id the design has from now on. It never asks: unsaved changes are lost, and the history with them. A design with no file yet, and a file that is gone or unreadable, are refused and leave the design as it is",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | output: modified |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
