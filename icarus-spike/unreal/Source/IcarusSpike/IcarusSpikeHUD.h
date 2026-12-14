#pragma once

#include "CoreMinimal.h"
#include "GameFramework/HUD.h"
#include "SpikeCore/IcarusSpikeCore.h"
#include "IcarusSpikeHUD.generated.h"

/**
 * Visualizacao ao vivo (vista de cima) do spike. Teclas: 1-4 perfil de rede, R reinicia com outra semente,
 * P pausa, B roda o benchmark completo e grava o JSON.
 */
UCLASS()
class AIcarusSpikeHUD : public AHUD
{
	GENERATED_BODY()

public:
	AIcarusSpikeHUD();
	virtual void DrawHUD() override;

protected:
	virtual void BeginPlay() override;

private:
	void Restart();
	bool KeyPressedEdge(APlayerController* PC, const FKey& Key, int32 Slot);

	TUniquePtr<icarus::Session> Sess;
	int32 ProfileIdx = 2;
	int32 Seed = 1;
	double Acc = 0.0;
	bool bPaused = false;
	bool PrevKey[8] = {false, false, false, false, false, false, false, false};
	FString BenchMsg;
};
