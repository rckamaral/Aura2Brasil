#pragma once

#include "CoreMinimal.h"
#include "GameFramework/GameModeBase.h"
#include "IcarusSpikeGameMode.generated.h"

/** GameMode do spike: sem pawn, com o HUD que desenha a visualizacao ao vivo. */
UCLASS()
class AIcarusSpikeGameMode : public AGameModeBase
{
	GENERATED_BODY()

public:
	AIcarusSpikeGameMode();
};
