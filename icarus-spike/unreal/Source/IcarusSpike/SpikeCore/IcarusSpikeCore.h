// ICARUS P1 spike - nucleo de simulacao em C++ (sem dependencia do Unreal). Header-only, C++17.
// ESTADO: PROPOSTA / DESCARTAVEL. Porta fiel de icarus-spike/unity/Assets/IcarusSpike/Core (C#).
// Todos os parametros sao valores de TESTE (RUNBOOK.md secao 1), nao decisoes de design.
#pragma once

#if defined(_MSC_VER)
#pragma warning(push)
#pragma warning(disable : 4456 4457 4458 4459 4244 4267 4100 4189 4505 4702 4996)
#endif

#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <functional>
#include <string>
#include <vector>

namespace icarus {

constexpr int kTickHz = 60;
constexpr double kDt = 1.0 / kTickHz;
constexpr double kSpeed = 5.0;
constexpr double kArena = 40.0;
constexpr int kPlayers = 10;
constexpr int kInterpTicks = 6;
constexpr int kMaxRewindTicks = 12;
constexpr double kHitRadius = 0.4;
constexpr double kOriginTol = 0.5;
constexpr int kGraceTicks = 9;
constexpr int kQueueCap = 5;
constexpr double kSmokeX = 20.0, kSmokeY = 20.0, kSmokeR = 3.0;
constexpr int kFireEvery = 90;
constexpr int kRedundancy = 3;
constexpr int kHistLen = 600;
constexpr int kSeqRing = 256;
constexpr double kPi = 3.14159265358979323846;

struct Vec2 {
    double x = 0, y = 0;
    Vec2() = default;
    Vec2(double ax, double ay) : x(ax), y(ay) {}
};
inline double Dist(const Vec2& a, const Vec2& b) {
    double dx = a.x - b.x, dy = a.y - b.y;
    return std::sqrt(dx * dx + dy * dy);
}

struct NetProfile {
    const char* name;
    double rttMs, jitterMs, loss, dupProb;
};
inline const NetProfile* Profiles() {
    static const NetProfile p[4] = {
        {"ideal", 0, 0, 0.0, 0.0},
        {"bom_50ms", 50, 5, 0.0, 0.0},
        {"medio_100ms", 100, 20, 0.01, 0.0},
        {"ruim_150ms", 150, 30, 0.03, 0.0},
    };
    return p;
}
constexpr int kProfileCount = 4;

inline double Clamp(double v, double lo, double hi) { return v < lo ? lo : (v > hi ? hi : v); }
inline Vec2 StepPos(const Vec2& pos, const Vec2& mv) {
    return Vec2(Clamp(pos.x + mv.x * kSpeed * kDt, 0, kArena), Clamp(pos.y + mv.y * kSpeed * kDt, 0, kArena));
}
// O servidor nunca confia na magnitude enviada. NaN/Infinito viram (0,0) (igual ao port C#).
inline Vec2 Sanitize(const Vec2& mv) {
    if (!std::isfinite(mv.x) || !std::isfinite(mv.y)) return Vec2(0, 0);
    double m = std::sqrt(mv.x * mv.x + mv.y * mv.y);
    return m <= 1.0 ? mv : Vec2(mv.x / m, mv.y / m);
}
inline bool SegHitsCircle(const Vec2& a, const Vec2& b, const Vec2& c, double r) {
    double dx = b.x - a.x, dy = b.y - a.y;
    double l2 = dx * dx + dy * dy;
    double t = l2 == 0 ? 0 : Clamp(((c.x - a.x) * dx + (c.y - a.y) * dy) / l2, 0, 1);
    double px = a.x + t * dx - c.x, py = a.y + t * dy - c.y;
    return std::sqrt(px * px + py * py) <= r;
}
inline double Percentile(const std::vector<double>& sorted, double q) {
    if (sorted.empty()) return 0.0;
    size_t i = static_cast<size_t>(q * static_cast<double>(sorted.size()));
    return sorted[std::min(sorted.size() - 1, i)];
}

// SplitMix64 proprio: mesma sequencia que o port C# para a mesma semente.
class Rng {
public:
    explicit Rng(int seed = 0) {
        s_ = static_cast<uint64_t>(static_cast<uint32_t>(seed)) * 0x9E3779B97F4A7C15ULL + 0x1234567ULL;
        NextU64();
    }
    uint64_t NextU64() {
        s_ += 0x9E3779B97F4A7C15ULL;
        uint64_t z = s_;
        z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
        z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
        return z ^ (z >> 31);
    }
    double NextDouble() { return static_cast<double>(NextU64() >> 11) * (1.0 / 9007199254740992.0); }
    double Uniform(double a, double b) { return a + (b - a) * NextDouble(); }
    int NextInt(int minIncl, int maxIncl) { return minIncl + static_cast<int>(NextDouble() * (maxIncl - minIncl + 1)); }
    double Gauss(double mu, double sigma) {
        if (sigma == 0) return mu;
        if (haveSpare_) { haveSpare_ = false; return mu + sigma * spare_; }
        double u1 = NextDouble();
        if (u1 < 1e-300) u1 = 1e-300;
        double u2 = NextDouble();
        double r = std::sqrt(-2.0 * std::log(u1));
        spare_ = r * std::sin(2 * kPi * u2);
        haveSpare_ = true;
        return mu + sigma * r * std::cos(2 * kPi * u2);
    }
private:
    uint64_t s_ = 0;
    bool haveSpare_ = false;
    double spare_ = 0;
};

// Simulador de rede em processo: latencia, jitter, perda, duplicacao opcional e reordenacao (do jitter).
template <typename T>
class Link {
public:
    Link(Rng* rng, const NetProfile& p) : rng_(rng), rtt_(p.rttMs), jit_(p.jitterMs), loss_(p.loss), dup_(p.dupProb) {}
    void Send(int now, const T& payload) {
        if (rng_->NextDouble() < loss_) return;
        Enqueue(now, payload);
        if (dup_ > 0 && rng_->NextDouble() < dup_) Enqueue(now, payload);
    }
    void Recv(int now, std::vector<T>& into) {
        size_t k = 0;
        while (k < q_.size() && q_[k].due <= now) { into.push_back(q_[k].payload); ++k; }
        if (k > 0) q_.erase(q_.begin(), q_.begin() + static_cast<std::ptrdiff_t>(k));
    }
private:
    struct Item { int due; T payload; };
    void Enqueue(int now, const T& payload) {
        double d = std::max(0.0, (rtt_ / 2 + rng_->Gauss(0, jit_)) / 1000.0 / kDt);
        int due = now + static_cast<int>(std::nearbyint(d));   // arredonda para par, como Math.Round do C#
        size_t idx = q_.size();
        while (idx > 0 && q_[idx - 1].due > due) --idx;
        q_.insert(q_.begin() + static_cast<std::ptrdiff_t>(idx), Item{due, payload});
    }
    Rng* rng_;
    double rtt_, jit_, loss_, dup_;
    std::vector<Item> q_;
};

struct Cmd {
    int seq = 0;
    Vec2 mv;
    Cmd() = default;
    Cmd(int s, Vec2 m) : seq(s), mv(m) {}
};
struct FireReq {
    int at = 0, seq = 0, view = 0, tgt = 0;
    Vec2 origin, aim;
};
struct UpMsg {
    std::vector<Cmd> cmds;
    bool isFire = false;
    FireReq fire;
};
struct Snapshot {
    int tick = 0, ack = 0;
    Vec2 pos;
    std::vector<int> enemyIds;
    std::vector<Vec2> enemyPos;
    int bytes = 0;
};

struct ServerPlayer {
    Vec2 pos;
    int lastApplied = 0, dups = 0, starved = 0, dropped = 0;
    std::vector<FireReq> fires;

    explicit ServerPlayer(Vec2 p) : pos(p) {
        std::fill(histTick_, histTick_ + kHistLen, -1);
        std::fill(pbsSeq_, pbsSeq_ + kSeqRing, -1);
    }
    void Ingest(const std::vector<Cmd>& cmds) {
        for (const Cmd& m : cmds) {
            if (m.seq <= lastApplied || InQueue(m.seq)) { ++dups; continue; }
            size_t idx = queue_.size();
            while (idx > 0 && queue_[idx - 1].seq > m.seq) --idx;
            queue_.insert(queue_.begin() + static_cast<std::ptrdiff_t>(idx), m);
        }
        while (queue_.size() > static_cast<size_t>(kQueueCap)) { queue_.erase(queue_.begin()); ++dropped; }
    }
    void Advance() {
        if (!queue_.empty()) {
            Cmd m = queue_.front();
            queue_.erase(queue_.begin());
            lastMove_ = Sanitize(m.mv);
            lastApplied = m.seq;
        } else {
            ++starved;
        }
        pos = StepPos(pos, lastMove_);
        int r = lastApplied % kSeqRing;
        pbsSeq_[r] = lastApplied;
        pbsPos_[r] = pos;
    }
    void RecordHistory(int now) {
        int r = now % kHistLen;
        histTick_[r] = now;
        histPos_[r] = pos;
    }
    bool TryGetHist(int tick, Vec2& out) const {
        if (tick >= 0) {
            int r = tick % kHistLen;
            if (histTick_[r] == tick) { out = histPos_[r]; return true; }
        }
        return false;
    }
    bool TryGetPosBySeq(int seq, Vec2& out) const {
        for (int k = seq; k > seq - 6; --k) {
            if (k < 0 || k < lastApplied - 120) continue;
            int r = k % kSeqRing;
            if (pbsSeq_[r] == k) { out = pbsPos_[r]; return true; }
        }
        return false;
    }
private:
    bool InQueue(int seq) const {
        for (const Cmd& c : queue_) if (c.seq == seq) return true;
        return false;
    }
    std::vector<Cmd> queue_;
    Vec2 lastMove_;
    int histTick_[kHistLen];
    Vec2 histPos_[kHistLen];
    int pbsSeq_[kSeqRing];
    Vec2 pbsPos_[kSeqRing];
};

struct ClientPlayer {
    Vec2 pos;
    int seq = 0, lastSnap = -1;
    double lastCorrection = 0;
    std::vector<double> corr;
    std::vector<int> enemyIds;
    std::vector<Vec2> enemyPos;

    ClientPlayer(Rng rng, Vec2 p) : pos(p), rng_(rng) {}

    std::vector<Cmd> TickInput(int now) {
        if (now % 30 == 0) {
            double a = rng_.Uniform(0, 6.283);
            mv_ = rng_.NextDouble() < 0.85 ? Vec2(std::cos(a), std::sin(a)) : Vec2(0, 0);
        }
        ++seq;
        Cmd c(seq, mv_);
        pending_.push_back(c);
        pos = StepPos(pos, mv_);                       // previsao local
        sent_.push_back(c);
        if (sent_.size() > static_cast<size_t>(kRedundancy)) sent_.erase(sent_.begin());
        return sent_;
    }
    void OnSnapshot(const Snapshot& s) {
        if (s.tick <= lastSnap) return;                // snapshot atrasado/duplicado
        lastSnap = s.tick;
        enemyIds = s.enemyIds;
        enemyPos = s.enemyPos;
        Vec2 before = pos;
        size_t keep = 0;
        for (size_t i = 0; i < pending_.size(); ++i) if (pending_[i].seq > s.ack) pending_[keep++] = pending_[i];
        pending_.resize(keep);
        Vec2 p = s.pos;
        for (const Cmd& c : pending_) p = StepPos(p, c.mv);   // reconciliacao: replay
        pos = p;
        lastCorrection = Dist(before, p);
        corr.push_back(lastCorrection);
    }
private:
    Rng rng_;
    std::vector<Cmd> pending_;
    std::vector<Cmd> sent_;
    Vec2 mv_;
};

struct ShotStats { int total = 0, originRej = 0, noRef = 0, lc = 0, noLc = 0, clamped = 0, valid = 0; };

inline int Team(int i) { return i < kPlayers / 2 ? 0 : 1; }

class Session {
public:
    const NetProfile profile;
    std::vector<ServerPlayer> srv;
    std::vector<ClientPlayer> cli;
    ShotStats shots;
    int now = 0;
    long long visSent = 0, visTotal = 0, snapBytesSum = 0;
    int snapCount = 0, ticksRun = 0;
    double serverUsSum = 0, serverUsMax = 0;

    Session(const NetProfile& p, int seed) : profile(p), rng_(seed) {
        const int n = kPlayers;
        for (int i = 0; i < n; ++i) {
            double px = rng_.Uniform(2, 38);
            double py = rng_.Uniform(2, 38);
            srv.emplace_back(Vec2(px, py));
            cli.emplace_back(Rng(seed * 100 + i), Vec2(px, py));
        }
        for (int i = 0; i < n; ++i) up_.emplace_back(&rng_, p);
        for (int i = 0; i < n; ++i) down_.emplace_back(&rng_, p);
        lastSeen_.assign(static_cast<size_t>(n * n), -999);
    }
    Session(const Session&) = delete;
    Session& operator=(const Session&) = delete;

    void Step() {
        using Clock = std::chrono::steady_clock;
        const int n = kPlayers;
        const int t = now;
        const Vec2 smoke(kSmokeX, kSmokeY);

        // 1) clientes: entrada, previsao, envio de comandos e de tiros
        for (int i = 0; i < n; ++i) {
            ClientPlayer& c = cli[static_cast<size_t>(i)];
            UpMsg m;
            m.cmds = c.TickInput(t);
            up_[static_cast<size_t>(i)].Send(t, m);
            if (t % kFireEvery == (i * 7) % kFireEvery && c.lastSnap >= 0 && t > 120) {
                int tgt;
                do { tgt = rng_.NextInt(0, n - 1); } while (Team(tgt) == Team(i));
                int view = c.lastSnap - kInterpTicks;
                Vec2 aim;
                if (srv[static_cast<size_t>(tgt)].TryGetHist(view, aim)) {
                    UpMsg f;
                    f.isFire = true;
                    f.fire.seq = c.seq; f.fire.view = view; f.fire.origin = c.pos; f.fire.aim = aim; f.fire.tgt = tgt;
                    up_[static_cast<size_t>(i)].Send(t, f);
                }
            }
        }

        // 2) servidor: ingere comandos, avanca, processa tiros com rebobinamento
        auto t0 = Clock::now();
        for (int i = 0; i < n; ++i) {
            ServerPlayer& s = srv[static_cast<size_t>(i)];
            tmpUp_.clear();
            up_[static_cast<size_t>(i)].Recv(t, tmpUp_);
            for (const UpMsg& m : tmpUp_) {
                if (!m.isFire) s.Ingest(m.cmds);
                else { FireReq f = m.fire; f.at = t; s.fires.push_back(f); }
            }
            s.Advance();
            s.RecordHistory(t);

            keep_.clear();
            for (const FireReq& f : s.fires) {
                if (s.lastApplied < f.seq && t - f.at < 30) { keep_.push_back(f); continue; }
                ++shots.total;
                Vec2 refPos;
                if (!s.TryGetPosBySeq(f.seq, refPos)) { ++shots.noRef; continue; }
                if (Dist(refPos, f.origin) > kOriginTol) { ++shots.originRej; continue; }
                ++shots.valid;
                ServerPlayer& tg = srv[static_cast<size_t>(f.tgt)];
                int v = std::max(f.view, t - kMaxRewindTicks);
                if (v != f.view) ++shots.clamped;
                Vec2 tpLc;
                if (!tg.TryGetHist(v, tpLc)) tpLc = tg.pos;
                Vec2 tpNow = tg.pos;
                Vec2 far(f.origin.x + (f.aim.x - f.origin.x) * 100, f.origin.y + (f.aim.y - f.origin.y) * 100);
                if (SegHitsCircle(f.origin, far, tpLc, kHitRadius)) ++shots.lc;
                if (SegHitsCircle(f.origin, far, tpNow, kHitRadius)) ++shots.noLc;
            }
            s.fires = keep_;
        }
        auto t1 = Clock::now();

        // 3) servidor: filtro de visibilidade (fumaca) e envio de snapshots
        double visUs = 0;
        for (int i = 0; i < n; ++i) {
            ServerPlayer& s = srv[static_cast<size_t>(i)];
            auto a = Clock::now();
            Snapshot snap;
            for (int j = 0; j < n; ++j) {
                if (Team(j) == Team(i)) continue;
                ++visTotal;
                bool blocked = SegHitsCircle(s.pos, srv[static_cast<size_t>(j)].pos, smoke, kSmokeR);
                int& seen = lastSeen_[static_cast<size_t>(i * n + j)];
                if (!blocked) seen = t;
                if (!blocked || t - seen <= kGraceTicks) {
                    snap.enemyIds.push_back(j);
                    snap.enemyPos.push_back(srv[static_cast<size_t>(j)].pos);
                    ++visSent;
                }
            }
            visUs += std::chrono::duration<double, std::micro>(Clock::now() - a).count();
            snap.bytes = 16 + 14 * (1 + static_cast<int>(snap.enemyIds.size()));
            snapBytesSum += snap.bytes;
            ++snapCount;
            snap.tick = t; snap.ack = s.lastApplied; snap.pos = s.pos;
            down_[static_cast<size_t>(i)].Send(t, snap);
        }
        double us = std::chrono::duration<double, std::micro>(t1 - t0).count() + visUs;
        serverUsSum += us;
        if (us > serverUsMax) serverUsMax = us;
        ++ticksRun;

        // 4) clientes recebem snapshots
        for (int i = 0; i < n; ++i) {
            tmpDown_.clear();
            down_[static_cast<size_t>(i)].Recv(t, tmpDown_);
            for (const Snapshot& s : tmpDown_) cli[static_cast<size_t>(i)].OnSnapshot(s);
        }
        ++now;
    }

private:
    Rng rng_;
    std::vector<Link<UpMsg>> up_;
    std::vector<Link<Snapshot>> down_;
    std::vector<int> lastSeen_;
    std::vector<UpMsg> tmpUp_;
    std::vector<Snapshot> tmpDown_;
    std::vector<FireReq> keep_;
};

// ---------------- cenario completo + JSON ----------------

struct EnvInfo {
    std::string engine = "desconhecido", so, cpu, gpu, versaoEngine, camadaDeRede, observacoes;
    bool hasRam = false;
    double ramGb = 0;
};

struct RunResult {
    std::string profile;
    double corrMean = 0, corrP95 = 0, corrMax = 0, corrOver10Pct = 0;
    double dups = 0, starved = 0, dropped = 0, withheldPct = 0, snapBytesMean = 0, kbps = 0;
    double shotsTotal = 0, shotsValid = 0, originRej = 0, noRef = 0, clamped = 0, hitLcPct = 0, hitNoLcPct = 0;
    double tickUsMean = 0, tickUsMax = 0, memMb = -1;     // memMb < 0 = nao medido
};

struct BarrierResult { int cases = 0, disNo = 0, disYes = 0; };
struct SecurityResult { bool forged = false, dup = false, outOfOrder = false, lateOld = false; };
struct FullResult {
    int seconds = 0, seeds = 0;
    std::vector<RunResult> profiles;
    BarrierResult barrier;
    SecurityResult security;
    double totalWallSeconds = 0;
};

using MemProbe = std::function<double()>;       // bytes de memoria do processo; pode ser vazio

inline RunResult RunOne(const NetProfile& prof, int seed, int seconds, const MemProbe& mem) {
    double mem0 = mem ? mem() : 0;
    Session s(prof, seed);
    int ticks = seconds * kTickHz;
    for (int k = 0; k < ticks; ++k) s.Step();
    double mem1 = mem ? mem() : 0;

    std::vector<double> all;
    for (const ClientPlayer& c : s.cli)
        for (size_t k = 60; k < c.corr.size(); ++k) all.push_back(c.corr[k]);   // ignora os 60 primeiros snapshots
    std::sort(all.begin(), all.end());
    double sum = 0, mx = 0;
    int over = 0;
    for (double v : all) { sum += v; if (v > mx) mx = v; if (v > 0.10) ++over; }
    int dups = 0, starved = 0, dropped = 0;
    for (const ServerPlayer& p : s.srv) { dups += p.dups; starved += p.starved; dropped += p.dropped; }
    double valid = std::max(1, s.shots.valid);
    double snapMean = s.snapCount > 0 ? static_cast<double>(s.snapBytesSum) / s.snapCount : 0;

    RunResult r;
    r.profile = prof.name;
    r.corrMean = all.empty() ? 0 : sum / static_cast<double>(all.size());
    r.corrP95 = Percentile(all, 0.95);
    r.corrMax = mx;
    r.corrOver10Pct = all.empty() ? 0 : 100.0 * over / static_cast<double>(all.size());
    r.dups = dups; r.starved = starved; r.dropped = dropped;
    r.withheldPct = s.visTotal > 0 ? 100.0 * (1 - static_cast<double>(s.visSent) / static_cast<double>(s.visTotal)) : 0;
    r.snapBytesMean = snapMean;
    r.kbps = snapMean * kTickHz * 8 / 1000.0;
    r.shotsTotal = s.shots.total; r.shotsValid = s.shots.valid; r.originRej = s.shots.originRej;
    r.noRef = s.shots.noRef; r.clamped = s.shots.clamped;
    r.hitLcPct = 100.0 * s.shots.lc / valid;
    r.hitNoLcPct = 100.0 * s.shots.noLc / valid;
    r.tickUsMean = s.ticksRun > 0 ? s.serverUsSum / s.ticksRun : 0;
    r.tickUsMax = s.serverUsMax;
    r.memMb = mem ? std::max(0.0, mem1 - mem0) / (1024.0 * 1024.0) : -1;
    return r;
}

inline RunResult MeanOf(const std::string& name, const std::vector<RunResult>& r) {
    RunResult m;
    m.profile = name;
    double n = static_cast<double>(r.size());
    for (const RunResult& x : r) {
        m.corrMean += x.corrMean / n; m.corrP95 += x.corrP95 / n; m.corrOver10Pct += x.corrOver10Pct / n;
        if (x.corrMax > m.corrMax) m.corrMax = x.corrMax;
        m.dups += x.dups / n; m.starved += x.starved / n; m.dropped += x.dropped / n;
        m.withheldPct += x.withheldPct / n; m.snapBytesMean += x.snapBytesMean / n; m.kbps += x.kbps / n;
        m.shotsTotal += x.shotsTotal / n; m.shotsValid += x.shotsValid / n; m.originRej += x.originRej / n;
        m.noRef += x.noRef / n; m.clamped += x.clamped / n; m.hitLcPct += x.hitLcPct / n; m.hitNoLcPct += x.hitNoLcPct / n;
        m.tickUsMean += x.tickUsMean / n;
        if (x.tickUsMax > m.tickUsMax) m.tickUsMax = x.tickUsMax;
        if (x.memMb > m.memMb) m.memMb = x.memMb;
    }
    return m;
}

inline BarrierResult BarrierTest(int seed = 7, int n = 2000) {
    Rng rng(seed);
    const int T = 500;
    int no = 0, yes = 0;
    for (int i = 0; i < n; ++i) {
        int nowT = T + rng.NextInt(-3, 20);
        int view = nowT - rng.NextInt(1, 20);
        bool expected = view < T;
        bool current = nowT < T;
        bool rewound = std::max(view, nowT - kMaxRewindTicks) < T;
        if (expected != current) ++no;
        if (expected != rewound) ++yes;
    }
    BarrierResult b;
    b.cases = n; b.disNo = no; b.disYes = yes;
    return b;
}

inline SecurityResult SecurityTests() {
    SecurityResult r;
    ServerPlayer c(Vec2(10, 10));
    c.Ingest({Cmd(1, Vec2(10, 0))});
    c.Advance();
    r.forged = std::fabs(c.pos.x - 10.0) <= kSpeed * kDt + 1e-9;
    ServerPlayer d(Vec2(10, 10));
    d.Ingest({Cmd(1, Vec2(1, 0))});
    d.Ingest({Cmd(1, Vec2(1, 0))});
    d.Advance(); d.Advance();
    r.dup = d.dups == 1;
    ServerPlayer e(Vec2(10, 10));
    e.Ingest({Cmd(3, Vec2(0, 1)), Cmd(2, Vec2(1, 0))});
    e.Advance();
    r.outOfOrder = e.lastApplied == 2;
    ServerPlayer f(Vec2(10, 10));
    f.Ingest({Cmd(5, Vec2(1, 0))});
    f.Advance();
    f.Ingest({Cmd(4, Vec2(1, 0))});
    r.lateOld = f.dups == 1;
    return r;
}

inline FullResult RunAll(int seconds, int seeds, const MemProbe& mem, const std::function<void(const std::string&)>& progress = nullptr, bool warmup = true) {
    auto w0 = std::chrono::steady_clock::now();
    if (warmup) RunOne(Profiles()[2], 999, 3, MemProbe());     // aquece caches (nao entra nos resultados)
    FullResult fr;
    fr.seconds = seconds;
    fr.seeds = seeds;
    for (int pi = 0; pi < kProfileCount; ++pi) {
        const NetProfile& p = Profiles()[pi];
        std::vector<RunResult> runs;
        for (int sd = 1; sd <= seeds; ++sd) {
            if (progress) progress(std::string(p.name) + " semente " + std::to_string(sd) + "/" + std::to_string(seeds));
            runs.push_back(RunOne(p, sd, seconds, mem));
        }
        fr.profiles.push_back(MeanOf(p.name, runs));
    }
    fr.barrier = BarrierTest();
    fr.security = SecurityTests();
    fr.totalWallSeconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - w0).count();
    return fr;
}

// ---------------- JSON (formato de results_template.json) ----------------
inline std::string JNum(double v) {
    if (!std::isfinite(v)) return "null";
    char b[64];
    std::snprintf(b, sizeof b, "%.17g", v);
    return b;
}
inline std::string JStr(const std::string& v) {
    std::string o = "\"";
    for (unsigned char ch : v) {
        switch (ch) {
            case '"': o += "\\\""; break;
            case '\\': o += "\\\\"; break;
            case '\n': o += "\\n"; break;
            case '\r': o += "\\r"; break;
            case '\t': o += "\\t"; break;
            default:
                if (ch < 0x20) { char b[8]; std::snprintf(b, sizeof b, "\\u%04x", ch); o += b; }
                else o += static_cast<char>(ch);
        }
    }
    return o + "\"";
}
inline std::string JStrOrNull(const std::string& v) { return v.empty() ? "null" : JStr(v); }

inline std::string ToJson(const FullResult& fr, const EnvInfo& env) {
    const double budgetUs = kDt * 1e6;
    const double dNo = 100.0 * fr.barrier.disNo / fr.barrier.cases;
    const double dYes = 100.0 * fr.barrier.disYes / fr.barrier.cases;
    std::string b = "{\n";
    b += "  \"engine\": " + JStr(env.engine) + ",\n";
    b += "  \"ambiente\": {\"so\": " + JStrOrNull(env.so) + ", \"cpu\": " + JStrOrNull(env.cpu) +
         ", \"ram_gb\": " + (env.hasRam ? JNum(env.ramGb) : std::string("null")) + ", \"gpu\": " + JStrOrNull(env.gpu) +
         ", \"versao_engine\": " + JStrOrNull(env.versaoEngine) + ", \"camada_de_rede\": " + JStrOrNull(env.camadaDeRede) +
         ", \"licenca_verificada_em\": null, \"licenca_resumo\": null},\n";
    b += "  \"tick_hz_servidor\": " + std::to_string(kTickHz) + ",\n";
    b += "  \"perfis\": {\n";
    for (size_t i = 0; i < fr.profiles.size(); ++i) {
        const RunResult& r = fr.profiles[i];
        b += "    " + JStr(r.profile) + ": {";
        b += "\"corr_media_m\": " + JNum(r.corrMean);
        b += ", \"corr_p95_m\": " + JNum(r.corrP95);
        b += ", \"corr_max_m\": " + JNum(r.corrMax);
        b += ", \"corr_acima_10cm_pct\": " + JNum(r.corrOver10Pct);
        b += ", \"ticks_sem_comando\": " + JNum(r.starved);
        b += ", \"descartes_fila\": " + JNum(r.dropped);
        b += ", \"acerto_com_rewind_pct\": " + JNum(r.hitLcPct);
        b += ", \"acerto_sem_rewind_pct\": " + JNum(r.hitNoLcPct);
        b += ", \"tiros_limite_rewind\": " + JNum(r.clamped);
        b += ", \"desacordo_barreira_sem_rewind_pct\": " + JNum(dNo);
        b += ", \"desacordo_barreira_com_rewind_pct\": " + JNum(dYes);
        b += ", \"posicoes_retidas_pct\": " + JNum(r.withheldPct);
        b += ", \"banda_kbps_cliente\": " + JNum(r.kbps);
        b += ", \"cpu_servidor_nucleos_medio\": " + JNum(r.tickUsMean / budgetUs);
        b += ", \"cpu_servidor_nucleos_pico\": " + JNum(r.tickUsMax / budgetUs);
        b += ", \"memoria_servidor_mb\": " + (r.memMb < 0 ? std::string("null") : JNum(r.memMb));
        b += i + 1 < fr.profiles.size() ? "},\n" : "}\n";
    }
    b += "  },\n";
    auto tf = [](bool v) { return v ? "true" : "false"; };
    b += std::string("  \"seguranca\": {\"magnitude_forjada_limitada\": ") + tf(fr.security.forged) +
         ", \"duplicata_descartada\": " + tf(fr.security.dup) +
         ", \"fora_de_ordem_por_sequencia\": " + tf(fr.security.outOfOrder) +
         ", \"antigo_descartado\": " + tf(fr.security.lateOld) + "},\n";
    b += "  \"esforco\": {\"horas_total\": null, \"horas_por_etapa\": {\"servidor_headless\": null, \"movimento_previsao\": null, \"hitscan_rewind\": null, \"fumaca_visibilidade\": null, \"simulador_rede\": null}, \"dificuldade_estender_para_dash\": null, \"tempo_iteracao_s\": null},\n";
    b += "  \"build\": {\"tamanho_servidor_mb\": null, \"tamanho_cliente_mb\": null, \"compilacao_incremental_s\": null},\n";
    std::string obs = env.observacoes + " | " + std::to_string(fr.seconds) + " s x " + std::to_string(fr.seeds) +
        " sementes por perfil; duracao real da execucao: " + JNum(fr.totalWallSeconds) + " s." +
        " | cpu_servidor_*: tempo de CPU da LOGICA do servidor (thread unica, em processo, sem sockets e sem overhead da engine) dividido pelo orcamento do tick (" + JNum(budgetUs) + " us)." +
        " | memoria_servidor_mb: crescimento da memoria do processo durante a simulacao inteira (servidor + 10 clientes), maximo entre sementes; null = nao medido." +
        " | desacordo_barreira: teste independente de perfil (igual nos 4 perfis)." +
        " | banda: modelo de 16+14*(1+n) bytes por snapshot (nao medida em socket)." +
        " | esforco e build: nao medidos por esta ferramenta.";
    b += "  \"observacoes\": " + JStr(obs) + "\n}\n";
    return b;
}

}  // namespace icarus

#if defined(_MSC_VER)
#pragma warning(pop)
#endif
