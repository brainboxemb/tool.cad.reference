{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.interference",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.interference.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.interference.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.interference.json)

## Input JSON Schema

Find the pairs of solid bodies that share volume, in world placement, and how much. Pairs are ruled out by their boxes and certified contact. The solid pairs left are intersected exactly, slowest first, within \`budget\_s\`. Mesh bodies aren't intersected: each is listed in \`unchecked\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` against ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Only pairs with one body in \`bodies\` and the other here, as in \`inspect.clearance\`. A name that is no body is refused. \`"\*"\`: every body, so \`bodies\` are checked against the rest of the design (a step's delta hints this for the bodies it made or moved). Default (or \`null\`): every pair of \`bodies\`. |  |
| ` bodies ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The bodies to check, by name. Default (or \`null\`): every body (but those in \`against\`, when it is given). A name that is no body is refused. |  |
| ` budget_s ` | ` number \| null ` | No | The seconds the exact checks may take, above 0, at most 86400 (a day). Pairs not finished by then are listed in \`unchecked\`, and the call returns. Default (or \`null\`): 240. | default: ` null `; maximum: ` 86400.0 `; exclusiveMinimum: ` 0 ` |
| ` envelopes ` | ` boolean \| null ` | No | Component envelopes (\`solid.bounding\_solid\` with \`component\`) are left out unless named (the default, false); true checks each one instead of the bodies inside it, and a body named inside one means it. An envelope is never paired with a body inside it. | default: ` null ` |
| ` exclude_pairs ` | ` array \| null ` | No | Pairs left out, such as a pin in its hole: \`\[a, b\]\`, each side a body's world name or an occurrence's id or name, matching every body under it. \`\[a, b, reason\]\` also declares the overlap intended for the rest of the session: later checks call it \`intended: declared (reason)\` and a step's \`delta\` leaves it out. Default: none. |  |
| ` ignore_thread_engagement ` | ` boolean \| null ` | No | True leaves out of \`interferences\` a threaded part in a tapped hole of its own thread (same designation, same axis, threads overlapping along it): the screw of the library and its tapped hole share the thread's volume by design. They stay listed in \`thread\_engagements\`. Default false: they are reported as any other pair. | default: ` null ` |
| ` limit ` | ` integer \| null ` | No | List only the largest this many overlaps in \`interferences\`, by volume, largest first (0: none listed, for the totals alone). \`count\` still counts them all, and \`total\_volume\_mm3\` and \`omitted\` say what the list leaves out. Default (or \`null\`): all of them, as before. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` skip_within ` | ` enum ` | No | Pairs not to check: of bodies of one occurrence (\`occurrence\`), or inside one placed component, its subcomponents included (\`component\`), as in \`inspect.clearance\`. Default (or \`null\`): every pair. | enum: ` ["occurrence", "component", null] ` |
| ` thread_from_drill ` | ` boolean \| null ` | No | True reads a threaded part of the library in a plain hole of another body as a thread engagement when a bore on the screw's axis, over its threaded stretch, is between the thread's minor diameter and its tap drill (0.1 mm over), no thread is declared on that axis in the body, and the volume the two share is no more than the thread's ring holds over the length bore and thread overlap: a tapped hole drawn as a drilled one. Such a pair is listed in \`assumed\_thread\_engagements\` (an assumption, to be checked) instead of \`interferences\`. A hole smaller than the minor diameter, or any volume the ring does not explain (a head sunk into the body, a hole too short), stays an interference. Default false: the reply is as without it. | default: ` null ` |


### Structure: ` against `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` exclude_pairs `

- ` Array item ` — [` ExcludedPair `](#input-json-schema-type-excludedpair)

### Referenced types

#### Input JSON Schema type ExcludedPair

` array<not specified> `

\[a, b\]: a pair left out; \[a, b, reason\]: an overlap declared intended, with why. minItems: ` 2 `; maxItems: ` 3 `

- ` Item 1 ` — [` PartRef `](#input-json-schema-type-partref)
- ` Item 2 ` — [` PartRef `](#input-json-schema-type-partref)
- ` Item 3 ` — ` string `: minLength: ` 1 `

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ExcludedPair": {
      "description": "[a, b]: a pair left out; [a, b, reason]: an overlap declared intended, with why.",
      "maxItems": 3,
      "minItems": 2,
      "prefixItems": [
        {
          "$ref": "#/$defs/PartRef"
        },
        {
          "$ref": "#/$defs/PartRef"
        },
        {
          "minLength": 1,
          "type": "string"
        }
      ],
      "type": "array"
    },
    "NameList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names (at most 10000)."
    },
    "PartRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Find the pairs of solid bodies that share volume, in world placement, and how much. Pairs are\nruled out by their boxes and certified contact. The solid pairs left are intersected exactly,\nslowest first, within `budget_s`. Mesh bodies aren't intersected: each is listed in\n`unchecked`.",
  "properties": {
    "against": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Only pairs with one body in `bodies` and the other here, as in `inspect.clearance`. A\nname that is no body is refused. `\"*\"`: every body, so `bodies` are checked against the\nrest of the design (a step's delta hints this for the bodies it made or moved). Default\n(or `null`): every pair of `bodies`."
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to check, by name. Default (or `null`): every body (but those in `against`,\nwhen it is given). A name that is no body is refused."
    },
    "budget_s": {
      "default": null,
      "description": "The seconds the exact checks may take, above 0, at most 86400 (a day). Pairs not finished\nby then are listed in `unchecked`, and the call returns. Default (or `null`): 240.",
      "exclusiveMinimum": 0,
      "maximum": 86400.0,
      "type": [
        "number",
        "null"
      ]
    },
    "envelopes": {
      "default": null,
      "description": "Component envelopes (`solid.bounding_solid` with `component`) are left out unless named\n(the default, false); true checks each one instead of the bodies inside it, and a body\nnamed inside one means it. An envelope is never paired with a body inside it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "exclude_pairs": {
      "description": "Pairs left out, such as a pin in its hole: `[a, b]`, each side a body's world name or an\noccurrence's id or name, matching every body under it. `[a, b, reason]` also declares the\noverlap intended for the rest of the session: later checks call it `intended: declared\n(reason)` and a step's `delta` leaves it out. Default: none.",
      "items": {
        "$ref": "#/$defs/ExcludedPair"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "ignore_thread_engagement": {
      "default": null,
      "description": "True leaves out of `interferences` a threaded part in a tapped hole of its own thread\n(same designation, same axis, threads overlapping along it): the screw of the library and\nits tapped hole share the thread's volume by design. They stay listed in\n`thread_engagements`. Default false: they are reported as any other pair.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "limit": {
      "default": null,
      "description": "List only the largest this many overlaps in `interferences`, by volume, largest first (0: none\nlisted, for the totals alone). `count` still counts them all, and `total_volume_mm3` and\n`omitted` say what the list leaves out. Default (or `null`): all of them, as before.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "skip_within": {
      "description": "Pairs not to check: of bodies of one occurrence (`occurrence`), or inside one placed\ncomponent, its subcomponents included (`component`), as in `inspect.clearance`. Default\n(or `null`): every pair.",
      "enum": [
        "occurrence",
        "component",
        null
      ]
    },
    "thread_from_drill": {
      "default": null,
      "description": "True reads a threaded part of the library in a plain hole of another body as a thread\nengagement when a bore on the screw's axis, over its threaded stretch, is between the\nthread's minor diameter and its tap drill (0.1 mm over), no thread is declared on that axis\nin the body, and the volume the two share is no more than the thread's ring holds over the\nlength bore and thread overlap: a tapped hole drawn as a drilled one. Such a pair is listed\nin `assumed_thread_engagements` (an assumption, to be checked) instead of `interferences`.\nA hole smaller than the minor diameter, or any volume the ring does not explain (a head\nsunk into the body, a hole too short), stays an interference. Default false: the reply is\nas without it.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "InterferenceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.interference\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boolean_ms ` | ` number ` | Yes | The kernel's boolean and tessellation time, summed over the pairs, in ms. | format: ` "double" ` |
| ` budget_exceeded ` | ` boolean ` | Yes | Whether it ran out. |  |
| ` budget_s ` | ` number ` | Yes | The time budget, in seconds. | format: ` "double" ` |
| ` checked ` | ` integer ` | Yes | How many solid bodies were checked (with \`against\`: those of \`bodies\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` count ` | ` integer ` | Yes | How many. Check \`pairs\_below\_threshold\` and \`unchecked\` even when this is zero. All of them, whatever \`limit\` lists. | minimum: ` 0 `; format: ` "uint" ` |
| ` interferences ` | ` array ` of ([` PlacedOverlap `](#output-json-schema-type-placedoverlap)) | Yes | The pairs above the volume threshold, with the volume, its surface area, its box and its centre. |  |
| ` ms ` | ` number ` | Yes | The time the whole call took, in ms. | format: ` "double" ` |
| ` pairs_below_threshold ` | ` integer ` | Yes | Pairs with a measured positive volume at or below 1e-9 × max(size, 1 mm)³, excluded from \`count\`. Size is the first body's bounding box diagonal. For envelopes the smaller size applies and such pairs are listed in \`unchecked\` instead. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_candidate ` | ` integer ` | Yes | The pairs whose boxes overlap. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_cleared ` | ` integer ` | Yes | Of those, the pairs cleared by their exact boxes or exact contact test, without a boolean. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_excluded ` | ` integer ` | Yes | The pairs left out by \`exclude\_pairs\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_intersected ` | ` integer ` | Yes | The pairs intersected exactly. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_not_checked ` | ` integer ` | Yes | The pairs not finished within the time budget. | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped_pairs ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` slowest ` | ` array ` of ([` PairTime `](#output-json-schema-type-pairtime)) | Yes | The slowest pairs, at most 8, slowest first. |  |
| ` tessellate_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` threads ` | ` integer ` | Yes | The worker threads the exact checks ran on; 0: on the calling thread. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean ` | Yes | Whether more than 20000 pairs had overlapping boxes, so \`skipped\_pairs\` were left out. |  |
| ` unchecked ` | ` array ` of ([` PlacedUnchecked `](#output-json-schema-type-placedunchecked)) | Yes | The pairs that couldn't be checked, with the reason (a boolean that failed, or the time budget ran out), and each mesh body (\`b\` is then \`null\`). |  |
| ` assumed_thread_engagements ` | ` array ` of ([` AssumedThreadEngagement `](#output-json-schema-type-assumedthreadengagement)) | No | With \`thread\_from\_drill\`: the pairs left out of \`interferences\` that are a threaded part in a plain hole at the tap-drill diameter of its thread, with no thread declared on the hole. Each says it is an assumption. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Why nothing was compared, when the call's parameters make no pair of solid bodies (one body in \`bodies\` and no \`against\`, or nothing for \`against\`). Absent otherwise. |  |
| ` omitted ` | ` integer \| null ` | No | With \`limit\`: how many of the \`count\` overlaps \`interferences\` leaves out (the smaller ones). Absent without \`limit\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` thread_engagements ` | ` array ` of ([` ThreadEngagement `](#output-json-schema-type-threadengagement)) | No | The pairs of \`interferences\` that are a threaded part in a tapped hole of its own thread. Absent when there are none; left out of \`interferences\` and \`count\` with \`ignore\_thread\_engagement\`. |  |
| ` thread_hand_mismatches ` | ` array ` of ([` ThreadHandMismatch `](#output-json-schema-type-threadhandmismatch)) | No | The pairs of \`interferences\` that are a threaded part on the axis of a tapped hole of its size but of the other hand: why they are no thread engagement. They stay in \`interferences\`. Absent when there are none. |  |
| ` total_volume_mm3 ` | ` number \| null ` | No | With \`limit\`: the volume all \`count\` overlaps share together (mm³). Absent without \`limit\`. | format: ` "double" ` |


### Structure: ` assumed_thread_engagements `

- ` Array item ` — [` AssumedThreadEngagement `](#output-json-schema-type-assumedthreadengagement)

### Structure: ` interferences `

- ` Array item ` — [` PlacedOverlap `](#output-json-schema-type-placedoverlap)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` slowest `

- ` Array item ` — [` PairTime `](#output-json-schema-type-pairtime)

### Structure: ` thread_engagements `

- ` Array item ` — [` ThreadEngagement `](#output-json-schema-type-threadengagement)

### Structure: ` thread_hand_mismatches `

- ` Array item ` — [` ThreadHandMismatch `](#output-json-schema-type-threadhandmismatch)

### Structure: ` unchecked `

- ` Array item ` — [` PlacedUnchecked `](#output-json-schema-type-placedunchecked)

### Referenced types

#### Output JSON Schema type AssumedThreadEngagement

` object `

A threaded part in a plain hole no thread is declared on, read as tapped because the hole is the tap-drill diameter of the screw's thread: a guess (\`thread\_from\_drill\`), not a thread the design records. Shared with \`inspect.interference\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The body with the external thread (the screw). |  |
| ` assumed_thread ` | ` string ` | Yes | The thread the hole is taken to be tapped to: the screw's designation (\`M6\`). |  |
| ` assumption ` | ` string ` | Yes | Says this is an assumption: no thread is declared on \`b\` here, and gives the hole read and the range of diameters the thread's drill allows. |  |
| ` b ` | ` string ` | Yes | The body with the plain hole. |  |
| ` engagement_length_mm ` | ` number ` | Yes | How far the bore and the screw's threaded stretch overlap along the axis (mm). | format: ` "double" ` |
| ` hole_diameter_mm ` | ` number ` | Yes | The diameter of the hole as read from its cylindrical face (mm). | format: ` "double" ` |
| ` volume_mm3 ` | ` number ` | Yes | The volume the two share (mm³): at most the thread's ring over \`engagement\_length\_mm\`. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OverlapBounds

` object `

A box, by its corners.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PairTime

` object `

The time one pair's exact check took, in ms.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` boolean_ms ` | ` number ` | Yes | The kernel's boolean time within it. | format: ` "double" ` |
| ` ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` tessellate_ms ` | ` number ` | Yes | The kernel's tessellation time within it. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PartPlace

` object `

Where a body of a reported pair sits in the assembly: in an assembly of copies, which copy.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` string ` | Yes | The component the body is in ("" at the top level). |  |
| ` path ` | ` array ` of (` string `) | Yes | The occurrences it is placed through, from the top: their names. |  |
| ` path_ids ` | ` array ` of (` integer `) | Yes | The same occurrences' ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlacedOverlap

` object `

A pair that shares volume, and where each body sits in the assembly.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` a_part ` | [` PartPlace `](#output-json-schema-type-partplace) | Yes |  |  |
| ` area_mm2 ` | ` number ` | Yes | The area of the shared volume's surface (mm²). | format: ` "double" ` |
| ` b ` | ` string ` | Yes |  |  |
| ` b_part ` | [` PartPlace `](#output-json-schema-type-partplace) | Yes |  |  |
| ` bbox ` | [` OverlapBounds `](#output-json-schema-type-overlapbounds) | Yes |  |  |
| ` center ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` intent ` | ` string ` | Yes | \`unintended\`, or \`intended: \` and why: \`declared (reason)\` (\`exclude\_pairs\` with a reason), \`combined by \<feature\>\` (a Combine takes both bodies) or \`thread engagement (M6)\`. An unintended overlap is a mistake to fix: move, resize or combine the bodies. |  |
| ` volume_mm3 ` | ` number ` | Yes | The volume they share (mm³). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlacedUnchecked

` object `

A pair or mesh body not checked, and where each body sits in the assembly.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` a_part ` | [` PartPlace `](#output-json-schema-type-partplace) | Yes |  |  |
| ` b ` | ` string \| null ` | Yes | The other body; \`null\` for a mesh body. |  |
| ` b_part ` | [` PartPlace `](#output-json-schema-type-partplace) \| ` null ` | Yes | \`null\` for a mesh body. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number \| null ` | No | Non-boolean minimum distance between the pair (mm), when overlap could not be worked out but the boundary distance was still computable; absent for mesh bodies or when distance could not be computed. | format: ` "double" ` |
| ` exact ` | ` boolean \| null ` | No | \`false\` when \`distance\_mm\` was measured on the meshes, or where the search for the nearest points ended while the gap was still closing; absent when measured on the exact faces and edges or when \`distance\_mm\` is absent. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadEngagement

` object `

A threaded part in a tapped hole of its own thread: the same designation, on the same axis. Shared by \`inspect.clearance\` and \`inspect.interference\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The body with the external thread (the screw). |  |
| ` b ` | ` string ` | Yes | The body with the internal thread (the tapped hole). |  |
| ` designation ` | ` string ` | Yes | The thread's designation, as the screw records it (\`M6\`). |  |
| ` engagement_length_mm ` | ` number ` | Yes | How far the two threads overlap along their common axis (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadHandMismatch

` object `

A threaded part on the axis of a tapped hole of its size and pitch but of the other hand, such as a right-hand screw in a hole of a mirrored body (a body mirror makes a right-hand thread left-hand). Still a collision: it stays in the findings, \`ignore\_thread\_engagement\` or not. Shared by \`inspect.clearance\` and \`inspect.interference\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The body with the external thread (the screw). |  |
| ` b ` | ` string ` | Yes | The body with the internal thread (the tapped hole). |  |
| ` designation ` | ` string ` | Yes | The thread's designation, as the screw records it (\`M6\`). |  |
| ` hole_hand ` | ` string ` | Yes | The tapped hole's hand: \`right\`, \`left\` or \`both\`. |  |
| ` overlap_length_mm ` | ` number ` | Yes | How far the two threaded stretches overlap along their common axis (mm). | format: ` "double" ` |
| ` screw_hand ` | ` string ` | Yes | The screw's hand: \`right\`, \`left\` or \`both\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AssumedThreadEngagement": {
      "description": "A threaded part in a plain hole no thread is declared on, read as tapped because the hole is\nthe tap-drill diameter of the screw's thread: a guess (`thread_from_drill`), not a thread\nthe design records. Shared with `inspect.interference`.",
      "properties": {
        "a": {
          "description": "The body with the external thread (the screw).",
          "type": "string"
        },
        "assumed_thread": {
          "description": "The thread the hole is taken to be tapped to: the screw's designation (`M6`).",
          "type": "string"
        },
        "assumption": {
          "description": "Says this is an assumption: no thread is declared on `b` here, and gives the hole read and\nthe range of diameters the thread's drill allows.",
          "type": "string"
        },
        "b": {
          "description": "The body with the plain hole.",
          "type": "string"
        },
        "engagement_length_mm": {
          "description": "How far the bore and the screw's threaded stretch overlap along the axis (mm).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hole_diameter_mm": {
          "description": "The diameter of the hole as read from its cylindrical face (mm).",
          "format": "double",
          "type": "number"
        },
        "volume_mm3": {
          "description": "The volume the two share (mm³): at most the thread's ring over `engagement_length_mm`.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "assumed_thread",
        "hole_diameter_mm",
        "engagement_length_mm",
        "volume_mm3",
        "assumption"
      ],
      "type": "object"
    },
    "OverlapBounds": {
      "description": "A box, by its corners.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "PairTime": {
      "description": "The time one pair's exact check took, in ms.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "boolean_ms": {
          "description": "The kernel's boolean time within it.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ms": {
          "format": "double",
          "type": "number"
        },
        "tessellate_ms": {
          "description": "The kernel's tessellation time within it.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "ms",
        "boolean_ms",
        "tessellate_ms"
      ],
      "type": "object"
    },
    "PartPlace": {
      "description": "Where a body of a reported pair sits in the assembly: in an assembly of copies, which copy.",
      "properties": {
        "component": {
          "description": "The component the body is in (\"\" at the top level).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The occurrences it is placed through, from the top: their names.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path_ids": {
          "description": "The same occurrences' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "component",
        "path",
        "path_ids"
      ],
      "type": "object"
    },
    "PlacedOverlap": {
      "description": "A pair that shares volume, and where each body sits in the assembly.",
      "properties": {
        "a": {
          "type": "string"
        },
        "a_part": {
          "$ref": "#/$defs/PartPlace"
        },
        "area_mm2": {
          "description": "The area of the shared volume's surface (mm²).",
          "format": "double",
          "type": "number"
        },
        "b": {
          "type": "string"
        },
        "b_part": {
          "$ref": "#/$defs/PartPlace"
        },
        "bbox": {
          "$ref": "#/$defs/OverlapBounds"
        },
        "center": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "intent": {
          "description": "`unintended`, or `intended: ` and why: `declared (reason)` (`exclude_pairs` with a\nreason), `combined by <feature>` (a Combine takes both bodies) or `thread engagement (M6)`.\nAn unintended overlap is a mistake to fix: move, resize or combine the bodies.",
          "type": "string"
        },
        "volume_mm3": {
          "description": "The volume they share (mm³).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "volume_mm3",
        "area_mm2",
        "bbox",
        "center",
        "a_part",
        "b_part",
        "intent"
      ],
      "type": "object"
    },
    "PlacedUnchecked": {
      "description": "A pair or mesh body not checked, and where each body sits in the assembly.",
      "properties": {
        "a": {
          "type": "string"
        },
        "a_part": {
          "$ref": "#/$defs/PartPlace"
        },
        "b": {
          "description": "The other body; `null` for a mesh body.",
          "type": [
            "string",
            "null"
          ]
        },
        "b_part": {
          "anyOf": [
            {
              "$ref": "#/$defs/PartPlace"
            },
            {
              "type": "null"
            }
          ],
          "description": "`null` for a mesh body."
        },
        "distance_mm": {
          "description": "Non-boolean minimum distance between the pair (mm), when overlap could not be worked out\nbut the boundary distance was still computable; absent for mesh bodies or when distance\ncould not be computed.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "exact": {
          "description": "`false` when `distance_mm` was measured on the meshes, or where the search for the nearest\npoints ended while the gap was still closing; absent when measured on the exact faces and\nedges or when `distance_mm` is absent.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "reason",
        "a_part",
        "b_part"
      ],
      "type": "object"
    },
    "ThreadEngagement": {
      "description": "A threaded part in a tapped hole of its own thread: the same designation, on the same axis.\nShared by `inspect.clearance` and `inspect.interference`.",
      "properties": {
        "a": {
          "description": "The body with the external thread (the screw).",
          "type": "string"
        },
        "b": {
          "description": "The body with the internal thread (the tapped hole).",
          "type": "string"
        },
        "designation": {
          "description": "The thread's designation, as the screw records it (`M6`).",
          "type": "string"
        },
        "engagement_length_mm": {
          "description": "How far the two threads overlap along their common axis (mm).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "designation",
        "engagement_length_mm"
      ],
      "type": "object"
    },
    "ThreadHandMismatch": {
      "description": "A threaded part on the axis of a tapped hole of its size and pitch but of the other hand,\nsuch as a right-hand screw in a hole of a mirrored body (a body mirror makes a right-hand\nthread left-hand). Still a collision: it stays in the findings, `ignore_thread_engagement`\nor not. Shared by `inspect.clearance` and `inspect.interference`.",
      "properties": {
        "a": {
          "description": "The body with the external thread (the screw).",
          "type": "string"
        },
        "b": {
          "description": "The body with the internal thread (the tapped hole).",
          "type": "string"
        },
        "designation": {
          "description": "The thread's designation, as the screw records it (`M6`).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hole_hand": {
          "description": "The tapped hole's hand: `right`, `left` or `both`.",
          "type": "string"
        },
        "overlap_length_mm": {
          "description": "How far the two threaded stretches overlap along their common axis (mm).",
          "format": "double",
          "type": "number"
        },
        "screw_hand": {
          "description": "The screw's hand: `right`, `left` or `both`.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "designation",
        "screw_hand",
        "hole_hand",
        "overlap_length_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.interference` returns.",
  "properties": {
    "assumed_thread_engagements": {
      "description": "With `thread_from_drill`: the pairs left out of `interferences` that are a threaded part in\na plain hole at the tap-drill diameter of its thread, with no thread declared on the hole.\nEach says it is an assumption. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/AssumedThreadEngagement"
      },
      "type": "array"
    },
    "boolean_ms": {
      "description": "The kernel's boolean and tessellation time, summed over the pairs, in ms.",
      "format": "double",
      "type": "number"
    },
    "budget_exceeded": {
      "description": "Whether it ran out.",
      "type": "boolean"
    },
    "budget_s": {
      "description": "The time budget, in seconds.",
      "format": "double",
      "type": "number"
    },
    "checked": {
      "description": "How many solid bodies were checked (with `against`: those of `bodies`).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "count": {
      "description": "How many. Check `pairs_below_threshold` and `unchecked` even when this is zero. All of them,\nwhatever `limit` lists.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "interferences": {
      "description": "The pairs above the volume threshold, with the volume, its surface area, its box and its centre.",
      "items": {
        "$ref": "#/$defs/PlacedOverlap"
      },
      "type": "array"
    },
    "ms": {
      "description": "The time the whole call took, in ms.",
      "format": "double",
      "type": "number"
    },
    "note": {
      "description": "Why nothing was compared, when the call's parameters make no pair of solid bodies (one body\nin `bodies` and no `against`, or nothing for `against`). Absent otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "omitted": {
      "description": "With `limit`: how many of the `count` overlaps `interferences` leaves out (the smaller\nones). Absent without `limit`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "pairs_below_threshold": {
      "description": "Pairs with a measured positive volume at or below 1e-9 × max(size, 1 mm)³, excluded from\n`count`. Size is the first body's bounding box diagonal. For envelopes the smaller size\napplies and such pairs are listed in `unchecked` instead.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_candidate": {
      "description": "The pairs whose boxes overlap.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_cleared": {
      "description": "Of those, the pairs cleared by their exact boxes or exact contact test, without a boolean.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_excluded": {
      "description": "The pairs left out by `exclude_pairs`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_intersected": {
      "description": "The pairs intersected exactly.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_not_checked": {
      "description": "The pairs not finished within the time budget.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped_pairs": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "slowest": {
      "description": "The slowest pairs, at most 8, slowest first.",
      "items": {
        "$ref": "#/$defs/PairTime"
      },
      "type": "array"
    },
    "tessellate_ms": {
      "format": "double",
      "type": "number"
    },
    "thread_engagements": {
      "description": "The pairs of `interferences` that are a threaded part in a tapped hole of its own thread.\nAbsent when there are none; left out of `interferences` and `count` with\n`ignore_thread_engagement`.",
      "items": {
        "$ref": "#/$defs/ThreadEngagement"
      },
      "type": "array"
    },
    "thread_hand_mismatches": {
      "description": "The pairs of `interferences` that are a threaded part on the axis of a tapped hole of its\nsize but of the other hand: why they are no thread engagement. They stay in\n`interferences`. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/ThreadHandMismatch"
      },
      "type": "array"
    },
    "threads": {
      "description": "The worker threads the exact checks ran on; 0: on the calling thread.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "total_volume_mm3": {
      "description": "With `limit`: the volume all `count` overlaps share together (mm³). Absent without `limit`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "truncated": {
      "description": "Whether more than 20000 pairs had overlapping boxes, so `skipped_pairs` were left out.",
      "type": "boolean"
    },
    "unchecked": {
      "description": "The pairs that couldn't be checked, with the reason (a boolean that failed, or the time\nbudget ran out), and each mesh body (`b` is then `null`).",
      "items": {
        "$ref": "#/$defs/PlacedUnchecked"
      },
      "type": "array"
    }
  },
  "required": [
    "interferences",
    "count",
    "checked",
    "unchecked",
    "truncated",
    "skipped_pairs",
    "pairs_candidate",
    "pairs_cleared",
    "pairs_intersected",
    "pairs_below_threshold",
    "pairs_not_checked",
    "pairs_excluded",
    "budget_s",
    "budget_exceeded",
    "threads",
    "boolean_ms",
    "tessellate_ms",
    "slowest",
    "ms"
  ],
  "title": "InterferenceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default: all, in world placement, but those in `against`; a name that is no body is refused); against?: [names] | "*" (only pairs with one body in `bodies` and the other here; a body named in both pairs with either, never with itself; a name that is no body is refused; "*": every body, so `bodies` against the rest of the design); skip_within?: "occurrence" (pairs of bodies of one occurrence) | "component" (pairs of bodies inside one placed component, its subcomponents included) | null (every pair, as in inspect.clearance); budget_s?: seconds (default 240, at most 86400: pairs not finished by then are listed in unchecked as "not checked: the time budget … ran out" and the call returns); exclude_pairs?: [[a, b] | [a, b, reason]] (pairs left out, such as a pin in its hole: each side a body's world name or an occurrence id|name, matching every body under it; pairs_excluded counts them; with a reason the overlap is also declared intended for the rest of the session, and later checks list it with intent "intended: declared (reason)"; assembly.intended_contact.add saves such a pair in the design instead, for every session and inspect.clearance too); envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope and a body inside it are never paired, counted in pairs_excluded); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in interferences; true: it is left out of interferences and count; a screw on the axis of a tapped hole of its size and pitch but of the other hand, such as one in a hole of a mirrored body (a body mirror makes a right-hand thread left-hand), stays in interferences either way and is listed in thread_hand_mismatches: [{a: the screw, b: the tapped body, designation, screw_hand, hole_hand, overlap_length_mm}]); thread_from_drill?: bool (default false, and the reply is then as without it: true reads a threaded part of the library in a plain hole of another body, on its axis, whose diameter is from the thread's minor diameter to its tap drill (0.1 mm over) as seated in a tapped hole drawn as a drilled one, no thread being declared on it: the pair leaves interferences and count and is listed in assumed_thread_engagements: [{a: the screw, b: the body with the hole, assumed_thread, hole_diameter_mm, engagement_length_mm, volume_mm3, assumption}], a guess to check; it needs no thread declared on that axis, and a volume no more than the thread's ring over the length the bore and thread overlap; a hole smaller than the minor diameter, or more volume than the ring (a sunk head, a short hole), stays in interferences) → interferences: pairs that overlap with the overlap volume, area, bounding box and centre, intent ("unintended": a mistake to fix by moving, resizing or combining the bodies, or to declare with exclude_pairs [a, b, reason]; or "intended: " and why: "declared (reason)", "combined by <feature>" when a Combine takes both bodies anywhere in the timeline, "thread engagement (M6)"), and a_part, b_part: {component, path: [occurrence names], path_ids} where each body sits (also on unchecked pairs); unchecked: [{a, b, reason}], the pairs that could not be checked, with the reason, and each mesh body (STL, 3MF or OBJ import: not intersected) as {a: name, b: null, reason: "mesh body: not checked"}, and each pair with an open body (surface body or open shell) that touches or lies inside the other with reason "open body: not checked ...", so count: 0 is not read as no overlap (checked counts the solid bodies; with against, those of bodies). Bodies are pruned by bounding box first, then by their display meshes (pairs whose meshes stay apart by more than their chord tolerances, neither inside the other, are clear without a boolean), so any number of bodies is fine; the pairs left are intersected exactly, in parallel on desktop, the slowest first; at most 20000 pairs whose boxes overlap are intersected per call (truncated: true and skipped_pairs: n say when more were left out). Also: pairs_candidate (the pairs in scope, by bodies, against and skip_within, whose boxes overlap), pairs_cleared (by the meshes), pairs_intersected, pairs_below_threshold (pairs sharing a positive volume at or below 1e-9 × max(size, 1 mm)³, left out of count and interferences; size is the first body's bounding box diagonal; envelope pairs use the smaller diagonal and go in unchecked instead), pairs_not_checked, pairs_excluded, budget_exceeded, threads (worker threads; 0: on the calling thread), boolean_ms and tessellate_ms (kernel time summed over the pairs), slowest: [{a, b, ms, boolean_ms, tessellate_ms}], ms, limit?: whole number of 0 or more (list only the largest this many overlaps in interferences, largest volume first; 0 lists none; count stays the number of all of them, and total_volume_mm3, what they all share, and omitted, how many the list leaves out, are added; without limit nothing changes), and note?: string (when the call makes no pair of solid bodies, such as one body in `bodies` and no `against`: nothing was checked, count: 0 is not "clear")
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.interference",
  "label": "Interference",
  "panel": "INSPECT",
  "params": "bodies?: [names] (default: all, in world placement, but those in `against`; a name that is no body is refused); against?: [names] | \"*\" (only pairs with one body in `bodies` and the other here; a body named in both pairs with either, never with itself; a name that is no body is refused; \"*\": every body, so `bodies` against the rest of the design); skip_within?: \"occurrence\" (pairs of bodies of one occurrence) | \"component\" (pairs of bodies inside one placed component, its subcomponents included) | null (every pair, as in inspect.clearance); budget_s?: seconds (default 240, at most 86400: pairs not finished by then are listed in unchecked as \"not checked: the time budget … ran out\" and the call returns); exclude_pairs?: [[a, b] | [a, b, reason]] (pairs left out, such as a pin in its hole: each side a body's world name or an occurrence id|name, matching every body under it; pairs_excluded counts them; with a reason the overlap is also declared intended for the rest of the session, and later checks list it with intent \"intended: declared (reason)\"; assembly.intended_contact.add saves such a pair in the design instead, for every session and inspect.clearance too); envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope and a body inside it are never paired, counted in pairs_excluded); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in interferences; true: it is left out of interferences and count; a screw on the axis of a tapped hole of its size and pitch but of the other hand, such as one in a hole of a mirrored body (a body mirror makes a right-hand thread left-hand), stays in interferences either way and is listed in thread_hand_mismatches: [{a: the screw, b: the tapped body, designation, screw_hand, hole_hand, overlap_length_mm}]); thread_from_drill?: bool (default false, and the reply is then as without it: true reads a threaded part of the library in a plain hole of another body, on its axis, whose diameter is from the thread's minor diameter to its tap drill (0.1 mm over) as seated in a tapped hole drawn as a drilled one, no thread being declared on it: the pair leaves interferences and count and is listed in assumed_thread_engagements: [{a: the screw, b: the body with the hole, assumed_thread, hole_diameter_mm, engagement_length_mm, volume_mm3, assumption}], a guess to check; it needs no thread declared on that axis, and a volume no more than the thread's ring over the length the bore and thread overlap; a hole smaller than the minor diameter, or more volume than the ring (a sunk head, a short hole), stays in interferences) → interferences: pairs that overlap with the overlap volume, area, bounding box and centre, intent (\"unintended\": a mistake to fix by moving, resizing or combining the bodies, or to declare with exclude_pairs [a, b, reason]; or \"intended: \" and why: \"declared (reason)\", \"combined by <feature>\" when a Combine takes both bodies anywhere in the timeline, \"thread engagement (M6)\"), and a_part, b_part: {component, path: [occurrence names], path_ids} where each body sits (also on unchecked pairs); unchecked: [{a, b, reason}], the pairs that could not be checked, with the reason, and each mesh body (STL, 3MF or OBJ import: not intersected) as {a: name, b: null, reason: \"mesh body: not checked\"}, and each pair with an open body (surface body or open shell) that touches or lies inside the other with reason \"open body: not checked ...\", so count: 0 is not read as no overlap (checked counts the solid bodies; with against, those of bodies). Bodies are pruned by bounding box first, then by their display meshes (pairs whose meshes stay apart by more than their chord tolerances, neither inside the other, are clear without a boolean), so any number of bodies is fine; the pairs left are intersected exactly, in parallel on desktop, the slowest first; at most 20000 pairs whose boxes overlap are intersected per call (truncated: true and skipped_pairs: n say when more were left out). Also: pairs_candidate (the pairs in scope, by bodies, against and skip_within, whose boxes overlap), pairs_cleared (by the meshes), pairs_intersected, pairs_below_threshold (pairs sharing a positive volume at or below 1e-9 × max(size, 1 mm)³, left out of count and interferences; size is the first body's bounding box diagonal; envelope pairs use the smaller diagonal and go in unchecked instead), pairs_not_checked, pairs_excluded, budget_exceeded, threads (worker threads; 0: on the calling thread), boolean_ms and tessellate_ms (kernel time summed over the pairs), slowest: [{a, b, ms, boolean_ms, tessellate_ms}], ms, limit?: whole number of 0 or more (list only the largest this many overlaps in interferences, largest volume first; 0 lists none; count stays the number of all of them, and total_volume_mm3, what they all share, and omitted, how many the list leaves out, are added; without limit nothing changes), and note?: string (when the call makes no pair of solid bodies, such as one body in `bodies` and no `against`: nothing was checked, count: 0 is not \"clear\")",
  "ribbon": [
    {
      "group": "Check",
      "in_menu": false,
      "label": "Interference",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
