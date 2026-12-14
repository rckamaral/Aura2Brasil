#!/usr/bin/env python3
"""Gera wireframes SVG (baixa fidelidade) das telas-chave. NAO e arte final; cores e fontes sao provisorias."""
import json, os, sys
OUT = os.path.join(os.path.dirname(__file__), "results"); os.makedirs(OUT, exist_ok=True)
BG, PANEL, LINE, TXT, MUTE = "#14181f", "#222834", "#4b5568", "#e8ecf3", "#8b95a7"
ACC, OK, WARN, BAD = "#46c2ff", "#5fd08a", "#ffb84d", "#ff6b6b"
class S:
    def __init__(s, w=1280, h=720, title=""):
        s.e = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="sans-serif"><rect width="100%" height="100%" fill="{BG}"/>']
        s.t(20, h - 10, f"WIREFRAME — {title} (proposta; não é arte final)", 12, MUTE)
    def r(s, x, y, w, h, fill=PANEL, stroke=LINE, sw=1, rx=4, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.e.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def t(s, x, y, txt, size=14, fill=TXT, anchor="start", weight="normal"):
        s.e.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{txt}</text>')
    def c(s, x, y, r, fill="none", stroke=LINE, sw=1): s.e.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def l(s, x1, y1, x2, y2, stroke=LINE, sw=1): s.e.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"/>')
    def save(s, name): s.e.append("</svg>"); open(os.path.join(OUT, name), "w").write("".join(s.e))
def hud():
    s = S(title="HUD de combate")
    s.r(0, 0, 1280, 720, fill="#1c2430", stroke="none", rx=0); s.t(640, 360, "(cena 3D)", 20, "#2d3748", "middle")
    s.r(20, 20, 170, 170); s.t(105, 110, "Minimapa", 14, MUTE, "middle"); s.t(105, 128, "só informação autorizada", 11, MUTE, "middle")
    s.r(20, 200, 170, 150); s.t(30, 220, "Aliados", 12, MUTE)
    for i in range(4):
        y = 232 + i * 28; s.r(30, y, 150, 24, fill="#2a3242"); s.c(44, y + 12, 8, ACC); s.t(60, y + 17, f"Aliado {i+1}", 12); s.t(172, y + 17, "vivo" if i != 2 else "morto", 11, OK if i != 2 else BAD, "end")
    s.r(500, 14, 280, 64); s.t(540, 42, "ATQ 7", 20, TXT, "middle", "bold"); s.t(740, 42, "5 DEF", 20, TXT, "middle", "bold"); s.t(640, 46, "1:12", 26, TXT, "middle", "bold"); s.t(640, 68, "Objetivo: não instalado", 12, MUTE, "middle")
    s.r(440, 90, 400, 32, fill="#2f3b2f", stroke=OK); s.t(640, 112, "Dispositivo instalado — desative em 38 s", 14, TXT, "middle")
    s.r(980, 20, 280, 120); s.t(990, 38, "Registro de abates", 12, MUTE)
    for i, tx in enumerate(["Aliado 2 [Falcão] Inimigo 4", "Inimigo 1 [Vespa] Aliado 3"]): s.t(990, 62 + i * 22, tx, 12)
    s.r(1060, 330, 200, 36, fill="#3b3226", stroke=WARN); s.t(1160, 353, "Seu dispositivo foi interferido", 11, TXT, "middle")
    s.c(640, 360, 26, stroke="#555", sw=1); s.l(630, 360, 650, 360, TXT, 2); s.l(640, 350, 640, 370, TXT, 2); s.t(640, 410, "marcadores de dano direcionais em anel", 11, MUTE, "middle")
    s.r(30, 600, 260, 90); s.t(40, 622, "Vida", 12, MUTE); s.r(40, 628, 200, 14, fill=OK, stroke="none"); s.t(250, 641, "100", 14, TXT)
    s.t(40, 666, "Colete", 12, MUTE); s.r(40, 672, 120, 12, fill=ACC, stroke="none"); s.t(250, 683, "60", 14, TXT)
    for i, (k, n) in enumerate([("Q", "Habilidade"), ("E", "Habilidade"), ("C", "Habilidade"), ("X", "Ultimate")]):
        x = 440 + i * 100; s.r(x, 610, 84, 80); s.t(x + 42, 640, n, 11, MUTE, "middle"); s.t(x + 10, 630, k, 14, ACC, "start", "bold")
        s.t(x + 42, 676, "● ●" if i < 3 else "pronta", 14, TXT, "middle")
    s.r(930, 600, 320, 90); s.t(945, 625, "Arma: Falcão", 14); s.t(1235, 640, "30 / 90", 28, TXT, "end", "bold"); s.t(945, 672, "Créditos: 3.200", 14, WARN)
    s.save("ui_hud.svg")
def buy():
    s = S(title="Tela de compra")
    s.t(640, 40, "Fase de compra — 0:24", 24, TXT, "middle", "bold")
    s.r(30, 70, 180, 560)
    for i, c in enumerate(["Pistolas", "Submetralhadoras", "Rifles", "Precisão", "Escopetas", "Metralhadoras", "Coletes", "Habilidades", "Utilitários"]):
        s.r(40, 80 + i * 56, 160, 46, fill="#2a3242" if i != 2 else "#34506b"); s.t(120, 108 + i * 56, c, 13, TXT, "middle")
    for i, (n, p) in enumerate([("Carcará", 1700), ("Falcão", 2400), ("Tempestade", 2900)]):
        x = 230 + i * 250; s.r(x, 80, 230, 240); s.t(x + 115, 110, n, 18, TXT, "middle", "bold"); s.t(x + 115, 138, "Rifle", 12, MUTE, "middle"); s.t(x + 115, 300, f"{p} créditos", 14, WARN, "middle")
        for j, (a, b) in enumerate([("Dano", .6), ("Cadência", .7), ("Alcance", .8)]):
            s.t(x + 14, 170 + j * 30, a, 12, MUTE); s.r(x + 80, 160 + j * 30, 130, 10, fill="#2a3242", stroke="none"); s.r(x + 80, 160 + j * 30, 130 * b, 10, fill=ACC, stroke="none")
    s.r(230, 340, 730, 130); s.t(245, 362, "Detalhes da arma selecionada (valores da tabela do servidor)", 12, MUTE); s.t(245, 392, "Dano por região, queda por distância, penetração, recuo", 13)
    s.r(980, 70, 270, 560); s.t(1000, 98, "Seu equipamento", 14, MUTE)
    for i, t in enumerate(["Primária: —", "Secundária: Lume", "Colete: leve", "Utilitário 1: —", "Utilitário 2: —"]): s.t(1000, 130 + i * 30, t, 14)
    s.t(1000, 330, "Créditos: 3.200", 18, WARN, "start", "bold"); s.r(1000, 360, 230, 40, fill="#34506b"); s.t(1115, 386, "Pedir arma a aliado", 14, TXT, "middle")
    s.r(1000, 410, 230, 40, fill="#2a3242"); s.t(1115, 436, "Desfazer última compra", 14, TXT, "middle"); s.t(1000, 480, "Aliado 2 pediu: Falcão (2.400)", 12, WARN); s.r(1000, 490, 110, 32, fill="#2f3b2f", stroke=OK); s.t(1055, 511, "Aceitar", 13, TXT, "middle"); s.r(1120, 490, 110, 32, fill="#3b2f2f", stroke=BAD); s.t(1175, 511, "Recusar", 13, TXT, "middle")
    s.save("ui_buy.svg")
def select():
    s = S(title="Seleção de personagem")
    s.t(640, 40, "Seleção — 0:18", 24, TXT, "middle", "bold")
    s.r(30, 70, 200, 420); s.t(40, 92, "Sua equipe", 13, MUTE)
    for i in range(5): s.r(40, 104 + i * 76, 180, 64, fill="#2a3242"); s.t(52, 130 + i * 76, f"Jogador {i+1}", 13); s.t(52, 152 + i * 76, "trancado: Falcão?" if False else ("escolhendo…" if i else "Você"), 11, MUTE)
    for i, (n, f) in enumerate([("Duelista 1", "mobilidade"), ("Duelista 2", "precisão"), ("Controlador 1", "fumaça"), ("Iniciador 1", "informação"), ("Iniciador 2", "abertura"), ("Sentinela", "guardião")]):
        x = 260 + (i % 3) * 230; y = 80 + (i // 3) * 200; s.r(x, y, 210, 180, fill="#34506b" if i == 2 else PANEL); s.t(x + 105, y + 90, n, 16, TXT, "middle", "bold"); s.t(x + 105, y + 114, f, 12, MUTE, "middle")
        if i == 3: s.t(x + 105, y + 150, "já escolhido pela equipe", 11, WARN, "middle")
    s.r(960, 70, 290, 420); s.t(975, 96, "Controlador 1 — fumaça", 15, TXT, "start", "bold")
    for i, (k, n) in enumerate([("Q", "Cápsula de fumaça"), ("E", "Fumaça remota"), ("C", "Cortina de fumaça"), ("X", "Zona de Neblina")]): s.t(975, 135 + i * 36, f"{k} — {n}", 13)
    s.r(260, 500, 680, 90, fill="#2a3242"); s.t(275, 524, "Composição sugerida (opcional): ícones de função cobertos / faltando", 12, MUTE)
    s.r(960, 520, 290, 56, fill="#2f3b2f", stroke=OK); s.t(1105, 555, "Confirmar personagem", 16, TXT, "middle", "bold")
    s.save("ui_select.svg")
def tactical():
    s = S(title="Mapa tático (seleção de posição de habilidade remota)")
    M = json.load(open(os.path.join(os.path.dirname(__file__), "data", "map01.json"))); sc = 9; ox, oy = 100, 30
    for z in M["zones"]:
        x1, y1, x2, y2 = z["rect"]; s.r(ox + x1 * sc, oy + y1 * sc, (x2 - x1) * sc, (y2 - y1) * sc, fill="#2a3242", stroke="#556", rx=0)
    for b in M["solids"]:
        x1, y1, x2, y2 = b["rect"]; s.r(ox + x1 * sc, oy + y1 * sc, (x2 - x1) * sc, (y2 - y1) * sc, fill="#0f1218", stroke="none", rx=0)
    s.c(ox + 60 * sc, oy + 38 * sc, 3 * sc, fill="rgba(70,194,255,0.25)", stroke=ACC, sw=2); s.t(ox + 60 * sc, oy + 38 * sc + 4, "posição válida", 12, TXT, "middle")
    s.c(ox + 20 * sc, oy + 55 * sc, 3 * sc, fill="rgba(255,107,107,0.25)", stroke=BAD, sw=2); s.t(ox + 20 * sc, oy + 55 * sc + 4, "inválida (vermelho)", 12, TXT, "middle")
    s.r(1210 - 250, 40, 250, 120); s.t(985, 66, "Fumaça remota (E)", 15, TXT, "start", "bold"); s.t(985, 90, "Cargas: 2", 13); s.t(985, 112, "Clique: confirmar · Esc: cancelar", 12, MUTE); s.t(985, 136, "O servidor valida a posição", 12, WARN)
    s.save("ui_tactical.svg")
for f in (hud, buy, select, tactical): f()
print("ok")
