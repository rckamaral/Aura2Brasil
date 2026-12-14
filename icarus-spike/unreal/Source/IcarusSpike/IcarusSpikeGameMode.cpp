#include "IcarusSpikeGameMode.h"

#include "IcarusSpikeHUD.h"

AIcarusSpikeGameMode::AIcarusSpikeGameMode()
{
	HUDClass = AIcarusSpikeHUD::StaticClass();
	DefaultPawnClass = nullptr;
}
