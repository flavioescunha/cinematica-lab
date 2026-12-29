"""
Reprodução integral da análise estatística e metrológica dos ensaios em bancada
do Cinemática Lab v3 (bolinha de gude e bolinha de ping-pong).

Lê diretamente a planilha `Analise_Cinematica_PingPong_e_Gude.xlsx` (81 posições
brutas: 41 da bolinha de gude + 40 da bolinha de ping-pong) e reproduz:
  1. Todos os ajustes quadráticos y(t) e lineares v(t_médio) da Tabela de comparação
     (trajetória completa, janela do vértice q.14-28, subida e descida completas);
  2. A verificação do protocolo discente do caderno (21 quadros, q.11-31 da gude);
  3. A propagação de incertezas sistemáticas e análise de sensibilidade à deriva
     de profundidade d (equação de propagação do artigo);
  4. Os parâmetros aerodinâmicos de referência (Re, v_t e empuxo aerostático).

Dependências: numpy, openpyxl (ou pandas).
Uso:
    python analise_ensaios_bancada.py
    python analise_ensaios_bancada.py caminho/para/Analise_Cinematica_PingPong_e_Gude.xlsx
"""

import math
import os
import sys
import numpy as np
import openpyxl


# ==============================================================================
# 1. Parâmetros experimentais da montagem (bancada escolar — artigo)
# ==============================================================================
PARAMETROS_BANCADA = {
    "D_cm": 67.5,               # Distância câmera -> fita métrica na parede (cm)
    "d_cm": 17.5,               # Distância objeto -> fita métrica na parede (cm)
    "L_ref_cm": 60.0,           # Comprimento de referência na fita métrica (cm)
    "L_ref_px": 914.6,          # Comprimento correspondente em pixels
    "sigma_D_cm": 0.1,          # Incerteza instrumental da trena/régua (cm)
    "sigma_d_inst_cm": 0.1,     # Incerteza instrumental de leitura de d (cm)
    "sigma_d_deriva_cm": 1.7,   # Cenário de sensibilidade para deriva de profundidade (cm)
    "sigma_L_ref_cm": 0.1,      # Incerteza de leitura na fita métrica (cm)
    "sigma_px_extremidade": 1.5,# Incerteza de clique por extremidade (px)
    "g_ref_ms2": 9.80,          # Gravidade local de referência (m/s^2)
    "rho_ar_kgm3": 1.20,        # Densidade do ar (kg/m^3)
    "nu_ar_m2s": 1.5e-5,        # Viscosidade cinemática do ar (m^2/s)
    "Cd_esfera": 0.47,          # Coeficiente de arrasto subcrítico de esfera lisa
}

ESFERAS = {
    "gude": {
        "nome": "Bolinha de gude (vidro)",
        "aba": "Gude (Dados)",
        "massa_g": 7.00,
        "diametro_cm": 1.745,
        "f_t0": 3, "t0_s": 57.63,
        "f_tf": 66, "tf_s": 58.15,
    },
    "pingpong": {
        "nome": "Bolinha de ping-pong",
        "aba": "Ping-Pong (Dados)",
        "massa_g": 1.59,
        "diametro_cm": 3.745,
        "f_t0": 14, "t0_s": 39.55,
        "f_tf": 106, "tf_s": 40.33,
    },
}


# ==============================================================================
# 2. Leitura da planilha de dados brutos
# ==============================================================================
def carregar_dados_planilha(caminho_xlsx, nome_aba):
    """
    Lê Frame, t_abs (s), x (cm) e y (cm) da aba especificada e calcula
    t_rel, Δt, Δy, t_médio e v = Δy / Δt de forma idêntica às fórmulas do Excel.
    """
    wb = openpyxl.load_workbook(caminho_xlsx, data_only=True)
    ws = wb[nome_aba]

    frames, t_abs, x_cm, y_cm = [], [], [], []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] is None:
            continue
        frames.append(int(row[0]))
        t_abs.append(float(row[1]))
        x_cm.append(float(row[3]))
        y_cm.append(float(row[4]))

    frames = np.array(frames, dtype=int)
    t_abs = np.array(t_abs, dtype=float)
    x_cm = np.array(x_cm, dtype=float)
    y_cm = np.array(y_cm, dtype=float)

    t_rel = t_abs - t_abs[0]
    dt = np.diff(t_abs)
    dy = np.diff(y_cm)
    t_medio = 0.5 * (t_rel[:-1] + t_rel[1:])
    v_cms = dy / dt
    frames_v = frames[1:]  # cada velocidade está associada ao intervalo [f_{i-1}, f_i]

    return {
        "frames": frames,
        "t_abs": t_abs,
        "t_rel": t_rel,
        "x": x_cm,
        "y": y_cm,
        "dt": dt,
        "dy": dy,
        "t_medio": t_medio,
        "v": v_cms,
        "frames_v": frames_v,
    }


# ==============================================================================
# 3. Funções de ajuste por mínimos quadrados ordinários (OLS)
# ==============================================================================
def ajuste_quadratico(t, y):
    """
    Ajusta y(t) = a*t^2 + b*t + c (y em cm, t em s).
    Retorna coeficientes, |a_y| = 2*|a|/100 (m/s^2), erro padrão (m/s^2), R^2 e RMSE (cm).
    """
    n = len(t)
    X = np.column_stack([t**2, t, np.ones(n)])
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    y_hat = X @ beta
    res = y - y_hat

    ss_res = np.sum(res**2)
    ss_tot = np.sum((y - np.mean(y))**2)
    r2 = 1.0 - ss_res / ss_tot
    rmse_cm = math.sqrt(ss_res / n)

    # Erro padrão dos coeficientes (n - 3 graus de liberdade)
    s2 = ss_res / (n - 3)
    cov = s2 * np.linalg.inv(X.T @ X)
    se_a = math.sqrt(cov[0, 0])

    ay_ms2 = abs(2.0 * beta[0]) / 100.0
    se_ay_ms2 = (2.0 * se_a) / 100.0

    return {
        "a": beta[0],
        "b": beta[1],
        "c": beta[2],
        "ay_ms2": ay_ms2,
        "se_ay_ms2": se_ay_ms2,
        "r2": r2,
        "rmse_cm": rmse_cm,
        "n": n,
    }


def ajuste_linear(t, v):
    """
    Ajusta v(t) = m*t + b (v em cm/s, t em s).
    Retorna coeficientes, |a_y| = |m|/100 (m/s^2), erro padrão (m/s^2) e R^2.
    """
    n = len(t)
    X = np.column_stack([t, np.ones(n)])
    beta, _, _, _ = np.linalg.lstsq(X, v, rcond=None)
    v_hat = X @ beta
    res = v - v_hat

    ss_res = np.sum(res**2)
    ss_tot = np.sum((v - np.mean(v))**2)
    r2 = 1.0 - ss_res / ss_tot

    # Erro padrão dos coeficientes (n - 2 graus de liberdade)
    s2 = ss_res / (n - 2)
    cov = s2 * np.linalg.inv(X.T @ X)
    se_m = math.sqrt(cov[0, 0])

    ay_ms2 = abs(beta[0]) / 100.0
    se_ay_ms2 = se_m / 100.0

    return {
        "m": beta[0],
        "b": beta[1],
        "ay_ms2": ay_ms2,
        "se_ay_ms2": se_ay_ms2,
        "r2": r2,
        "n": n,
    }


# ==============================================================================
# 4. Execução dos recortes do artigo para cada esfera
# ==============================================================================
def analisar_esfera(dados, meta):
    f = dados["frames"]
    t = dados["t_rel"]
    y = dados["y"]
    fv = dados["frames_v"]
    tm = dados["t_medio"]
    v = dados["v"]

    # Recortes de posição (y x t)
    m_vert_y = (f >= 14) & (f <= 28)
    m_sub_y = f <= 21
    m_desc_y = f >= 21

    # Recortes de velocidade (v x t_médio)
    # 14 velocidades internas entre quadros 14 e 28 -> fv de 15 a 28
    m_vert_v = (fv >= 15) & (fv <= 28)
    # Partição estritamente disjunta: subida até intervalo (20->21) [fv <= 21];
    # descida a partir de (21->22) [fv >= 22]
    m_sub_v = fv <= 21
    m_desc_v = fv >= 22

    resultados = [
        ("Trajetória completa — y × t", "quad", ajuste_quadratico(t, y)),
        ("Trajetória completa — v × t_médio", "lin", ajuste_linear(tm, v)),
        ("Vértice (q.14–28) — y × t", "quad", ajuste_quadratico(t[m_vert_y], y[m_vert_y])),
        ("Vértice (q.15–28, 14 vel.) — v × t_médio", "lin", ajuste_linear(tm[m_vert_v], v[m_vert_v])),
        ("Subida completa (até q.21) — y × t", "quad", ajuste_quadratico(t[m_sub_y], y[m_sub_y])),
        ("Descida completa (q.21–41) — y × t", "quad", ajuste_quadratico(t[m_desc_y], y[m_desc_y])),
        ("Subida completa — v × t_médio", "lin", ajuste_linear(tm[m_sub_v], v[m_sub_v])),
        ("Descida completa — v × t_médio", "lin", ajuste_linear(tm[m_desc_v], v[m_desc_v])),
    ]

    print("=" * 94)
    print(f"ENSAIO: {meta['nome']} (m = {meta['massa_g']:.2f} g, D_esf = {meta['diametro_cm']:.3f} cm, N = {len(f)} quadros)")
    print("=" * 94)
    print(f"{'Recorte / Modelo':<44} {'N':>3}  {'|a_y| (m/s²)':>15}  {'R²':>8}  {'RMSE (cm)':>9}")
    print("-" * 94)
    for nome, tipo, res in resultados:
        ay_str = f"{res['ay_ms2']:.2f} ± {res['se_ay_ms2']:.2f}"
        rmse_str = f"{res['rmse_cm']:.2f}" if tipo == "quad" else "—"
        print(f"{nome:<44} {res['n']:>3}  {ay_str:>15}  {res['r2']:>8.4f}  {rmse_str:>9}")

    # Equações explícitas dos 4 ajustes principais
    q_full = resultados[0][2]
    l_full = resultados[1][2]
    q_vert = resultados[2][2]
    l_vert = resultados[3][2]
    print("\nEquações ajustadas (y em cm, v em cm/s, t em s):")
    print(f"  Global  y(t) = {q_full['a']:.2f} t² + {q_full['b']:.2f} t + ({q_full['c']:.2f})")
    print(f"  Global  v(t) = {l_full['m']:.2f} t + {l_full['b']:.2f}")
    print(f"  Vértice y(t) = {q_vert['a']:.2f} t² + {q_vert['b']:.2f} t + ({q_vert['c']:.2f})")
    print(f"  Vértice v(t) = {l_vert['m']:.2f} t + {l_vert['b']:.2f}")

    # Assimetria subida - descida (y x t)
    assimetria = resultados[4][2]["ay_ms2"] - resultados[5][2]["ay_ms2"]
    print(f"  Assimetria subida–descida (y × t): {assimetria:.2f} m/s²")

    # Parâmetros aerodinâmicos de referência
    r_m = (meta["diametro_cm"] / 2.0) / 100.0
    A_m2 = math.pi * r_m**2
    V_m3 = (4.0 / 3.0) * math.pi * r_m**3
    m_kg = meta["massa_g"] / 1000.0
    g = PARAMETROS_BANCADA["g_ref_ms2"]
    rho = PARAMETROS_BANCADA["rho_ar_kgm3"]
    cd = PARAMETROS_BANCADA["Cd_esfera"]
    nu = PARAMETROS_BANCADA["nu_ar_m2s"]

    vt = math.sqrt((2.0 * m_kg * g) / (rho * cd * A_m2))
    a_emp = (rho * g * V_m3) / m_kg
    v_max_ms = np.max(np.abs(v)) / 100.0
    re_max = v_max_ms * (meta["diametro_cm"] / 100.0) / nu
    razao_balistica = m_kg / (cd * A_m2)

    print("\nReferencial aerodinâmico (Cd = 0,47):")
    print(f"  A = {A_m2*1e4:.2f} cm² | m/(Cd·A) = {razao_balistica:.2f} kg/m² | v_t = {vt:.2f} m/s")
    print(f"  v_máx = {v_max_ms:.2f} m/s | (v_máx/v_t)² = {(v_max_ms/vt)**2:.4f} | Re_máx ≈ {re_max:.0f} | a_emp = {a_emp:.3f} m/s²\n")

    return resultados


def analisar_protocolo_caderno_gude(dados_gude):
    """
    Reproduz a verificação do protocolo discente do caderno (21 quadros:
    10 antes e 10 depois do vértice, quadros 11 a 31 da bolinha de gude).
    """
    f = dados_gude["frames"]
    mask_21 = (f >= 11) & (f <= 31)
    t_abs_21 = dados_gude["t_abs"][mask_21]
    y_21 = dados_gude["y"][mask_21]
    t_rel_21 = t_abs_21 - t_abs_21[0]

    dt_20 = np.diff(t_abs_21)
    dy_20 = np.diff(y_21)
    tm_20 = 0.5 * (t_rel_21[:-1] + t_rel_21[1:])
    v_20 = dy_20 / dt_20

    q_21 = ajuste_quadratico(t_rel_21, y_21)
    l_20 = ajuste_linear(tm_20, v_20)
    g_bruto = abs((v_20[-1] - v_20[0]) / (tm_20[-1] - tm_20[0])) / 100.0

    print("=" * 94)
    print("VERIFICAÇÃO DO PROTOCOLO DISCENTE DO CADERNO (Gude, 21 quadros: q.11 a q.31, 20 vel.)")
    print("=" * 94)
    print(f"  Ajuste quadrático y(t): |a_y| = {q_21['ay_ms2']:.2f} ± {q_21['se_ay_ms2']:.2f} m/s² (R² = {q_21['r2']:.4f})")
    print(f"  Ajuste linear v(t_méd): v(t) = {l_20['m']:.2f} t + {l_20['b']:.2f} cm/s")
    print(f"                          |a_y| = {l_20['ay_ms2']:.2f} ± {l_20['se_ay_ms2']:.2f} m/s² (R² = {l_20['r2']:.4f})")
    print(f"  Extremos brutos: v_1 = {v_20[0]:.2f} cm/s, v_20 = {v_20[-1]:.2f} cm/s, "
          f"Δt = {tm_20[-1] - tm_20[0]:.3f} s -> g_bruto = {g_bruto:.2f} m/s²\n")


def analisar_estabilidade_10_pontos(dados, nome):
    """
    Compara a estabilidade do ajuste linear v x t_médio para ~10 pontos:
      (a) janelas deslizantes de 10 quadros consecutivos em torno do vértice (q.14..27);
      (b) subamostragem de 1 quadro a cada 4 ao longo de toda a janela (4 fases).
    """
    f, t, y = dados["frames"], dados["t_abs"], dados["y"]

    def g_lin(ts, ys):
        tm = 0.5 * (ts[:-1] + ts[1:])
        v = np.diff(ys) / np.diff(ts)
        res = ajuste_linear(tm, v)
        return res["ay_ms2"], res["r2"]

    cont = []
    for s in range(14, 19):
        m = (f >= s) & (f < s + 10)
        if np.sum(m) == 10:
            cont.append(g_lin(t[m], y[m]))

    sub4 = [g_lin(t[np.arange(off, len(f), 4)], y[np.arange(off, len(f), 4)]) for off in range(4)]

    print(f"ESTABILIDADE (~10 pontos, v × t_médio) — {nome}:")
    print(f"  10 quadros seguidos no vértice: |a_y| = {min(x[0] for x in cont):.2f} a {max(x[0] for x in cont):.2f} m/s² "
          f"(R² = {min(x[1] for x in cont):.4f}–{max(x[1] for x in cont):.4f})")
    print(f"  1 quadro a cada 4 (41/40 q.):   |a_y| = {min(x[0] for x in sub4):.2f} a {max(x[0] for x in sub4):.2f} m/s² "
          f"(R² = {min(x[1] for x in sub4):.4f}–{max(x[1] for x in sub4):.4f})\n")


def analisar_calibracao_e_incertezas(g_exp_gude, se_estat_gude):
    """
    Reproduz os parâmetros de escala espacial/paralaxe e a propagação de incertezas
    combinadas descrita no artigo (Equação de propagação de incerteza).
    """
    p = PARAMETROS_BANCADA
    D = p["D_cm"]
    d = p["d_cm"]
    alpha = (D - d) / D
    S_ap = p["L_ref_px"] / p["L_ref_cm"]
    S_obj = S_ap / alpha

    # Contribuições relativas (em fração)
    rel_S = math.hypot((math.sqrt(2) * p["sigma_px_extremidade"]) / p["L_ref_px"],
                       p["sigma_L_ref_cm"] / p["L_ref_cm"])
    rel_D = (d / (D * (D - d))) * p["sigma_D_cm"]
    rel_d_inst = p["sigma_d_inst_cm"] / (D - d)
    rel_d_deriva = p["sigma_d_deriva_cm"] / (D - d)

    # Incerteza temporal 2 * sigma_dt / dt_frame para janela típica (~0,52 s na gude)
    # Incerteza de leitura do centésimo de segundo (~0,005 s por extremidade -> ~0,0052 s)
    rel_t_gude = 0.020  # ~2,0% (faixa 1,4%–2,0% citada no artigo)
    rel_t_ping = 0.014  # ~1,4%

    sig_inst_min = g_exp_gude * math.sqrt(rel_S**2 + rel_D**2 + rel_d_inst**2 + rel_t_ping**2)
    sig_inst_max = g_exp_gude * math.sqrt(rel_S**2 + rel_D**2 + rel_d_inst**2 + rel_t_gude**2)
    sig_deriva = g_exp_gude * rel_d_deriva
    sig_comb_deriva = math.sqrt(se_estat_gude**2 + sig_inst_min**2 + sig_deriva**2)

    print("=" * 94)
    print("PARÂMETROS GEOMÉTRICOS DE CALIBRAÇÃO E PROPAGAÇÃO DE INCERTEZAS")
    print("=" * 94)
    print(f"  D = {D:.1f} cm | d = {d:.1f} cm | D - d = {D - d:.1f} cm | α = (D-d)/D = {alpha:.4f}")
    print(f"  Referência = {p['L_ref_cm']:.1f} cm ({p['L_ref_px']:.1f} px) -> "
          f"S_aparente = {S_ap:.2f} px/cm | S_objeto = {S_obj:.2f} px/cm")
    print(f"  Contribuições relativas: σ_S/S = {rel_S*100:.2f}% | D = {rel_D*100:.2f}% | "
          f"d(inst) = {rel_d_inst*100:.2f}% | d(deriva 1,7 cm) = {rel_d_deriva*100:.2f}%")
    print(f"  Incerteza instrumental medida (com 2σ_Δt/Δt = 1,4%–2,0%): "
          f"{sig_inst_min:.2f}–{sig_inst_max:.2f} m/s²")
    print(f"  Sensibilidade à deriva de 1,7 cm: ±{sig_deriva:.2f} m/s² -> "
          f"σ_comb ≈ ±{sig_comb_deriva:.2f} m/s²\n")


def main():
    if len(sys.argv) > 1:
        caminho_xlsx = sys.argv[1]
    else:
        caminho_xlsx = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "Analise_Cinematica_PingPong_e_Gude.xlsx",
        )

    if not os.path.exists(caminho_xlsx):
        print(f"Erro: planilha não encontrada em '{caminho_xlsx}'.")
        sys.exit(1)

    dados_gude = carregar_dados_planilha(caminho_xlsx, ESFERAS["gude"]["aba"])
    dados_ping = carregar_dados_planilha(caminho_xlsx, ESFERAS["pingpong"]["aba"])

    res_gude = analisar_esfera(dados_gude, ESFERAS["gude"])
    analisar_esfera(dados_ping, ESFERAS["pingpong"])
    analisar_protocolo_caderno_gude(dados_gude)
    analisar_estabilidade_10_pontos(dados_gude, ESFERAS["gude"]["nome"])
    analisar_estabilidade_10_pontos(dados_ping, ESFERAS["pingpong"]["nome"])
    analisar_calibracao_e_incertezas(
        res_gude[0][2]["ay_ms2"],
        res_gude[0][2]["se_ay_ms2"],
    )


if __name__ == "__main__":
    main()
