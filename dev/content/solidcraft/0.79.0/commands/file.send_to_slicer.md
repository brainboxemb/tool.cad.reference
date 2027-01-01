{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.send_to_slicer",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.send_to_slicer.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.send_to_slicer.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.send_to_slicer.json)

Send to Slicer

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (5aa5a232)](https://github.com/tangency-labs/solidcraft/tree/5aa5a2321c2b3c37799ce69174d7ccbf438618ff)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | slicer: id or name from file.slicers, or a program the user added under Custom…; bodies?: \[names\] (default: the selected bodies; in a 3MF, two or more bodies of one placed component are one object with parts, so the slicer keeps them where they are to each other, laid as one on the print face of its one body that has one); objects?: component\|body (3MF only; default component: as \`bodies\` says; body: each body an object of its own, laid on its own print face, so the slicer can arrange the bodies of one component apart); wait?: block\|return\|no (default block: a slicer that drops a file at a cold start is started alone and the call waits up to 10 s for it to be ready, then sends; return: start it and answer \{starting\}; no: send now); single\_instance?: bool (default true: PrusaSlicer, SuperSlicer and Cura load the file in the window that is open; OrcaSlicer and Bambu Studio do it only with their own setting for one window on, and the reply's one\_window\_setting names that setting when it is off); format?: 3mf\|stl\|3mf-tagged\|step (default 3mf, in millimetres; a 3MF that can't be written goes as STL; step: the bodies as exact B-rep with their colours, which the slicer meshes itself, for slicers that read STEP); name?: the file's name without extension, as the slicer shows it (default: the body's name when one body is sent, else the design's, and a code that tells designs and body selections apart; a given name is used as it is, so two sends under one name share one file; not used with copy\_to, whose file is named the same way without the code; refused when it is blank, over 240 bytes, starts or ends with a space or a dot, holds / \\ : \* ? " \< \> \| or a control character, or is a name Windows keeps for a device, such as CON or NUL); copy\_to?: a folder to keep the file in instead (made if missing): it is named after the design, or the body when one is sent, with the next free -v\<N\>, and the reply has \`version\` and \`copy\`; copy\_overwrite?: bool (default false; with copy\_to: one file named after the design or the one body, replaced each time) → saves the bodies in this user's slicer folder and opens the file in the slicer. The file name stays the same for the same design and bodies, so sending again replaces it (use the slicer's Reload from disk); with copy\_to the slicer opens the file in that folder instead |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
slicer: id or name from file.slicers, or a program the user added under Custom…; bodies?: [names] (default: the selected bodies; in a 3MF, two or more bodies of one placed component are one object with parts, so the slicer keeps them where they are to each other, laid as one on the print face of its one body that has one); objects?: component|body (3MF only; default component: as `bodies` says; body: each body an object of its own, laid on its own print face, so the slicer can arrange the bodies of one component apart); wait?: block|return|no (default block: a slicer that drops a file at a cold start is started alone and the call waits up to 10 s for it to be ready, then sends; return: start it and answer {starting}; no: send now); single_instance?: bool (default true: PrusaSlicer, SuperSlicer and Cura load the file in the window that is open; OrcaSlicer and Bambu Studio do it only with their own setting for one window on, and the reply's one_window_setting names that setting when it is off); format?: 3mf|stl|3mf-tagged|step (default 3mf, in millimetres; a 3MF that can't be written goes as STL; step: the bodies as exact B-rep with their colours, which the slicer meshes itself, for slicers that read STEP); name?: the file's name without extension, as the slicer shows it (default: the body's name when one body is sent, else the design's, and a code that tells designs and body selections apart; a given name is used as it is, so two sends under one name share one file; not used with copy_to, whose file is named the same way without the code; refused when it is blank, over 240 bytes, starts or ends with a space or a dot, holds / \ : * ? " < > | or a control character, or is a name Windows keeps for a device, such as CON or NUL); copy_to?: a folder to keep the file in instead (made if missing): it is named after the design, or the body when one is sent, with the next free -v<N>, and the reply has `version` and `copy`; copy_overwrite?: bool (default false; with copy_to: one file named after the design or the one body, replaced each time) → saves the bodies in this user's slicer folder and opens the file in the slicer. The file name stays the same for the same design and bodies, so sending again replaces it (use the slicer's Reload from disk); with copy_to the slicer opens the file in that folder instead
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mesh_export",
  "id": "file.send_to_slicer",
  "label": "Send to Slicer",
  "panel": "FILES",
  "params": "slicer: id or name from file.slicers, or a program the user added under Custom…; bodies?: [names] (default: the selected bodies; in a 3MF, two or more bodies of one placed component are one object with parts, so the slicer keeps them where they are to each other, laid as one on the print face of its one body that has one); objects?: component|body (3MF only; default component: as `bodies` says; body: each body an object of its own, laid on its own print face, so the slicer can arrange the bodies of one component apart); wait?: block|return|no (default block: a slicer that drops a file at a cold start is started alone and the call waits up to 10 s for it to be ready, then sends; return: start it and answer {starting}; no: send now); single_instance?: bool (default true: PrusaSlicer, SuperSlicer and Cura load the file in the window that is open; OrcaSlicer and Bambu Studio do it only with their own setting for one window on, and the reply's one_window_setting names that setting when it is off); format?: 3mf|stl|3mf-tagged|step (default 3mf, in millimetres; a 3MF that can't be written goes as STL; step: the bodies as exact B-rep with their colours, which the slicer meshes itself, for slicers that read STEP); name?: the file's name without extension, as the slicer shows it (default: the body's name when one body is sent, else the design's, and a code that tells designs and body selections apart; a given name is used as it is, so two sends under one name share one file; not used with copy_to, whose file is named the same way without the code; refused when it is blank, over 240 bytes, starts or ends with a space or a dot, holds / \\ : * ? \" < > | or a control character, or is a name Windows keeps for a device, such as CON or NUL); copy_to?: a folder to keep the file in instead (made if missing): it is named after the design, or the body when one is sent, with the next free -v<N>, and the reply has `version` and `copy`; copy_overwrite?: bool (default false; with copy_to: one file named after the design or the one body, replaced each time) → saves the bodies in this user's slicer folder and opens the file in the slicer. The file name stays the same for the same design and bodies, so sending again replaces it (use the slicer's Reload from disk); with copy_to the slicer opens the file in that folder instead",
  "ribbon": [
    {
      "group": "Files",
      "in_menu": true,
      "label": "Send to Slicer",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "INSERT"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | unchanged |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
