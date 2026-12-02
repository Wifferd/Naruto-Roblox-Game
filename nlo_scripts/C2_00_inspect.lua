-- NLO Claude 2 / step 0: READ-ONLY survey (only creates NLO_Districts if missing).
-- Paste into Studio's Command Bar (Edit mode), press Enter, copy the whole Output back.
local W = workspace
local function ext(root)
	local mn = Vector3.new(math.huge, math.huge, math.huge)
	local mx = -mn
	local n = 0
	local list = root:IsA("BasePart") and { root } or root:GetDescendants()
	for _, p in ipairs(list) do
		if p:IsA("BasePart") then
			n += 1
			local h = p.Size / 2
			for _, sx in ipairs({ -1, 1 }) do
				for _, sy in ipairs({ -1, 1 }) do
					for _, sz in ipairs({ -1, 1 }) do
						local c = p.CFrame:PointToWorldSpace(Vector3.new(h.X * sx, h.Y * sy, h.Z * sz))
						mn = mn:Min(c)
						mx = mx:Max(c)
					end
				end
			end
		end
	end
	if n == 0 then return 0, "(no parts)" end
	return n, ("X %.0f..%.0f  Y %.0f..%.0f  Z %.0f..%.0f"):format(mn.X, mx.X, mn.Y, mx.Y, mn.Z, mx.Z)
end
local function attrs(i)
	local t = {}
	for k, v in pairs(i:GetAttributes()) do table.insert(t, k .. "=" .. tostring(v)) end
	return #t > 0 and (" {" .. table.concat(t, ", ") .. "}") or ""
end

print("=== NLO SURVEY ===")
print("Top-level Workspace:")
for _, c in ipairs(W:GetChildren()) do
	if not c:IsA("Camera") and c ~= W.Terrain then
		local n, e = ext(c)
		print(("  %s [%s] parts=%d %s"):format(c.Name, c.ClassName, n, e))
	end
end

local D = W:FindFirstChild("NLO_Districts")
if not D then
	D = Instance.new("Folder")
	D.Name = "NLO_Districts"
	D.Parent = W
	print("Created Workspace/NLO_Districts (was missing)")
end
print("NLO_Districts children:")
for _, c in ipairs(D:GetChildren()) do
	local n, e = ext(c)
	print(("  %s [%s] parts=%d %s%s"):format(c.Name, c.ClassName, n, e, attrs(c)))
	for _, g in ipairs(c:GetChildren()) do
		local gn, ge = ext(g)
		print(("     - %s [%s] parts=%d %s"):format(g.Name, g.ClassName, gn, ge))
	end
end

local C = W:FindFirstChild("NLO_Core")
if C then
	print("NLO_Core children (roads/buildings):")
	local shown = 0
	for _, c in ipairs(C:GetChildren()) do
		if shown < 60 then
			local n, e = ext(c)
			print(("  %s parts=%d %s"):format(c.Name, n, e))
			shown += 1
		end
	end
	print(("  (%d children total)"):format(#C:GetChildren()))
end

-- Any markers for zones / entrances anywhere
print("Zone/entrance markers:")
for _, d in ipairs(W:GetDescendants()) do
	local nm = d.Name:lower()
	if nm:find("entrance") or nm:find("zone") or d:GetAttribute("Zone") or d:GetAttribute("Entrance") then
		local p = d:IsA("BasePart") and d.Position or (d:IsA("Model") and d:GetPivot().Position)
		print(("  %s (%s) %s%s"):format(d:GetFullName(), d.ClassName, p and ("@ %.0f,%.0f,%.0f"):format(p.X, p.Y, p.Z) or "", attrs(d)))
	end
end

-- Ember palette so new zones match the existing style
local pal = {}
for _, p in ipairs(D:GetDescendants()) do
	if p:IsA("BasePart") then
		local k = p.Material.Name .. " " .. p.BrickColor.Name
		pal[k] = (pal[k] or 0) + 1
	end
end
local arr = {}
for k, v in pairs(pal) do table.insert(arr, { k, v }) end
table.sort(arr, function(a, b) return a[2] > b[2] end)
print("District palette (top 10):")
for i = 1, math.min(10, #arr) do print(("  %s x%d"):format(arr[i][1], arr[i][2])) end

local _, occ = W.Terrain:ReadVoxels(Region3.new(Vector3.new(-8, -8, -8), Vector3.new(8, 0, 8)), 4)
print("Terrain at origin present: " .. tostring(occ[1][1][1] > 0))
print("Camera type: " .. W.CurrentCamera.CameraType.Name)
print("=== END SURVEY ===")
