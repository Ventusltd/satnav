# CC-001 — Offline navigation source-study library

Created 2026-12-08 for GridAtlas SatNav engineering research. This is an isolated collection of upstream source files, not a buildable vendor distribution, not a new navigation app, and not a model-training run. No runtime or production dependency is authorised.

| Folder | Research focus |
|---|---|
| organic-maps | Bidirectional A*, cross-map connectors, directions, route following and boundary tests |
| comaps | Comparative fork: cross-region routing and route session behaviour |
| osmand | Hierarchical routing, binary graph readers, missing-map handling, turns and profile logic |
| osmand-core | Native route planning and route analysis |
| brouter | Geographical cutters, routing engine, disk-backed map access and voice hints |
| graphhopper | OSM topology, turn restrictions, edge construction, A* and regression tests |
| navit | Native route engine, navigation and geographical tiling |
| horizon-nav | Offline routing, coverage policy, navigation state, route matching and tests |

Each directory has SOURCE-MANIFEST.json and where applicable SUPPLEMENT-MANIFEST.json with upstream repository, immutable commit and per-file Git blob SHA. Original relative paths, file contents and upstream notices are retained. The set is deliberately selective; it is not a complete upstream checkout. The full GNU GPL v3 text is available at horizon-nav/LICENSE; OsmAnd and OsmAnd-core carry their own upstream licence notices. Read file-level licence declarations and upstream notices before any reuse. This collection is separate from SatNav's Apache licence; no third-party code is relicensed. Do not copy GPL code into Apache-licensed production or assume reference use permits redistribution of derivative code. No proprietary artwork, binaries, keys, map extracts, complete upstream histories or executable upstream workflow files are included. No third-party software has been executed.

## Study instructions for agents

1. Read the manifest, exact source and its corresponding tests before drawing conclusions.
2. Record findings with the upstream commit, exact path, function and relevant line range.
3. Prioritise cross-tile topology, pedestrian access, turn restrictions, missing partitions, hierarchical search, local memory limits, GPS matching, arrival and rerouting.
4. Translate principles into independently specified tests against existing GridAtlas behaviour. Preserve the VEDIC 2,048 m lattice and moving window until evidence justifies a change.
5. Keep offline data delivery, graph computation, guidance and display separate. No mandatory runtime API or dedicated routing server.
6. Do not duplicate active national data engineering, introduce another map, merge production changes or accept milestones. Coordinate through Neural Link issue 135.
7. Verify the reference corpus with `python3 research/upstream/verify.py` from a checkout. Imported tests are study material, not executed test results.

The corpus may be extended in reviewed batches; keep each file's provenance and licence, avoid binary assets, and verify each Git blob identity. No claims about upstream algorithms should be made solely from filenames.
