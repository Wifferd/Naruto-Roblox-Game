"""Run the mist village scripts outside Roblox against small stand-ins for its objects.

python tests/run_mist_tests.py PATH_TO_LUAU     (the luau command-line tool, github.com/luau-lang/luau)
This tests our own logic. It can't show how the mist looks or runs in Studio.
"""
import os
import subprocess
import sys
import tempfile

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "mist_village")


def read(name):
    return open(os.path.join(SRC, name)).read().replace("--!strict", "")


TEST = """
local MistMath = (function() %s end)()
-- stand-ins
local V3 = {} V3.__index = function(s, k) if k == "Magnitude" then return math.sqrt(s.X^2 + s.Y^2 + s.Z^2) end return nil end
V3.__sub = function(a, b) return setmetatable({X = a.X - b.X, Y = a.Y - b.Y, Z = a.Z - b.Z}, V3) end
local function v3(x, y, z) return setmetatable({X = x, Y = y, Z = z}, V3) end
local Vector2 = {new = function(x, y) return {X = x, Y = y, Magnitude = math.sqrt(x * x + y * y)} end}
local CF = {} CF.__index = CF
CF.__mul = function(a, b) return setmetatable({X = a.X + b.X, Y = a.Y + b.Y, Z = a.Z + b.Z, roll = a.roll + b.roll, Position = v3(a.X + b.X, a.Y + b.Y, a.Z + b.Z)}, CF) end
local function cf(x, y, z, r) return setmetatable({X = x, Y = y, Z = z, roll = r or 0, Position = v3(x, y, z)}, CF) end
local CFrame = {new = function(x, y, z) return cf(x, y, z) end, Angles = function(_, _, r) return cf(0, 0, 0, r) end}
local function pack(...) return {...} end
local Color3 = {fromRGB = pack}
local ColorSequence, NumberSequence, NumberSequenceKeypoint, NumberRange = {new = pack}, {new = pack}, {new = pack}, {new = pack}
local Enum = {ParticleEmitterShape = {Box = 1}, ParticleEmitterShapeStyle = {Volume = 1}}
local emitters, byPart = 0, {}
local Instance = {new = function(c) emitters += 1 return setmetatable({ClassName = c, Destroy = function(s) s.gone = true emitters -= 1 end}, {__newindex = function(t, k, v) rawset(t, k, v) if k == 'Parent' then byPart[v] = t end end}) end}
local Config = (function() %s end)()
local function signal() local fs = {} return {Connect = function(_, f) table.insert(fs, f) end, fire = function(...) for _, f in fs do f(...) end end} end
local tags, add, rem = {}, {}, {}
for _, t in {Config.BankTag, Config.BoatTag} do tags[t], add[t], rem[t] = {}, signal(), signal() end
local frame, gui, uis = signal(), {ReducedMotionEnabled = false}, {TouchEnabled = false}
local CS = {GetTagged = function(_, t) return tags[t] end, GetInstanceAddedSignal = function(_, t) return add[t] end, GetInstanceRemovedSignal = function(_, t) return rem[t] end}
local folder = {WaitForChild = function(_, n) return n end}
local services = {CollectionService = CS, GuiService = gui, UserInputService = uis, RunService = {PreRender = frame}, ReplicatedStorage = {WaitForChild = function() return folder end}}
local game = {GetService = function(_, n) return assert(services[n], n) end}
local clock = 0
local workspace = {CurrentCamera = {CFrame = cf(0, 5, 0)}, GetServerTimeNow = function() return clock end}
local require = function(n) return assert(({MistConfig = Config, MistMath = MistMath})[n], n) end
local function part(x, z, size) return {IsA = function(_, c) return c == "BasePart" end, Position = v3(x, 0, z), Size = v3(size, 8, size)} end
local function boat(x, z) local m = {Parent = true, at = cf(x, 0, z), moves = 0}
  m.IsA = function(_, c) return c == "Model" end m.GetPivot = function() return m.at end m.PivotTo = function(_, c) m.at = c m.moves += 1 end return m end

local all = {}
for i = 1, 20 do all[i] = part(i * 20, 0, 40) table.insert(tags[Config.BankTag], all[i]) end
local near, far = boat(30, 10), boat(2000, 0)
tags[Config.BoatTag] = {near, far}
;(function() %s end)()
local function enabled(p) local e = byPart[p] return e ~= nil and e.Enabled and not e.gone end
local function running() local n = 0 for _, p in all do if enabled(p) then n += 1 end end return n end
local function step(dt) clock += dt frame.fire(dt) end
local passed = 0
local function check(name, ok) assert(ok, "FAILED: " .. name) passed += 1 print("ok  " .. name) end

check("one emitter for each bank", emitters == 20)
local got = MistMath.nearest({{item = "c", distance = 9}, {item = "a", distance = 1}, {item = "x", distance = 99}, {item = "b", distance = 5}}, 2, 50)
check("nearest keeps the closest, in order, within the limit", #got == 2 and got[1] == "a" and got[2] == "b")
check("nearest copes with nothing", #MistMath.nearest({}, 4, 10) == 0)
check("rate is capped for huge banks and never zero", MistMath.rate(900, 900, 1.6, 6) == 6 and MistMath.rate(1, 1, 1.6, 6) == 0.4)
local top, roll = 0, 0
for i = 0, 5000 do local y, r = MistMath.bob(i * 0.05, 1.1, 4.2, 0.14, 1.4) top, roll = math.max(top, math.abs(y)), math.max(roll, math.abs(r)) end
check("boats never move past their set limits", top <= 0.14 + 1e-9 and roll <= math.rad(1.4) + 1e-9 and top > 0.08)
step(0.016)
check("exactly the nearest 8 banks run", running() == 8 and enabled(all[1]) and enabled(all[8]) and not enabled(all[9]))
check("near boat moves, far boat is left alone", near.moves == 1 and far.moves == 0)
workspace.CurrentCamera.CFrame = cf(400, 5, 0) step(0.6)
check("banks follow the camera", enabled(all[20]) and not enabled(all[1]) and running() == 8)
workspace.CurrentCamera.CFrame = cf(5000, 5, 0) step(0.6)
check("nothing runs far away, and the boat is put back exactly", running() == 0 and near.at.X == 30 and near.at.Y == 0 and near.at.roll == 0)
local m = near.moves step(0.1)
check("resting boats cost no more moves", near.moves == m)
workspace.CurrentCamera.CFrame = cf(0, 5, 0) uis.TouchEnabled = true step(0.6)
check("touch devices run 4 banks", running() == 4)
gui.ReducedMotionEnabled = true step(0.1)
check("reduced motion keeps boats still", near.at.Y == 0 and near.at.roll == 0)
rem[Config.BankTag].fire(all[1]) rem[Config.BoatTag].fire(near) step(0.6)
check("streamed-out banks are cleaned up", emitters == 19)
add[Config.BankTag].fire(all[1]) add[Config.BankTag].fire(all[1])
check("streaming back in never doubles up", emitters == 20)
print(passed .. " checks passed")
"""


def main():
    code = TEST % (read("MistMath.luau"), read("MistConfig.luau"), read("MistVillage.client.luau"))
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "test.luau")
        open(path, "w").write(code)
        r = subprocess.run([sys.argv[1], path], capture_output=True, text=True)
    print(r.stdout + r.stderr)
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
