# MasterRed engineering programme

**Scope:** all 29 published WoW: Forever addons. No paid hosting, no automated purchases, no gameplay automation or bypass of restricted client data. Offline test passes are not a substitute for live game testing.

## 1. CI and compatibility
- Six class counter repositories now have tests and tag-only packaging workflows (their PR #2). Missing canonical selfcheck/hub tests and host verifier restored, not ignored.
- The six Engine.lua and Frame.lua files were byte-identical at audit time. Portfolio workflow detects future divergence.
- The portfolio audit tests all 29 default branches against the pinned Forever 1.60.1 build 71139 UI source (Gethe/wow-ui-source d9c22e32cb240afb82bb2ecefbb78ef935333f59), with existing pinned host-addon sources for raid utilities. Each run records exact addon commit SHAs.
- Never push a release tag solely because the offline workflow passes. Validate the in-game checklist first, then confirm distribution credentials, package contents, changelog and version.

## 2. Reliability and performance
Priority order: Gale Count, Shadow Count, Dwarf Explorer's Bible, Frost Mage Suite, six new class counters, economy and raid utilities. Existing mocked restricted-value tests and suite coexistence tests are a strength; verify actual client data availability and measure performance rather than assume it.

- Replay missing/secret spell IDs, absent meter rows, rapid procs, expired/overwritten procs, combat reloads and encounter transitions. Unknown means unknown, never zero.
- Review every SavedVariables migration with empty, old, future and malformed tables; preserve player data and provide backup instructions.
- For DEB sharing, fuzz malformed/truncated/oversized snapshots, chunk reassembly, repeated senders, same name across realms, duplicate imports and combat lockdown. Bound memory and work; never execute data.
- For AH addons, test shared scan throttle, same item across faction/neutral markets, unknown age, stale/corrupt prices, source selection and limited vendor stock.
- For UI and sound addons, test one event hook, tooltip deduplication, collision-free globals, no overlapping voice lines, and optional hosts present/absent.
- Measure actual CPU and memory: use the client's available addon profiling/performance tools with the same character and activity, record build, installed addons, idle vs combat and scan bursts. No performance claims until measured.

## 3. Economy integration
Existing KennyShared Hub already provides prices, scan ownership, tooltip ordering, enrichment providers and panel registration. Extend this rather than creating another scanner or duplicate store. DEB uses its own price resolver and optional public APIs.

- MatTooltip PR #2: stale or undated low AH price yields HOLD instead of irreversible VENDOR; high-price SELL ON AH includes a warning.
- PriceLog PR #2: read-only MarketSnapshot(itemID, days, now) and market_snapshot provider. Samples are asking prices and listed quantities, not transactions. Same realm/faction, explicit age, no guessed sales probability.
- DEB PR #3: optional expanded-tooltip market context with guarded integration; older PriceLog or no PriceLog retains existing behaviour.
- Next: DEB recipe profitability confidence (separate complete prices from fresh prices; label mixed sources and vendor availability); show observed market range, not invented demand. Keep buy-all opportunity cost separate from bags' cash outlay.
- NeutralFlip: distinguish quantity listed from quantity likely to sell; show age of both markets, spread after cut/deposit risk, and scenario outcomes. No claim of actual sale probability without real evidence.
- GoldPerSpot: compare median and duration-weighted rates by spot, minimum sample counts, separate vendor/auction estimated valuation and realized coin, preserve history schema.
- MatTooltip: show reason/source/age with each verdict; never recommend vendoring scarce or uncertain items. No extra tooltip block.
- PriceLog: compact historical graph and observation-count/freshness context; do not represent an asking-price series as completed sale prices.

## 4. Class counter interface
Current six counters share Engine.lua, Frame.lua and settings: sound, idle fade, compact, lock, click-through, test preview, learn, debug. Gale Count and Shadow Count have similar controls. Preserve standalone play and user preferences.

- Use one visual vocabulary and a stable configuration registry; add changes to one shared source, fan out identical copies, check hashes.
- Keep specialization-specific proc logic in Spec.lua; never normalize away differing game mechanics.
- Test single and multiple addons, load order, class/spec switch, locked/click-through modes, combat deferral, reload, UI scales and accessibility.
- Do not introduce automatic casts, target selection, movements or auction actions.

## 5. Configuration hub
The existing KennyShared hub already registers member versions, launchers, panels and optional providers; do not create a competing global or overwrite another host. Start with a standalone optional launcher prototype using existing slash controls and read-only loaded state. No changes to other addons' SavedVariables. Future typed config adapters can expose per-addon preferences only with explicit user clicks and validated schemas. No automatic addon loading, reset or gameplay actions.

## 6. Real-client validation and release gate
Use the companion [live-client checklist](live-client-checklist.md). Every release candidate must have offline checks, a recorded in-game smoke result, package/metadata validation and explicit tag review. No game access is available through repository tools, so a mock pass must never be labelled real-client verification.
