#include "IcarusSpikeHUD.h"

#include "Engine/Canvas.h"
#include "Engine/Engine.h"
#include "GameFramework/PlayerController.h"
#include "IcarusSpikeRunner.h"
#include "InputCoreTypes.h"

AIcarusSpikeHUD::AIcarusSpikeHUD()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AIcarusSpikeHUD::BeginPlay()
{
	Super::BeginPlay();
	Restart();
}

void AIcarusSpikeHUD::Restart()
{
	Sess = MakeUnique<icarus::Session>(icarus::Profiles()[ProfileIdx], Seed);
	Acc = 0.0;
}

bool AIcarusSpikeHUD::KeyPressedEdge(APlayerController* PC, const FKey& Key, int32 Slot)
{
	const bool bDown = PC->IsInputKeyDown(Key);
	const bool bEdge = bDown && !PrevKey[Slot];
	PrevKey[Slot] = bDown;
	return bEdge;
}

void AIcarusSpikeHUD::DrawHUD()
{
	Super::DrawHUD();
	if (!Sess.IsValid() || Canvas == nullptr)
	{
		return;
	}

	if (APlayerController* PC = GetOwningPlayerController())
	{
		const FKey ProfileKeys[4] = {EKeys::One, EKeys::Two, EKeys::Three, EKeys::Four};
		for (int32 i = 0; i < 4; ++i)
		{
			if (KeyPressedEdge(PC, ProfileKeys[i], i))
			{
				ProfileIdx = i;
				Restart();
			}
		}
		if (KeyPressedEdge(PC, EKeys::R, 4)) { ++Seed; Restart(); }
		if (KeyPressedEdge(PC, EKeys::P, 5)) { bPaused = !bPaused; }
		if (KeyPressedEdge(PC, EKeys::B, 6))
		{
			FString Msg;
			IcarusSpikeRunner::RunAndSave(60, 3, IcarusSpikeRunner::DefaultOutPath(), Msg);
			BenchMsg = Msg;
		}
	}

	if (!bPaused && GetWorld() != nullptr)
	{
		Acc += FMath::Min(static_cast<double>(GetWorld()->GetDeltaSeconds()), 0.1);
		int32 Guard = 0;
		while (Acc >= icarus::kDt && Guard++ < 8)
		{
			Sess->Step();
			Acc -= icarus::kDt;
		}
	}

	const icarus::Session& S = *Sess;
	const float Px = FMath::Max(8.0f, FMath::Min(static_cast<float>(Canvas->SizeY) - 40.0f, 700.0f) / 40.0f);
	const float OX = 20.0f, OY = 20.0f;
	auto Sx = [&](double X) { return OX + static_cast<float>(X) * Px; };
	auto Sy = [&](double Y) { return OY + static_cast<float>(icarus::kArena - Y) * Px; };

	DrawRect(FLinearColor(0.08f, 0.08f, 0.10f, 1.0f), OX, OY, 40.0f * Px, 40.0f * Px);

	// fumaca (esfera opaca): poligono de 32 lados
	{
		const float Cx = Sx(icarus::kSmokeX), Cy = Sy(icarus::kSmokeY), R = static_cast<float>(icarus::kSmokeR) * Px;
		for (int32 i = 0; i < 32; ++i)
		{
			const float A0 = 2.0f * PI * i / 32.0f, A1 = 2.0f * PI * (i + 1) / 32.0f;
			DrawLine(Cx + R * FMath::Cos(A0), Cy + R * FMath::Sin(A0), Cx + R * FMath::Cos(A1), Cy + R * FMath::Sin(A1),
				FLinearColor(0.7f, 0.7f, 0.7f, 1.0f), 3.0f);
		}
	}

	// servidor (verdade): quadrado cheio; time A vermelho, time B azul
	for (int32 i = 0; i < icarus::kPlayers; ++i)
	{
		const icarus::Vec2& P = S.srv[i].pos;
		const FLinearColor C = icarus::Team(i) == 0 ? FLinearColor(0.95f, 0.35f, 0.30f) : FLinearColor(0.30f, 0.55f, 0.95f);
		DrawRect(C, Sx(P.x) - 6.0f, Sy(P.y) - 6.0f, 12.0f, 12.0f);
	}

	auto Outline = [&](const icarus::Vec2& P, float Size, const FLinearColor& C) {
		const float X0 = Sx(P.x) - Size * 0.5f, Y0 = Sy(P.y) - Size * 0.5f, X1 = X0 + Size, Y1 = Y0 + Size;
		DrawLine(X0, Y0, X1, Y0, C, 2.0f);
		DrawLine(X1, Y0, X1, Y1, C, 2.0f);
		DrawLine(X1, Y1, X0, Y1, C, 2.0f);
		DrawLine(X0, Y1, X0, Y0, C, 2.0f);
	};
	// o que o cliente 0 recebeu dos inimigos (some atras da fumaca) e a posicao PREVISTA do cliente 0
	for (const icarus::Vec2& E : S.cli[0].enemyPos)
	{
		Outline(E, 18.0f, FLinearColor(0.85f, 0.85f, 0.85f, 1.0f));
	}
	Outline(S.cli[0].pos, 22.0f, FLinearColor(0.30f, 1.0f, 0.40f, 1.0f));

	// painel de texto
	UFont* Font = GEngine->GetSmallFont();
	float Tx = OX + 40.0f * Px + 24.0f, Ty = OY;
	auto Line = [&](const FString& Text) {
		DrawText(Text, FLinearColor::White, Tx, Ty, Font, 1.0f);
		Ty += 18.0f;
	};
	const icarus::NetProfile& Pf = S.profile;
	Line(TEXT("ICARUS - spike de rede (vista ao vivo, Unreal)"));
	Line(FString::Printf(TEXT("Perfil: %hs   RTT %.0f ms, jitter %.0f ms, perda %.0f%%%s"), Pf.name, Pf.rttMs, Pf.jitterMs,
		Pf.loss * 100.0, bPaused ? TEXT("   [PAUSADO]") : TEXT("")));
	Line(TEXT("Teclas: 1-4 perfil | R nova semente | P pausa | B benchmark"));
	Line(TEXT("Quadrado = posicao real no servidor (vermelho A, azul B)"));
	Line(TEXT("Contorno verde = posicao PREVISTA do cliente 0"));
	Line(TEXT("Contorno cinza = inimigos que o cliente 0 recebeu"));
	Ty += 8.0f;
	const double Valid = FMath::Max(1, S.shots.valid);
	const double VisTotal = FMath::Max<int64>(1, S.visTotal);
	int32 Starved = 0, Dropped = 0;
	for (const icarus::ServerPlayer& P : S.srv) { Starved += P.starved; Dropped += P.dropped; }
	Line(FString::Printf(TEXT("Tick %d   ultima correcao do cliente 0: %.1f cm"), S.now, S.cli[0].lastCorrection * 100.0));
	Line(FString::Printf(TEXT("Tiros validos %d de %d   (limite de rewind: %d)"), S.shots.valid, S.shots.total, S.shots.clamped));
	Line(FString::Printf(TEXT("Acerto COM rewind: %.1f%%   SEM rewind: %.1f%%"), 100.0 * S.shots.lc / Valid, 100.0 * S.shots.noLc / Valid));
	Line(FString::Printf(TEXT("Posicoes inimigas retidas pela fumaca: %.1f%%"), 100.0 * (1.0 - static_cast<double>(S.visSent) / VisTotal)));
	Line(FString::Printf(TEXT("Ticks sem comando: %d   descartes de fila: %d"), Starved, Dropped));
	Line(FString::Printf(TEXT("CPU da logica do servidor (media): %.1f us/tick"), S.ticksRun > 0 ? S.serverUsSum / S.ticksRun : 0.0));
	Ty += 8.0f;
	Line(BenchMsg.IsEmpty() ? FString::Printf(TEXT("Benchmark (B): grava em %s"), *IcarusSpikeRunner::DefaultOutPath()) : BenchMsg);
}
