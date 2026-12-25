--!strict
-- Plain calculations for the mist village, kept apart from Roblox objects so they can be tested alone.

local MistMath = {}

export type Ranked<T> = { item: T, distance: number }

-- The nearest `limit` items within `range`, closest first.
function MistMath.nearest<T>(ranked: { Ranked<T> }, limit: number, range: number): { T }
	local inside: { Ranked<T> } = {}
	for _, entry in ranked do
		if entry.distance <= range then
			table.insert(inside, entry)
		end
	end
	table.sort(inside, function(a: Ranked<T>, b: Ranked<T>)
		return a.distance < b.distance
	end)
	local out: { T } = {}
	for i = 1, math.min(limit, #inside) do
		out[i] = inside[i].item
	end
	return out
end

-- Particles per second for a bank of this footprint.
function MistMath.rate(sizeX: number, sizeZ: number, perThousand: number, maxRate: number): number
	return math.clamp(sizeX * sizeZ / 1000 * perThousand, 0.4, maxRate)
end

-- Rise in studs and roll in radians. Two waves of different lengths stop boats moving like a metronome.
function MistMath.bob(t: number, phase: number, period: number, rise: number, rollDegrees: number): (number, number)
	local w = 2 * math.pi * t / period
	local y = rise * (0.7 * math.sin(w + phase) + 0.3 * math.sin(w * 0.61 + phase * 1.7))
	local roll = math.rad(rollDegrees) * (0.75 * math.sin(w * 0.83 + phase + 0.9) + 0.25 * math.sin(w * 1.37 + phase))
	return y, roll
end

return MistMath
