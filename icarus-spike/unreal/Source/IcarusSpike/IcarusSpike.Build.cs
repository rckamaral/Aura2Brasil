// ICARUS P1 spike - modulo de jogo do Unreal. PROPOSTA / DESCARTAVEL.
using UnrealBuildTool;

public class IcarusSpike : ModuleRules
{
	public IcarusSpike(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PublicDependencyModuleNames.AddRange(new string[] { "Core", "CoreUObject", "Engine", "InputCore" });
	}
}
