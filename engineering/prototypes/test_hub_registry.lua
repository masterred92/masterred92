-- Lua 5.1 offline checks for the prototype registry; actual frame layout requires a game client.
local ns = {}
assert(loadfile("engineering/prototypes/MasterRedHub/Registry.lua"))("MasterRedHub", ns)
local R = ns.Registry
local ids = {}
assert(#R.entries == 29)
for _, entry in ipairs(R.entries) do assert(not ids[entry[1]]); ids[entry[1]] = true end
local calls = 0
local handlers = { KENNYHEATCHECK = function(arg) assert(arg == "menu"); calls = calls + 1 end }
local function loaded(id) return id == "HeatCheck" end
local function idle() return false end
local rows = R.Rows(loaded, handlers)
local count = 0
for _, row in ipairs(rows) do if row.canOpen then assert(row.id == "HeatCheck"); count = count + 1 end end
assert(count == 1)
assert(R.Open("HeatCheck", loaded, idle, handlers) == true and calls == 1)
assert(R.Open("HeatCheck", loaded, function() return true end, handlers) == false and calls == 1)
assert(R.Open("HeatCheck", function() return false end, idle, handlers) == false)
assert(R.Open("HeatCheck", loaded, idle, {}) == false)
assert(R.Open("HeatCheck", loaded, idle, { KENNYHEATCHECK = function() error("boom") end }) == false)
assert(R.Open("HeatCheck", loaded, function() error("missing") end, handlers) == false)
assert(R.Open("WaterBill", loaded, idle, handlers) == false)
assert(R.Open("unknown", loaded, idle, handlers) == false)
print("MasterRed Hub registry: 29 unique entries; dispatch guards passed")

-- Search is literal, case-insensitive and combines category and loaded status.
assert(#R.Filter(rows, "", "All", false) == 29)
assert(#R.Filter(rows, "", "Economy", false) == 5)
assert(#R.Filter(rows, "", "All", true) == 1)
assert(#R.Filter(rows, "HEAT", "Combat", true) == 1)
assert(#R.Filter(rows, "heat", "Economy", false) == 0)
assert(#R.Filter(rows, "[", "All", false) == 0)
assert(#R.Filter(rows, "/frost water debug", "Frost", false) == 1)
print("MasterRed Hub discovery filters passed")

local applied = {}
local scale = { KENNYHEATCHECK = function(arg) applied[#applied + 1] = arg end,
  KENNYGALECOUNT = function() error("unloaded must not be called") end }
local result = R.ApplyScale("compact", loaded, idle, scale)
assert(result.invoked == 1 and result.skipped == 9 and result.failed == 0 and applied[1] == "scale 0.8")
assert(R.ApplyScale("arbitrary", loaded, idle, scale) == nil)
assert(R.ApplyScale("large", loaded, function() return true end, scale) == nil and #applied == 1)
local failed = R.ApplyScale("standard", loaded, idle, { KENNYHEATCHECK = function() error("handler failed") end })
assert(failed.failed == 1 and failed.invoked == 0)
print("MasterRed Hub scale presets passed")
