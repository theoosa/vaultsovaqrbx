--!strict
-- Sovaq Studios — R15BlockRig
-- Turns a Model of 15 rigid MeshParts named like R15 parts (Head, UpperTorso, LowerTorso, Left/Right UpperArm,
-- LowerArm, Hand, UpperLeg, LowerLeg, Foot) into a classic, animatable R15 NPC:
--   HumanoidRootPart + R15 rig attachments in every part + joints via Humanoid:BuildRigFromAttachments()
--   (AnimationConstraint + BallSocket on current engines, Motor6D on older ones)
--   + Humanoid (R15) + Animator + grip attachments. Rigid parts, no skinning: the Roblox "blocky" look.
-- The model must already stand on the ground (feet at groundY) facing -Z, at its final scale.
-- Put it in ServerStorage as a ModuleScript, or paste the function into the command bar.

local PARTS = {
	"Head", "UpperTorso", "LowerTorso",
	"LeftUpperArm", "LeftLowerArm", "LeftHand", "RightUpperArm", "RightLowerArm", "RightHand",
	"LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperLeg", "RightLowerLeg", "RightFoot",
}

local function top(p: BasePart): number
	return p.Position.Y + p.Size.Y / 2
end

local function bottom(p: BasePart): number
	return p.Position.Y - p.Size.Y / 2
end

local function attach(part: BasePart, name: string, worldPos: Vector3)
	local old = part:FindFirstChild(name)
	if old then
		old:Destroy()
	end
	local a = Instance.new("Attachment")
	a.Name = name
	a.CFrame = part.CFrame:Inverse() * CFrame.new(worldPos)
	a.Parent = part
end

return function(model: Model, groundY: number?): string
	local ground = groundY or 0
	local P: { [string]: BasePart } = {}
	for _, n in PARTS do
		local p = model:FindFirstChild(n)
		assert(p and p:IsA("BasePart"), "missing R15 part " .. n)
		p.Anchored = false
		p.CanCollide = (n == "Head" or n == "UpperTorso" or n == "LowerTorso")
		p.CanQuery = true
		p.CanTouch = true
		if p:IsA("MeshPart") then
			p.CollisionFidelity = Enum.CollisionFidelity.Box
		end
		for _, j in p:GetChildren() do
			if j:IsA("Motor6D") or (j:IsA("Attachment") and j.Name:find("RigAttachment")) then
				j:Destroy()
			end
		end
		P[n] = p
	end

	local height = 0
	for _, p in P do
		height = math.max(height, top(p) - ground)
	end

	-- joint positions from the blocks themselves
	local ut, lt, hd = P.UpperTorso, P.LowerTorso, P.Head
	local waistY = bottom(ut)
	local hipY = math.min(top(P.LeftUpperLeg), top(P.RightUpperLeg)) - P.LeftUpperLeg.Size.X * 0.2
	local cx = (P.LeftUpperLeg.Position.X + P.RightUpperLeg.Position.X) / 2
	local cz = (P.LeftUpperLeg.Position.Z + P.RightUpperLeg.Position.Z) / 2
	local rootPos = Vector3.new(cx, (waistY + hipY) / 2, cz)

	-- HumanoidRootPart: invisible, sized to the character, centred on the root joint
	local hrp = model:FindFirstChild("HumanoidRootPart") :: Part?
	if not hrp then
		hrp = Instance.new("Part")
		hrp.Name = "HumanoidRootPart"
		hrp.Parent = model
	end
	local s = height / 5.2
	hrp.Size = Vector3.new(2, 2, 1) * s
	hrp.CFrame = CFrame.new(rootPos)
	hrp.Transparency = 1
	hrp.CanCollide = false
	hrp.Anchored = false
	hrp.Massless = false
	for _, j in hrp:GetChildren() do
		if j:IsA("Motor6D") or j:IsA("Attachment") then
			j:Destroy()
		end
	end

	local function joint(name: string, a: BasePart, b: BasePart, pos: Vector3)
		attach(a, name .. "RigAttachment", pos)
		attach(b, name .. "RigAttachment", pos)
	end
	joint("Root", hrp, lt, rootPos)
	joint("Waist", lt, ut, Vector3.new(ut.Position.X, waistY, ut.Position.Z))
	joint("Neck", ut, hd, Vector3.new(ut.Position.X, top(ut), ut.Position.Z))
	for _, side in { "Left", "Right" } do
		local ua, la, h = P[side .. "UpperArm"], P[side .. "LowerArm"], P[side .. "Hand"]
		local ul, ll, f = P[side .. "UpperLeg"], P[side .. "LowerLeg"], P[side .. "Foot"]
		joint(side .. "Shoulder", ut, ua, Vector3.new(ua.Position.X, top(ua) - ua.Size.X * 0.4, ua.Position.Z))
		joint(side .. "Elbow", ua, la, Vector3.new(la.Position.X, top(la), la.Position.Z))
		joint(side .. "Wrist", la, h, Vector3.new(h.Position.X, top(h), h.Position.Z))
		joint(side .. "Hip", lt, ul, Vector3.new(ul.Position.X, hipY, ul.Position.Z))
		joint(side .. "Knee", ul, ll, Vector3.new(ll.Position.X, top(ll), ll.Position.Z))
		joint(side .. "Ankle", ll, f, Vector3.new(f.Position.X, top(f), f.Position.Z))
		attach(h, side .. "GripAttachment", Vector3.new(h.Position.X, bottom(h) + h.Size.Y * 0.3, h.Position.Z))
	end
	attach(hd, "HatAttachment", Vector3.new(hd.Position.X, top(hd), hd.Position.Z))
	attach(hd, "FaceFrontAttachment", Vector3.new(hd.Position.X, hd.Position.Y, hd.Position.Z - hd.Size.Z / 2))

	local hum = model:FindFirstChildOfClass("Humanoid")
	if not hum then
		hum = Instance.new("Humanoid")
		hum.Parent = model
	end
	hum.RigType = Enum.HumanoidRigType.R15
	hum.AutomaticScalingEnabled = false
	hum.RequiresNeck = true
	if not hum:FindFirstChildOfClass("Animator") then
		Instance.new("Animator").Parent = hum
	end
	model.PrimaryPart = hrp
	hum:BuildRigFromAttachments()
	hum.HipHeight = bottom(hrp) - ground

	-- current engines build AnimationConstraint (+ BallSocket) joints; older ones build Motor6D
	local joints = 0
	for _, d in model:GetDescendants() do
		if d:IsA("Motor6D") or d:IsA("AnimationConstraint") then
			joints += 1
		end
	end
	return string.format("R15 rig: %d joints, height %.2f, HipHeight %.2f", joints, height, hum.HipHeight)
end
