-- Optional, read-only directory of the 29 published addons. No SavedVariables or auto-load.
local _, ns = ...
local R = {}
ns.Registry = R
-- id, display name, group, documented command hint, verified slash handler, fixed safe argument.
R.entries = {
  {"GaleCount", "Gale Count", "Combat", "/gale menu", "KENNYGALECOUNT", "menu"},
  {"ShadowCount", "Shadow Count", "Combat", "/shc menu", "KENNYSHADOWCOUNT", "menu"},
  {"ReckoningCheckoning", "Reckoning Checkoning", "Combat", "/reck debug"},
  {"BeastMode", "Beast Mode", "Combat", "/bmode debug"},
  {"HeatCheck", "Heat Check", "Combat", "/heat menu", "KENNYHEATCHECK", "menu"},
  {"OverloadBearing", "Overload Bearing", "Combat", "/olb menu", "KENNYOVERLOADBEARING", "menu"},
  {"TotalEclipse", "Total Eclipse", "Combat", "/eclipse menu", "KENNYTOTALECLIPSE", "menu"},
  {"NovaCharge", "Nova Charge", "Combat", "/ncharge menu", "KENNYNOVACHARGE", "menu"},
  {"SwingState", "Swing State", "Combat", "/swst menu", "KENNYSWINGSTATE", "menu"},
  {"LightSpeed", "Speed of Light", "Combat", "/lspeed menu", "KENNYLIGHTSPEED", "menu"},
  {"FrostMageSuite", "Frost Mage Suite", "Frost", "/frost", "FROSTSUITE", ""},
  {"HoldTheWeather", "Hold the Weather", "Frost", "/frost weather debug"},
  {"EightSecondArgument", "Eight Second Argument", "Frost", "/frost lance debug"},
  {"ConeOfPlenty", "Cone of Plenty", "Frost", "/frost cone debug"},
  {"BarrierReef", "Barrier Reef", "Frost", "/frost reef debug"},
  {"ShatterHappens", "Shatter Happens", "Frost", "/frost shatter debug"},
  {"WaterBill", "Water Bill", "Frost", "/frost water debug"},
  {"ScrollCall", "Scroll Call", "Frost", "/frost scroll debug"},
  {"DwarfExplorersBible", "Dwarf Explorer's Bible", "Economy", "/deb", "KENNYDWARFEXPLORERSBIBLE", ""},
  {"NeutralFlip", "NeutralFlip", "Economy", "/nflip", "KENNYNEUTRALFLIP", "list"},
  {"PriceLog", "PriceLog", "Economy", "/pricelog debug"},
  {"MatTooltip", "MatTooltip", "Economy", "/mattip debug"},
  {"GoldPerSpot", "GoldPerSpot", "Economy", "/goldspot show", "KENNYGOLDPERSPOT", "show"},
  {"QuestieJobsDone", "Questie: Job's Done", "Raid & utility", "/jd"},
  {"ParchmentBars", "Parchment Bars", "Raid & utility", "/parchment"},
  {"GruntCount", "Grunt Count", "Raid & utility", "/gruntcount"},
  {"WipeAndWin", "Wipe & Win Lines", "Raid & utility", "/wipewin"},
  {"BRBoss", "BRBoss", "Raid & utility", "/brb"},
  {"FloorIsLava", "Floor is Lava", "Raid & utility", "/lava"},
}
local byId = {}
for _, entry in ipairs(R.entries) do byId[entry[1]] = entry end

function R.Rows(isLoaded, handlers)
  local out = {}
  for _, e in ipairs(R.entries) do
    local ok, loaded = pcall(isLoaded, e[1])
    loaded = ok and loaded == true
    out[#out + 1] = { id = e[1], name = e[2], group = e[3], hint = e[4],
      loaded = loaded, canOpen = loaded and e[5] ~= nil and type(handlers[e[5]]) == "function" }
  end
  return out
end

-- Filters operate on the existing directory; they never enable or load an addon.
function R.Filter(rows, query, group, loadedOnly)
  local out = {}
  query = type(query) == "string" and query:lower():sub(1, 100) or ""
  for _, row in ipairs(rows) do
    local searchable = (row.name .. " " .. row.id .. " " .. (row.hint or "") .. " " .. row.group):lower()
    if (not loadedOnly or row.loaded) and (not group or group == "All" or row.group == group)
      and searchable:find(query, 1, true) then out[#out + 1] = row end
  end
  return out
end

-- Only fixed allowlisted UI commands, only on an explicit click, no arbitrary argument dispatch.
function R.Open(id, isLoaded, inCombat, handlers)
  local e = byId[id]
  if not e or not e[5] then return false, "No verified launcher; use the addon's own commands." end
  local ok, combat = pcall(inCombat)
  if not ok or combat ~= false then return false, "Unavailable during combat." end
  local checked, loaded = pcall(isLoaded, id)
  if not checked or loaded ~= true then return false, "Addon is not loaded." end
  local handler = handlers[e[5]]
  if type(handler) ~= "function" then return false, "Addon launcher is unavailable." end
  local called = pcall(handler, e[6])
  if not called then return false, "Addon launcher returned an error." end
  return true, "Opened " .. e[2] .. "."
end
