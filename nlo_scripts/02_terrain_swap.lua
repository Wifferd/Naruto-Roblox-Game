-- NLO step 2: swap the flat grass Parts for real Roblox Terrain.
-- Paste into the Command Bar (Edit mode). Reversible: the old grass Parts are moved
-- to ServerStorage/NLO_Backup_GrassParts, not deleted.
local core = workspace:FindFirstChild("NLO_Core")
assert(core, "NLO_Core folder not found")

-- Find the big flat grass ground Parts (top surface near Y=0, at least 400 studs wide)
local grass = {}
for _, p in ipairs(core:GetDescendants()) do
	if p:IsA("BasePart") and p.Material == Enum.Material.Grass
		and p.Size.X >= 400 and p.Size.Z >= 400 then
		local top = p.Position.Y + p.Size.Y / 2
		if math.abs(top) < 2 then table.insert(grass, p) end
	end
end
assert(#grass > 0, "No ground grass Parts found - check their Material/size")
print("Found " .. #grass .. " ground Parts")

-- Overall bounds of the ground
local minX, maxX, minZ, maxZ = math.huge, -math.huge, math.huge, -math.huge
for _, p in ipairs(grass) do
	minX = math.min(minX, p.Position.X - p.Size.X / 2)
	maxX = math.max(maxX, p.Position.X + p.Size.X / 2)
	minZ = math.min(minZ, p.Position.Z - p.Size.Z / 2)
	maxZ = math.max(maxZ, p.Position.Z + p.Size.Z / 2)
end
print(("Ground bounds X %.0f..%.0f  Z %.0f..%.0f"):format(minX, maxX, minZ, maxZ))

-- Fill terrain: grass 4 thick (Y -4..0) over dirt (Y -16..-4), in 512-stud chunks.
local T = workspace.Terrain
local CH = 512
local x = minX
while x < maxX do
	local w = math.min(CH, maxX - x)
	local z = minZ
	while z < maxZ do
		local d = math.min(CH, maxZ - z)
		local cx, cz = x + w / 2, z + d / 2
		T:FillBlock(CFrame.new(cx, -10, cz), Vector3.new(w, 12, d), Enum.Material.Ground)
		T:FillBlock(CFrame.new(cx, -2, cz), Vector3.new(w, 4, d), Enum.Material.Grass)
		z += d
	end
	task.wait()
	x += w
end

-- Move old Parts to a backup folder
local SS = game:GetService("ServerStorage")
local bk = SS:FindFirstChild("NLO_Backup_GrassParts") or Instance.new("Folder")
bk.Name = "NLO_Backup_GrassParts"
bk.Parent = SS
for _, p in ipairs(grass) do p.Parent = bk end

T:SetMaterialColor(Enum.Material.Grass, Color3.fromRGB(96, 140, 70))
T.Decoration = true -- animated grass blades

print("Terrain swap done. Old ground Parts are in ServerStorage/NLO_Backup_GrassParts")
