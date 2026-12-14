// Harness de console: compila o MESMO nucleo C++ (Source/IcarusSpike/Private/Core) fora do Unreal.
// NAO e o Unreal: serve para verificar a logica e comparar com o port C#.
#include "../Source/IcarusSpike/SpikeCore/IcarusSpikeCore.h"

#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>

static double ProcessMemBytes() {
    std::ifstream f("/proc/self/statm");
    long total = 0, resident = 0;
    if (!(f >> total >> resident)) return 0;
    return static_cast<double>(resident) * 4096.0;
}

int main(int argc, char** argv) {
    int seconds = 60, seeds = 3;
    std::string out = "results/harness_cpp.json";
    for (int i = 1; i < argc; ++i) {
        std::string a = argv[i];
        if (a == "--seconds" && i + 1 < argc) seconds = std::atoi(argv[++i]);
        else if (a == "--seeds" && i + 1 < argc) seeds = std::atoi(argv[++i]);
        else if (a == "--out" && i + 1 < argc) out = argv[++i];
        else { std::cerr << "uso: --seconds N --seeds N --out arquivo.json\n"; return 2; }
    }
    icarus::EnvInfo env;
    env.engine = "harness_cpp_NAO_E_UNREAL";
    env.so = "Linux (container de nuvem)";
    std::ifstream ci("/proc/cpuinfo");
    for (std::string l; std::getline(ci, l);)
        if (l.rfind("model name", 0) == 0) { env.cpu = l.substr(l.find(':') + 2); break; }
    env.versaoEngine = std::string("g++ ") + __VERSION__;
    env.camadaDeRede = "nenhuma (simulador em processo)";
    env.observacoes = "Execucao no harness C++ de console, NAO no Unreal: mede apenas a logica do nucleo.";
    icarus::FullResult r = icarus::RunAll(seconds, seeds, ProcessMemBytes,
                                          [](const std::string& m) { std::cerr << m << "\n"; });
    std::string json = icarus::ToJson(r, env);
    std::ofstream(out) << json;
    std::cout << json;
    bool ok = r.security.forged && r.security.dup && r.security.outOfOrder && r.security.lateOld;
    return ok ? 0 : 1;
}
