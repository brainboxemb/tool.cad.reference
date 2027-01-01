{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_thread_standard",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_thread_standard.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_thread_standard.json)

Turn Threading from the thread table

## Upstream example (not replay-verified)

```json
{
  "designation": "M10x1.5",
  "query": "cam_thread_standard",
  "standard": "iso_metric"
}
```

## Native reference text

Turn Threading from the thread table

| Query | Arguments | Result |
|---|---|---|
| `cam_thread_standard` | `standard` (as `thread_sizes`; `iso_metric` when left out), `designation`, `inside` (false), `length` (the length X2 is worked out over; a taper pipe thread's standard length when left out), `pitch` (the pitch the depth is for; the standard's when left out), `tool_angle` (the tool's included angle; the form's when left out), `tip_radius` (a partial-profile insert's); without `designation`, a thread typed without a standard: `pitch` needed ("Give the thread's pitch."), `tool_angle` 60 when left out | A standard thread's numbers as Threading's panel fills them: `designation`, `form` (`iso`, `whitworth`, `npt`, `trapezoidal`), `angle` (the form's), `pitch`, `diameter` (X1: the major diameter outside, the basic minor diameter inside, `d - P` for a trapezoidal nut; a taper pipe thread's at its small end outside and its opening inside), `diameter_end` (X2 over `length`), `length` (none for a straight thread given none), `taper` (the change of the diameter per mm along the axis: 0.0625, or 0), `full_depth` (a full-profile insert's at `pitch`), `depth` (the depth the generation takes when it is left out) or, when the generation would refuse it, `depth_problem` (why, in words: also a `tip_radius` below 0, the other numbers still given). Without `designation` only `full_depth` and `depth` or `depth_problem` at `pitch`, as the generation takes them without a standard (Threading's panel passes the tip the operation's depth takes). Refused in words: a size not in the table, a multi-start thread, `custom`, a `length` not above zero |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- queries: `shaft_groove_sizes` ([Shaft grooves](#shaft-grooves)),
  `hole_sizes` ([Clearance holes by screw
  size](#clearance-holes-by-screw-size)), `thread_undercut`
  ([Thread undercuts from public tables](#thread-undercuts-from-public-tables)),
  `gear_values` and `gear_link` ([gear](#gear)), `pulley_values`
  ([pulley](#pulley)), `seat_frame` ([Seats on shafts](#seats-on-shafts)),
  `place_frame` ([The `at` placement](#the-at-placement)), `gear_pair`
  ([Gear Pair](#gear-pair)), `belt_drive` and `belt_check` ([Belt
  Drive](#belt-drive)), `gear_drive` and `gear_drive_values` ([Gear
  Drive](#gear-drive)), `cam_thread_standard` and `cam_turn_face` ([Turn
  Threading from the thread table](#turn-threading-from-the-thread-table));

## Finer metric pitches of ISO 261

Where the pitches of ISO 261's table are not fine enough, its clause 5.4
provides for finer ones. The ISO metric sizes (`iso_metric`; `thread`,
`hole`, hole callouts, `cam_thread_standard`, `thread_sizes`) have 64 of
them:

| Pitch (mm) | Sizes |
|---|---|
| 0.5 | M6 to M12, M14 to M18, M20, M22 |
| 0.75 | M12, M14 to M18, M20, M22, M24 to M28, M30, M32, M33 |
| 1 | M26, M32, M33, M38, M39, M40, M45, M48, M50, M52, M55, M56, M60, M64, M68, M72, M76 |
| 1.5 | M85 to M130 (each size listed), M140, M150 |
| 2 | M160, M170, M180, M190, M200 |

- **The rule:** on the table's own diameters but 35 mm and those added
  later ([Third choice and lock nut
  threads](#third-choice-and-lock-nut-threads)), each of 0.5, 0.75,
  1, 1.5, 2 and 3 mm that is finer than the size's finest pitch of ISO
  261's table, up to Table 1's largest diameter for the pitch: 0.5 mm to
  22, 0.75 mm to 33, 1 mm to 80, 1.5 mm to 150, 2 mm to 200, 3 mm to 300
  mm (at 3 mm every size has it already). `M24x0.5`, `M35x0.75`,
  `M160x1.5` and `M220x2` are not sizes: use a `custom` thread.

- They are sizes like the others: the same basic profile (`M10x0.5`: minor
  diameter 9.458734, pitch diameter 9.675240 mm) and classes. The size
  alone (`M10`) is still the first pitch.

- **What was there before stays as it was.** A scaled copy of a tapped
  hole (`size_step`) takes one of them only when the hole's own thread is
  one: M50x1 at 45 mm is M45x1, M50x0.75 at 45 mm M45x1.5 as before. A
  `custom` thread without a designation is named by its numbers (`50x1`)
  at these sizes too.

## Third choice and lock nut threads

The thread table (`thread`, `hole`, hole callouts, `cam_thread_standard`,
`thread_sizes`) has every diameter and pitch of ISO 261:1998's table, the
trapezoidal sizes of ISO 2902 and ISO 2904 up to 300 mm, and the
trapezoidal threads of rolling bearings' lock nuts and sleeves (ISO 2982).
Of them, these came after the first table:

| Standard | Sizes |
|---|---|
| `iso_metric` | M58, M62, M65 and M75 at 4, 3, 2 and 1.5 mm; M70 at 6, 4, 3, 2 and 1.5; M78x2, M82x2; M135 and M145 at 6, 4, 3 and 2; M155, M165, M175, M185, M195, M205, M215, M225, M235 and M245 at 6, 4 and 3; M210 and M230 at 8, 6, 4 and 3; M255, M265, M275, M285 and M295 at 6 and 4; M270 and M290 at 8, 6 and 4 |
| `iso_metric`, 8 mm pitch | M125, M130, M140, M150, M160, M170, M180, M190, M200, M220, M240, M250, M260, M280, M300 |
| `trapezoidal` | Tr85 to Tr200 every 5 mm and Tr210 to Tr300 every 10 mm, three pitches each, the preferred one first (`Tr100x12`, `Tr100x4`, `Tr100x20`) |
| `trapezoidal`, lock nuts and sleeves | `Tr210x4`, `Tr220x4`, `Tr230x4`, `Tr240x4`, `Tr250x4`, `Tr260x4`, `Tr280x4`, `Tr300x4`; Tr320 to Tr500 every 20 mm at 5 mm (`Tr320x5`) |

- **No coarse pitch, no bare size.** The new ISO metric diameters and
  Tr320 to Tr500 have no coarse or preferred pitch in their standards:
  `M65` fails ("M65 has no coarse pitch: give its pitch too"), `M65x2` is
  the thread. `thread_sizes` marks such a size `"pitch_required": true`.
  The sizes that were there before keep their first pitch for the size
  alone: `M125` is `M125x6`, and `M125x8` is the last of its size.

- **What was there before stays as it was.** A scaled copy of a thread
  that the table had before (`size_step`, Scale) never takes one of these
  sizes: M64x2 at 65 mm stays M64x2. A copy of one of them takes the
  nearest pitch of the size: M65x2 at 62 mm is M62x2. A `custom` thread
  without a designation keeps its numbers for its name (`65x2`) at these
  sizes, and a design's custom thread stays custom.

- Bearing sleeves above 500 mm (Tr530x6 to Tr1060x8) are not sizes: use a
  `custom` thread based on `trapezoidal`.

```json
{"cmd": "add_feature", "def": {"type": "thread",
  "faces": [{"body": "F2.b0", "face": "F2:side(c1)"}],
  "thread": {"designation": "M65x2", "class": "6g"}}}
```

### CAM: Thread Milling > A Thread Milling's kind

- `depth` (a length on the radius): left out, what Turn Threading cuts for
  the thread and the cutter (`cam_thread_standard`). `tip_radius`: a
  partial-profile cutter's, in place of the tool's.
