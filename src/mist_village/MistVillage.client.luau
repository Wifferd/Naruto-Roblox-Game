--!strict
-- Drifting mist and rocking boats for the mist village. Runs on each player's device only.
-- It works from tags, so it needs no layout and copes with parts streaming in and out.
-- It never touches Lighting, Atmosphere, the camera or any shared setting.

local CollectionService = game:GetService("CollectionService")
local GuiService = game:GetService("GuiService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local shared_ = ReplicatedStorage:WaitForChild("NLO_MistVillage")
local Config = require(shared_:WaitForChild("MistConfig")) :: any
local MistMath = require(shared_:WaitForChild("MistMath")) :: any

type Boat = { base: CFrame, phase: number, moved: boolean }

local banks: { [BasePart]: ParticleEmitter } = {}
local boats: { [Model]: Boat } = {}

local function makeEmitter(part: BasePart): ParticleEmitter
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = "NLO_Mist"
	emitter.Texture = Config.Texture
	emitter.Color = ColorSequence.new(Config.Colour :: Color3)
	emitter.Shape = Enum.ParticleEmitterShape.Box
	emitter.ShapeStyle = Enum.ParticleEmitterShapeStyle.Volume
	emitter.Size = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 9),
		NumberSequenceKeypoint.new(1, 17),
	})
	emitter.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(0.3, 0.84),
		NumberSequenceKeypoint.new(0.7, 0.86),
		NumberSequenceKeypoint.new(1, 1),
	})
	emitter.Lifetime = NumberRange.new(9, 14)
	emitter.Speed = NumberRange.new(0.3, 0.9)
	emitter.Rotation = NumberRange.new(0, 360)
	emitter.RotSpeed = NumberRange.new(-4, 4)
	emitter.SpreadAngle = Vector2.new(180, 12)
	emitter.LightInfluence = 1 -- goes dark at night with everything else
	emitter.Rate = MistMath.rate(part.Size.X, part.Size.Z, Config.RatePerThousandStuds, Config.MaxRate)
	emitter.Enabled = false
	emitter.Parent = part
	return emitter
end

local function addBank(instance: Instance)
	if instance:IsA("BasePart") and not banks[instance] then
		banks[instance] = makeEmitter(instance)
	end
end

local function removeBank(instance: Instance)
	local emitter = banks[instance :: BasePart]
	if emitter then
		banks[instance :: BasePart] = nil
		emitter:Destroy()
	end
end

local function addBoat(instance: Instance)
	if instance:IsA("Model") and not boats[instance] then
		local base = instance:GetPivot()
		-- the phase comes from the position, so neighbouring boats differ but every player sees the same
		boats[instance] = { base = base, phase = (base.X * 0.37 + base.Z * 0.61) % (2 * math.pi), moved = false }
	end
end

local function removeBoat(instance: Instance)
	local boat = boats[instance :: Model]
	if boat then
		boats[instance :: Model] = nil
		if boat.moved and instance.Parent then
			(instance :: Model):PivotTo(boat.base)
		end
	end
end

local function watch(tag: string, added: (Instance) -> (), removed: (Instance) -> ())
	CollectionService:GetInstanceAddedSignal(tag):Connect(added)
	CollectionService:GetInstanceRemovedSignal(tag):Connect(removed)
	for _, instance in CollectionService:GetTagged(tag) do
		added(instance)
	end
end

local function updateBanks(eye: Vector3)
	local ranked = {}
	for part in banks do
		-- measured to the edge of the bank, so a wide one doesn't switch off while you stand in it
		local flat = Vector2.new(part.Position.X - eye.X, part.Position.Z - eye.Z).Magnitude
		table.insert(ranked, { item = part, distance = math.max(0, flat - math.max(part.Size.X, part.Size.Z) / 2) })
	end
	local limit = if UserInputService.TouchEnabled then Config.MaxBanksTouch else Config.MaxBanks
	local active: { [BasePart]: boolean } = {}
	for _, part in MistMath.nearest(ranked, limit, Config.BankRange) do
		active[part] = true
	end
	for part, emitter in banks do
		emitter.Enabled = active[part] == true
	end
end

local function updateBoats(eye: Vector3, now: number)
	local still = GuiService.ReducedMotionEnabled
	for model, boat in boats do
		if still or (boat.base.Position - eye).Magnitude > Config.BoatRange then
			if boat.moved then
				boat.moved = false
				model:PivotTo(boat.base)
			end
		else
			local rise, roll = MistMath.bob(now, boat.phase, Config.BoatPeriod, Config.BoatRise, Config.BoatRoll)
			boat.moved = true
			model:PivotTo(boat.base * CFrame.new(0, rise, 0) * CFrame.Angles(0, 0, roll))
		end
	end
end

watch(Config.BankTag, addBank, removeBank)
watch(Config.BoatTag, addBoat, removeBoat)

local sinceScan = math.huge
RunService.PreRender:Connect(function(dt: number)
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	local eye = camera.CFrame.Position
	sinceScan += dt
	if sinceScan >= Config.ScanInterval then
		sinceScan = 0
		updateBanks(eye)
	end
	updateBoats(eye, workspace:GetServerTimeNow() % 3600)
end)
