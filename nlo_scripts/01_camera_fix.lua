-- NLO step 1: camera fix. Paste into Studio's Command Bar (Edit mode) and press Enter.
local StarterPlayer = game:GetService("StarterPlayer")

-- 1. Fix the camera saved in the place file
workspace.CurrentCamera.CameraType = Enum.CameraType.Custom

-- 2. Zoom limits for players
StarterPlayer.CameraMaxZoomDistance = 60
StarterPlayer.CameraMinZoomDistance = 0.5
StarterPlayer.CameraMode = Enum.CameraMode.Classic

-- 3. Safety net: force the default third-person camera on every client at spawn
local sps = StarterPlayer:FindFirstChild("StarterPlayerScripts")
local old = sps:FindFirstChild("NLO_CameraReset")
if old then old:Destroy() end
local ls = Instance.new("LocalScript")
ls.Name = "NLO_CameraReset"
ls.Source = [[
local cam = workspace.CurrentCamera
cam.CameraType = Enum.CameraType.Custom
local plr = game:GetService("Players").LocalPlayer
plr.CharacterAdded:Connect(function(char)
	cam.CameraType = Enum.CameraType.Custom
	cam.CameraSubject = char:WaitForChild("Humanoid")
end)
]]
ls.Parent = sps

print("NLO camera fix applied: CameraType=Custom, MaxZoom=60")
