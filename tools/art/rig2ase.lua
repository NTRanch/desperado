-- rig2ase@1 (Lua half): assemble hero frames into hero.aseprite
-- with one tag per animation, per-frame durations from the
-- manifest, and the hero palette baked in + saved as .gpl.
-- Batch contract (tiger-style-aseprite): no UI, params validated
-- up front, failure via error(), success via the OK sentinel.
local p = app.params
assert(p ~= nil, "no params")
local manifest_path = p["manifest"]
local out_ase = p["out_ase"]
local out_gpl = p["out_gpl"]
assert(manifest_path and out_ase and out_gpl,
       "params manifest/out_ase/out_gpl are required")
assert(out_ase ~= manifest_path, "output must differ from input")

-- palette (must match tools/art/rig_hero.py PAL + outline)
local PALETTE = {
  {25, 16, 8}, {20, 16, 15}, {58, 44, 40}, {233, 220, 195},
  {224, 161, 115}, {196, 127, 78}, {242, 192, 150}, {184, 92, 30},
  {105, 55, 42}, {138, 81, 56}, {66, 35, 26}, {46, 26, 18},
  {232, 220, 196}, {201, 178, 142}, {217, 158, 64}, {242, 192, 99},
  {38, 32, 43}, {58, 52, 66}, {94, 58, 38}, {58, 36, 21},
  {38, 36, 44}, {74, 70, 84}, {255, 233, 168}, {255, 255, 240},
  {255, 243, 214}, {235, 92, 56}, {89, 184, 242}, {115, 224, 133},
  {122, 79, 48},
}

-- read manifest: lines of anim<TAB>path<TAB>duration_ms
local entries = {}
local order = {}
local fh = assert(io.open(manifest_path, "r"))
for line in fh:lines() do
  local anim, path, dur = line:match("([^\t]+)\t([^\t]+)\t(%d+)")
  assert(anim and path and dur, "bad manifest line: " .. line)
  entries[#entries + 1] = {anim = anim, path = path,
                           dur = tonumber(dur) / 1000.0}
  if order[#order] ~= anim then order[#order + 1] = anim end
end
fh:close()
assert(#entries > 0, "empty manifest")

local spr = Sprite(64, 64)
spr.filename = out_ase
local layer = spr.layers[1]
layer.name = "hero"

app.transaction("rig2ase build", function()
  local pal = spr.palettes[1]
  pal:resize(#PALETTE + 1)
  pal:setColor(0, Color{ r = 0, g = 0, b = 0, a = 0 })
  for i, rgb in ipairs(PALETTE) do
    pal:setColor(i, Color{ r = rgb[1], g = rgb[2], b = rgb[3],
                           a = 255 })
  end
  local ranges = {}
  for i, e in ipairs(entries) do
    local frame
    if i == 1 then
      frame = spr.frames[1]
    else
      frame = spr:newFrame()
    end
    frame.duration = e.dur
    local img = Image{ fromFile = e.path }
    assert(img ~= nil, "cannot load " .. e.path)
    assert(img.width == 64 and img.height == 64,
           "frame not 64x64: " .. e.path)
    local cel = spr:newCel(layer, frame)
    cel.image = img
    local r = ranges[e.anim]
    if r == nil then
      ranges[e.anim] = { from = i, to = i }
    else
      r.to = i
    end
  end
  for _, anim in ipairs(order) do
    local r = ranges[anim]
    local tag = spr:newTag(r.from, r.to)
    tag.name = anim
  end
  local pal2 = spr.palettes[1]
  pal2:saveAs(out_gpl)
end)

spr:saveAs(out_ase)
print("OK " .. out_ase)
