#include "IcarusSpikeRunner.h"

#include "SpikeCore/IcarusSpikeCore.h"

#include "HAL/FileManager.h"
#include "HAL/PlatformMemory.h"
#include "HAL/PlatformMisc.h"
#include "Misc/CommandLine.h"
#include "Misc/EngineVersion.h"
#include "Misc/FileHelper.h"
#include "Misc/Parse.h"
#include "Misc/Paths.h"

namespace
{
	icarus::EnvInfo MakeEnv()
	{
		icarus::EnvInfo Env;
		Env.engine = "unreal";

		FString OsLabel, OsSub;
		FPlatformMisc::GetOSVersions(OsLabel, OsSub);
		Env.so = TCHAR_TO_UTF8(*(OsLabel + TEXT(" ") + OsSub));

		const FString Cpu = FString::Printf(TEXT("%s (%d nucleos logicos)"), *FPlatformMisc::GetCPUBrand(),
			FPlatformMisc::NumberOfCoresIncludingHyperthreads());
		Env.cpu = TCHAR_TO_UTF8(*Cpu);
		Env.gpu = TCHAR_TO_UTF8(*FPlatformMisc::GetPrimaryGPUBrand());
		Env.hasRam = true;
		Env.ramGb = static_cast<double>(FPlatformMemory::GetConstants().TotalPhysical) / (1024.0 * 1024.0 * 1024.0);

#if UE_BUILD_SHIPPING
		const TCHAR* Config = TEXT("Shipping");
#elif UE_BUILD_TEST
		const TCHAR* Config = TEXT("Test");
#elif UE_BUILD_DEVELOPMENT
		const TCHAR* Config = TEXT("Development");
#else
		const TCHAR* Config = TEXT("Debug");
#endif
#if WITH_EDITOR
		const TCHAR* Mode = TEXT("binario COM editor");
#else
		const TCHAR* Mode = TEXT("binario de jogo (sem editor)");
#endif
		const FString Version = FEngineVersion::Current().ToString();
		Env.versaoEngine = TCHAR_TO_UTF8(*FString::Printf(TEXT("Unreal %s / %s"), *Version, Config));
		Env.camadaDeRede = "nenhuma (simulador em processo; replicacao nativa do Unreal, Iris e outras bibliotecas NAO avaliadas)";
		const FString Obs = FString::Printf(TEXT("Unreal %s, configuracao %s, %s."), *Version, Config, Mode);
		Env.observacoes = TCHAR_TO_UTF8(*Obs);
		return Env;
	}
}

namespace IcarusSpikeRunner
{
	FString DefaultOutPath()
	{
		return FPaths::ConvertRelativePathToFull(FPaths::ProjectSavedDir() / TEXT("IcarusSpike") / TEXT("unreal.json"));
	}

	bool RunAndSave(int32 Seconds, int32 Seeds, const FString& OutPath, FString& OutMessage)
	{
		const icarus::MemProbe Probe = []() { return static_cast<double>(FPlatformMemory::GetStats().UsedPhysical); };
		const icarus::FullResult Result = icarus::RunAll(Seconds, Seeds, Probe, [](const std::string& Msg) {
			UE_LOG(LogTemp, Display, TEXT("[icarus-spike] %s"), UTF8_TO_TCHAR(Msg.c_str()));
		});
		const std::string Json = icarus::ToJson(Result, MakeEnv());
		const FString JsonText = UTF8_TO_TCHAR(Json.c_str());

		IFileManager::Get().MakeDirectory(*FPaths::GetPath(OutPath), true);
		if (!FFileHelper::SaveStringToFile(JsonText, *OutPath, FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM))
		{
			OutMessage = FString::Printf(TEXT("erro ao gravar %s"), *OutPath);
			return false;
		}
		OutMessage = FString::Printf(TEXT("pronto: %s"), *OutPath);
		return true;
	}

	void RunFromCommandLine()
	{
		FString OutPath;
		if (!FParse::Value(FCommandLine::Get(), TEXT("IcarusSpikeOut="), OutPath) || OutPath.IsEmpty())
		{
			OutPath = DefaultOutPath();
		}
		int32 Seconds = 60, Seeds = 3;
		FParse::Value(FCommandLine::Get(), TEXT("IcarusSpikeSeconds="), Seconds);
		FParse::Value(FCommandLine::Get(), TEXT("IcarusSpikeSeeds="), Seeds);

		FString Message;
		const bool bOk = RunAndSave(Seconds, Seeds, OutPath, Message);
		UE_LOG(LogTemp, Display, TEXT("[icarus-spike] %s"), *Message);
		FPlatformMisc::RequestExitWithStatus(false, bOk ? 0 : 1);
	}
}
