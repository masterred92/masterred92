-- Development prototype. No polling, no direct SavedVariables writes, no gameplay actions. Explicit launcher clicks may change addon visibility.
local _, ns = ...
local R = ns.Registry
local frame, page, rows = nil, 1, {}
local PAGE_SIZE = 9
local query, groupIndex, loadedOnly = "", 1, false
local groups = { "All", "Combat", "Frost", "Economy", "Raid & utility" }
local function loaded(id)
  if not (C_AddOns and C_AddOns.IsAddOnLoaded) then return false end
  local active = C_AddOns.IsAddOnLoaded(id)
  return active == true
end
local function combat()
  if InCombatLockdown then return InCombatLockdown() == true end
  if C_RestrictedActions and C_RestrictedActions.InCombatLockdown then return C_RestrictedActions.InCombatLockdown() == true end
  return true -- fail closed if the client cannot tell us
end
local function label(parent, size, x, y)
  local f = parent:CreateFontString(nil, "OVERLAY", size)
  f:SetPoint("TOPLEFT", x, y)
  f:SetJustifyH("LEFT")
  return f
end
local function button(parent, text, width, x, y, click)
  local b = CreateFrame("Button", nil, parent, "UIPanelButtonTemplate")
  b:SetSize(width, 24); b:SetPoint("TOPLEFT", x, y); b:SetText(text)
  b:SetScript("OnClick", click)
  return b
end
local function refresh()
  if not frame or combat() then return end
  local all = R.Rows(loaded, SlashCmdList)
  local total = 0
  for _, entry in ipairs(all) do if entry.loaded then total = total + 1 end end
  all = R.Filter(all, query, groups[groupIndex], loadedOnly)
  local pages = math.max(1, math.ceil(#all / PAGE_SIZE))
  page = math.max(1, math.min(pages, page))
  frame.summary:SetText(("%d of %d loaded | %d matches | Page %d of %d"):format(total, #R.entries, #all, page, pages))
  for i, row in ipairs(rows) do
    local e = all[(page - 1) * PAGE_SIZE + i]
    row.entry = e
    if e then
      row.name:SetText(e.name .. "  [" .. e.group .. "]")
      row.hint:SetText((e.loaded and "Loaded" or "Not loaded") .. "  |  " .. (e.hint or "Use addon's own controls"))
      row.open:SetEnabled(e.canOpen)
      row.name:Show(); row.hint:Show(); row.open:Show()
    else row.name:Hide(); row.hint:Hide(); row.open:Hide() end
  end
  frame.previous:SetEnabled(page > 1); frame.next:SetEnabled(page < pages)
end
local function build()
  frame = CreateFrame("Frame", "MasterRedHubFrame", UIParent, "BackdropTemplate")
  frame:SetSize(540, 620); frame:SetPoint("CENTER")
  frame:SetFrameStrata("DIALOG"); frame:SetClampedToScreen(true)
  frame:SetMovable(true); frame:EnableMouse(true); frame:RegisterForDrag("LeftButton")
  frame:SetScript("OnDragStart", function(self) if not combat() then self:StartMoving() end end)
  frame:SetScript("OnDragStop", function(self) self:StopMovingOrSizing() end)
  if frame.SetBackdrop then
    frame:SetBackdrop({ bgFile = "Interface\\Buttons\\WHITE8X8", edgeFile = "Interface\\Buttons\\WHITE8X8", edgeSize = 2 })
    frame:SetBackdropColor(0.078, 0.078, 0.086, 0.98); frame:SetBackdropBorderColor(0.859, 0.208, 0.227, 1)
  end
  label(frame, "GameFontNormalLarge", 16, -14):SetText("MasterRed | Development hub")
  frame.summary = label(frame, "GameFontHighlightSmall", 16, -38)
  local close = CreateFrame("Button", nil, frame, "UIPanelCloseButton")
  close:SetPoint("TOPRIGHT", -4, -4)
  local search = CreateFrame("EditBox", nil, frame, "InputBoxTemplate")
  search:SetSize(224, 24); search:SetPoint("TOPLEFT", 20, -62)
  search:SetAutoFocus(false); search:SetMaxLetters(100)
  search:SetScript("OnTextChanged", function(self)
    query = self:GetText() or ""; page = 1; refresh()
  end)
  search:SetScript("OnEscapePressed", function(self) self:ClearFocus() end)
  search:SetScript("OnEnterPressed", function(self) self:ClearFocus() end)
  button(frame, "All", 116, 254, -62, function(self)
    if combat() then return end
    groupIndex = groupIndex % #groups + 1; page = 1
    self:SetText(groups[groupIndex]); refresh()
  end)
  button(frame, "All statuses", 140, 380, -62, function(self)
    if combat() then return end
    loadedOnly = not loadedOnly; page = 1
    self:SetText(loadedOnly and "Loaded only" or "All statuses"); refresh()
  end)
  for i = 1, PAGE_SIZE do
    local y = -106 - (i - 1) * 43
    local row = { name = label(frame, "GameFontNormal", 16, y), hint = label(frame, "GameFontHighlightSmall", 16, y - 17) }
    row.open = button(frame, "Open", 74, 448, y - 3, function()
      if row.entry then
        local ok, message = R.Open(row.entry.id, loaded, combat, SlashCmdList)
        frame.status:SetText(message)
        if ok then frame:Hide() end
      end
    end)
    rows[i] = row
  end
  frame.status = label(frame, "GameFontHighlightSmall", 16, -497)
  frame.status:SetText("Search by name or command. Open uses the addon's own controls.")
  frame.previous = button(frame, "Previous", 96, 16, -534, function() if not combat() then page = page - 1; refresh() end end)
  frame.next = button(frame, "Next", 96, 124, -534, function() if not combat() then page = page + 1; refresh() end end)
  button(frame, "Refresh", 96, 232, -534, refresh)
  local presetButtons = { { "Compact", "compact" }, { "Standard", "standard" }, { "Large", "large" } }
  for i, entry in ipairs(presetButtons) do
    local preset = entry[2]
    button(frame, entry[1], 96, 16 + (i - 1) * 108, -568, function()
      local _, message = R.ApplyScale(preset, loaded, combat, SlashCmdList)
      frame.status:SetText(message)
    end)
  end
  label(frame, "GameFontHighlightSmall", 344, -574):SetText("Class counter scale")
  if UISpecialFrames then table.insert(UISpecialFrames, "MasterRedHubFrame") end
  frame:RegisterEvent("ADDON_LOADED"); frame:RegisterEvent("PLAYER_REGEN_ENABLED")
  frame:SetScript("OnEvent", function(self) if self:IsShown() then refresh() end end)
  frame:Hide()
end
SLASH_MASTERREDHUB1 = "/masterred"
SlashCmdList.MASTERREDHUB = function()
  if combat() then print("MasterRed Hub: available out of combat."); return end
  if not frame then build() end
  if frame:IsShown() then frame:Hide() else refresh(); frame:Show() end
end
