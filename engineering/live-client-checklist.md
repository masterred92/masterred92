# WoW: Forever live-client acceptance checklist

Use one test record per candidate build and character. **Do not treat an offline CI run as an in-game pass.** Back up WTF/SavedVariables before testing migrations. Install candidate builds from reviewed commits in a test AddOns folder, not a player's normal setup. No release tag until blocking defects are fixed or explicitly documented.

Record: UTC date, game version/build/interface, addon name/version/commit, class/spec, realm type, other addon versions, scenario, expected result, actual result, PASS/FAIL/NOT TESTED, screenshot/log/report. Do not collect account identifiers or other private player data.

## All 29
- Clean install: correct TOC interface and folder, no load errors, no unknown global conflicts, no unexpected pop-ups or chat spam.
- Upgrade: old settings preserved; future/malformed SavedVariables handled without destructive reset. Repeated reload and logout/login.
- Combat: no blocked/forbidden actions or taint; no arithmetic on secret values. Unknown data remains unknown. Test low-level characters and wrong class/spec where relevant.
- Appearance: default and compact layouts at 100%, 75% and 125% UI scale; locked, unlocked, click-through and keyboard access if supported. Verify saved positions and display visibility after reload.
- Memory/CPU: use available game profiling tools, report whether instrumentation is enabled. Record baseline with all MasterRed addons disabled, then single addon, then relevant suite. Same repeatable 5-minute idle, active combat/farming, and AH scan workload; record actual numbers rather than estimates. Investigate abnormal increases and persistent timers.

## Combat and class tools
| Addon | Acceptance scenario |
|---|---|
| Gale Count | Windfury Weapon and Totem, successive procs, hidden aura, post-fight damage meter row missing/present, reload in combat; /gale debug and report. |
| Shadow Count | Shadow Trance gained/spent/expired, instant vs normal Shadow Bolt, hidden aura, post-fight meter, /shc debug/report. |
| Reckoning Checkoning | Reckoning charges, Seal of Command procs, distinct damage rows, hidden procs and post-fight totals. |
| Beast Mode | Pet happiness, pet ability and Hawk alerts, pet absent/recalled, damage split and meter unavailable. |
| Heat Check | Heating Up stack gain/cap/expiry, hot/warm/cold Pyroblast and Ignite rows; /heat test/debug. |
| Overload Bearing | Lightning Bolt/Chain Lightning Overload detection and streak/dry periods, hidden proc fallback; /olb test/debug. |
| Total Eclipse | Eclipse charge spend/expiry and fast/normal Starfire; /eclipse test/debug. |
| Nova Charge | Free/paid Holy Nova, overwritten or expired proc and damage/healing meter; /ncharge test/debug. |
| Swing State | Weaponmaster extra swings and weapon switching; no fabricated swings when unavailable; /swst test/debug. |
| Speed of Light | Infusion gains, quick/normal Holy Light, overwritten/expired proc and healing meter; /lspeed test/debug. |
| Hold the Weather | Blizzard during own Frost Nova vs after expiry/other player's Nova; no warning when unknowable. |
| Eight Second Argument | Ice Lance and Fire Blast shared eight-second cooldown, early refresh/reload, wait state. |
| Cone of Plenty | Winter's Chill tracking, threshold, spend with Cone of Cold, hidden aura. |
| Barrier Reef | Ice Barrier and Frost damage window, expiry, dispel, no false timer. |
| Shatter Happens | Fingers of Frost, Ice Lance events, expired/consumed proc, session ledger. |
| Water Bill | Conjured food/water, actual known prices/quantities, inventory changes and unknown price. |
| Scroll Call | Comprehension reads and resulting items/value; no action automated. |
| Frost Mage Suite | Seven switches, suite alone, all standalones alone, suite + one/all standalones and late loading. No duplicate timers, events, boxes, chat or sounds; pause status and settings retained. |

## Economy
| Addon | Acceptance scenario |
|---|---|
| Dwarf Explorer's Bible | All four tabs; known and unknown recipes; item data and prices; stale baseline; shopping list; bags/bank/alt counts; vendor limitations; seed info; import malformed/repeated drop data; optional PriceLog 7-day observations show only with supported version and never claim sales. |
| PriceLog | User-initiated AH scan and passive search; one scan per throttle period; CSV export; realm/faction isolation; 7-day observation count/range and age; no fictitious transactions. |
| MatTooltip | Fresh high/low auction values; stale/undated low price HOLD; never-vendor flag; Bagnon badges; no duplicate price line with other MasterRed addons. |
| NeutralFlip | Both markets, cut/deposit assumptions, stale data and quantity, manual override of AH type, no auto-buy/post. |
| GoldPerSpot | Loot vs purchases/mail/bank/quest reward, pause/resume, combat bags, estimated AH/vendor totals, history and spot comparisons. |

## Raid, dungeon, utility
| Addon | Acceptance scenario |
|---|---|
| Questie: Job's Done | Quest objectives complete, Questie disabled/absent, sound once, optional party messaging off/on by explicit user setting. |
| Parchment Bars | BigWigs bar style present, missing BigWigs graceful, resizing and textures. |
| Grunt Count | BigWigs countdown choices, no duplicate or overlapping voice playback. |
| Wipe & Win Lines | DBM victory/defeat and LibSharedMedia sound list, host absent, optional sound selection. |
| BRBoss | DBM/BigWigs/Blizzard break timers, cancelled/restarted timers, optional pull quote. |
| Floor is Lava | Details! plugin, group fight with avoidable damage/deaths, no unsupported meter claims, host absent. |

## Release review
- [ ] Candidate commit and all offline checks recorded.
- [ ] Target game build and real-client smoke results recorded; no unresolved blocking defect.
- [ ] Version in TOC, changelog, release notes and package folder agree.
- [ ] Package contains expected Lua, assets and MIT licence; excludes tests, credentials, local settings and unneeded files.
- [ ] Confirm configured distribution tokens through the account settings (never paste secrets in an issue or chat).
- [ ] Explicit annotated tag approval; watch the package workflow and verify each actual public platform version after publishing.
- [ ] If failed, stop and diagnose before retagging; do not overwrite player data or existing releases to conceal failure.
