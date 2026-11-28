# SatNav architecture and development

A crew should be able to select an asset once, reach the agreed entrance, continue to the same asset on foot and take what they observed back into design or maintenance. In [GlobalGrid2050: The Living Circuit](the-living-circuit.md), the “simulated electron” is the person making that journey. The link between the physical site and the software is a field observation with a time, a source and a stated accuracy.

[Open the public SatNav](https://globalgrid2050.com/satnav/) · [Open the dated road-to-field build](https://ventusltd.github.io/gridatlas/atlas/v/satnav-road-to-field-202611281800/)

## Why the walking map is in GridAtlas

The standalone SatNav prototype had a GPS compass and could measure distance and bearing. The next brief called for two taps on a map, visible movement and an accuracy circle on an iPhone. GridAtlas already had a map renderer, basemap controls, tap handling and a tested position overlay. The walking build grew there so it could use those parts in place. Its dated release assembles an existing map shell and 16 modules, seven of them specific to SatNav. [Original map brief](https://github.com/Ventusltd/neural-link-between-agents/issues/108) · [Dated release manifest](https://github.com/Ventusltd/gridatlas/blob/800e8a6bfb5d025f446ebbdff630b4d5b2cd819d/atlas/v/satnav-road-to-field-202611281800/current.json)

| Repository | What it supplies on 28 November 2026 |
| --- | --- |
| `Ventusltd/satnav` | This vision, the [scope page](https://github.com/Ventusltd/satnav/tree/665faa0a19ca0a5a19a297e74bc5aae4020e9fd5/scope) and the [standalone GPS and compass source](https://github.com/Ventusltd/satnav/tree/665faa0a19ca0a5a19a297e74bc5aae4020e9fd5/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav). |
| `Ventusltd/gridatlas` | The [navigation source and tests](https://github.com/Ventusltd/gridatlas/tree/800e8a6bfb5d025f446ebbdff630b4d5b2cd819d/tools/satnav), the [modules loaded by the map](https://github.com/Ventusltd/gridatlas/tree/800e8a6bfb5d025f446ebbdff630b4d5b2cd819d/atlas/modules) and the [dated application](https://github.com/Ventusltd/gridatlas/tree/800e8a6bfb5d025f446ebbdff630b4d5b2cd819d/atlas/v/satnav-road-to-field-202611281800). |
| `Ventusltd/globalgrid2050-homepage` | The [homepage catalogue](https://github.com/Ventusltd/globalgrid2050-homepage/blob/779aa8428d959437f91a302275e765fd69220121/data/homepage.json) selects the public SatNav destination. |
| `Ventusltd/globalgrid2050` | The domain build reads a pinned catalogue and generates the small `/satnav/` redirect and fallback link. The last promotion changed the pin and added the previous homepage HTML and its metrics. [Shortcut generator](https://github.com/Ventusltd/globalgrid2050/blob/f9e281d0320e6c1f2c03b2460538d44372cf9e50/scripts/import_homepage_owner.py) · [Files changed in domain PR 250](https://github.com/Ventusltd/globalgrid2050/pull/250/files) |
| `Ventusltd/neural-link-between-agents` | The [agent copy of this vision](https://github.com/Ventusltd/neural-link-between-agents/tree/main/handoffs/satnav/vision) and [SatNav handover thread](https://github.com/Ventusltd/neural-link-between-agents/issues/108). |

## What the published build establishes

Release `202611281800` accepts a local destination and distinguishes straight-line distance to that destination from distance to the next waypoint and the remaining itinerary. A local entrance plan can describe the road approach, gate and field leg. The browser replays cover an 8 m pass beside the gate that stays on Road, a clear crossing that switches to Field, and an uncertain crossing that offers a manual start. The next field check is a measured entrance on a physical iPhone, recording both a roadside pass and a crossing to the original asset. [Local entrance test record](https://github.com/Ventusltd/neural-link-between-agents/issues/108#issuecomment-7243257752) · [Release and test results](https://github.com/Ventusltd/gridatlas/pull/130)

## How future releases should use smaller repositories

Keep an independent navigation capability in `satnav` when it can be exercised without the GridAtlas map. Good first candidates are the road-to-field state transitions and the contract for exporting a field observation. Keep the renderer, map-specific controls and integrated walking release in `gridatlas`. Give shared behaviour one source, version it, and test its use from the map before retiring any earlier implementation.

Give `satnav` a stable launch address that selects an approved, dated GridAtlas build. Point the GlobalGrid2050 catalogue and domain shortcut at that address once. Subsequent upgrades and rollbacks can then change the selected release in `satnav` without creating another central homepage archive. Keep navigation code, map packs and synthetic test fixtures with the component that owns them. Keep the crew’s site records on the device until the crew elects to export them. At cutover, open the normal phone link, check the selected build, exercise rollback and open the earlier dated URL directly. This release arrangement is proposed work.

## From field observations to engineering

| Stage | Intended handoff | Evidence to keep |
| --- | --- | --- |
| Survey and design | Walk a wet area or ecological buffer to outline a proposed exclusion. Record a gate width or track condition and send the reviewed constraint to Solar Design Studio. | Original fixes, accuracy, how the width was measured, and the reviewed geometry. |
| Cable engineering | Trace a proposed trench, compare its length, bends and LiDAR slope profile, and pass a reviewed length into voltage-drop and conductor-sizing calculations. | Separate walked and designed geometry, units, elevation source, input assumptions and calculation version. |
| Construction | Compare an installed trench, joint pit or solar row with its design overlay before backfilling. | Preserve the design revision, observed geometry, timestamp, photos where permitted, and the survey or review that accepts the as-built. |
| Operations | Scan an Identity Registry label during a patrol and attach the finding to the asset’s history. | Asset ID, time, observation and inspection outcome. A GPS visit alone records presence. |
| Kuiper and VEDIC | Link a reviewed observation to its generating code and plain-English command. Use it to produce a candidate diagram, bill of materials, A4 report or site-specific module. | Repository, commit, file or command, input record and output revision so a reviewer can reproduce the result. |

Start and stop location explicitly. Export GeoJSON or CSV only on the worker’s instruction. Test saved plans, distance calculations and observation capture without signal, and identify any basemap, search or routing functions that still require a network provider. Treat the Kuiper bridge, automatic design updates, as-built acceptance and full offline coverage as development goals. The approximate substation and code-line counts in the founder’s statement describe its scale. A current count needs a dated dataset or code census.

The living reference is the [SatNav vision directory](https://github.com/Ventusltd/satnav/tree/main/vision). When the vision changes, refresh the two Markdown files in the Neural Link copy and record the SatNav revision in the handover thread.
