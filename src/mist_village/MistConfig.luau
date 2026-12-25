--!strict
-- Settings for the mist village effects. Everything a designer may want to tune is here.

export type MistConfig = {
	BankTag: string,
	BoatTag: string,
	MaxBanks: number,
	MaxBanksTouch: number,
	BankRange: number,
	RatePerThousandStuds: number,
	MaxRate: number,
	Texture: string,
	Colour: Color3,
	ScanInterval: number,
	BoatRange: number,
	BoatRise: number,
	BoatRoll: number,
	BoatPeriod: number,
}

local MistConfig: MistConfig = {
	-- Tags the script looks for
	BankTag = "NLO_MistBank", -- an invisible, anchored part; its size is the area that mist fills
	BoatTag = "NLO_MistBoat", -- a moored boat's visible model, without its collision parts

	-- Mist. Only the nearest banks run, so cost stays flat however many are placed.
	MaxBanks = 8,
	MaxBanksTouch = 4,
	BankRange = 260,
	RatePerThousandStuds = 1.6, -- particles per second for each 1,000 square studs
	MaxRate = 6,
	Texture = "rbxasset://textures/particles/smoke_main.dds",
	Colour = Color3.fromRGB(206, 222, 226),
	ScanInterval = 0.5,

	-- Moored boats
	BoatRange = 220,
	BoatRise = 0.14, -- studs
	BoatRoll = 1.4, -- degrees
	BoatPeriod = 4.2, -- seconds
}

return table.freeze(MistConfig)
