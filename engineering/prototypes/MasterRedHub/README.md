# MasterRed Hub — development prototype

This folder is not a published addon and is not part of the 29 existing release packages.

To test manually, copy the MasterRedHub folder (TOC and two Lua files) into the client's AddOns directory, enable it, reload, and type `/masterred` out of combat. It lists all 29 projects and whether each is loaded. The verified launchers route to the existing addon controls; other entries are informational only. The hub does not load addons, change settings, start scans, reset sessions, read other addons' SavedVariables or automate gameplay.

The launcher registry has offline tests; the actual frame needs real-client validation before publication. Do not release until the layout, combat guards, class restrictions, existing slash-handler keys and optional-addon coexistence are validated. Future typed configuration adapters should preserve the existing per-addon settings and keep standalone use supported.

Run from repository root:
```sh
luac -p engineering/prototypes/MasterRedHub/Registry.lua
luac -p engineering/prototypes/MasterRedHub/Hub.lua
lua engineering/prototypes/test_hub_registry.lua
```
