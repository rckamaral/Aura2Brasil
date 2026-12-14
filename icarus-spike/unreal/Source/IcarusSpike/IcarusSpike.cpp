// Modulo primario do jogo. Se o executavel receber -IcarusSpikeRun, roda o benchmark apos a engine
// inicializar, grava o JSON e encerra. Sem a flag, nao faz nada (use o GameMode IcarusSpikeGameMode no Play).
#include "IcarusSpike.h"

#include "IcarusSpikeRunner.h"
#include "Misc/CommandLine.h"
#include "Misc/CoreDelegates.h"
#include "Misc/Parse.h"
#include "Modules/ModuleManager.h"

class FIcarusSpikeModule : public FDefaultGameModuleImpl
{
public:
	virtual void StartupModule() override
	{
		if (FParse::Param(FCommandLine::Get(), TEXT("IcarusSpikeRun")))
		{
			FCoreDelegates::OnPostEngineInit.AddLambda([]() { IcarusSpikeRunner::RunFromCommandLine(); });
		}
	}
};

IMPLEMENT_PRIMARY_GAME_MODULE(FIcarusSpikeModule, IcarusSpike, "IcarusSpike");
