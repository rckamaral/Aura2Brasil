#pragma once

#include "CoreMinimal.h"

namespace IcarusSpikeRunner
{
	/** Caminho padrao do JSON: <Projeto>/Saved/IcarusSpike/unreal.json */
	FString DefaultOutPath();

	/** Roda o cenario completo (4 perfis x Seeds sementes) e grava o JSON. Bloqueia a thread chamadora. */
	bool RunAndSave(int32 Seconds, int32 Seeds, const FString& OutPath, FString& OutMessage);

	/** Le -IcarusSpikeOut=, -IcarusSpikeSeconds=, -IcarusSpikeSeeds=, roda e encerra o processo. */
	void RunFromCommandLine();
}
