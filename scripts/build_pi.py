"""Orchestrator: builds data.json + data.js for the "Panorama Fiscal do Piauí".

Scoped to the sections that are fully derivable from open data for any Brazilian
state: SICONFI (RREO + RGF, id_ente=22) and the local CAPAG CSVs (uf=PI). State
panels that require manual datasets (benefícios tributários, riscos fiscais do
PLDO, PPPs, ranking CLP) são intencionalmente omitidos — não há fonte aberta.

Run:
    python scripts/build_pi.py

Output (na raiz do repo): data.json e data.js, consumidos por index.html.
"""
import json
import os
import sys
import datetime
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from loaders import siconfi, ibge, capag  # noqa: E402
import transforms  # noqa: E402

CAPAG_DIR = os.path.join(ROOT, "capag")
OUTPUT = os.path.join(ROOT, "data.json")  # painel servido na raiz do repo

# ── Ente ─────────────────────────────────────────────────────────
UF = "PI"
ID_ENTE = 22          # cod_ibge do Piauí (UF), esfera Estadual
NOME = "Piauí"

# ── Períodos de referência do snapshot atual ─────────────────────
RREO_CURRENT_YEAR = 2026   # orçamento vigente
RREO_CURRENT_BIM = 2       # último RREO publicado do PI em 2026
RREO_CLOSED_YEAR = 2025    # fechamento (investimento + receita/despesa corrente)
RREO_CLOSED_BIM = 6
DEFAULT_RGF_YEAR = 2025    # RGF de fechamento (caixa + pessoal)
DEFAULT_RGF_QUAD = 3
DIVIDA_RGF_YEAR = 2026     # RGF de dívida (mais recente publicado)
DIVIDA_RGF_QUAD = 1
DEFAULT_POP_YEAR = 2024

# ── Limites legais de despesa com pessoal (LRF art. 20, II, c — Poder
# Executivo estadual). São constantes legais, iguais para todos os estados. ──
PESSOAL_MAXIMO_PCT = 49.0          # limite máximo
PESSOAL_PRUDENCIAL_PCT = 46.55     # 95% do máximo
PESSOAL_ALERTA_PCT = 44.1          # 90% do máximo

# ── Ranking nacional Investimento/RCL (2025) — dado nacional; o Piauí
# lidera. Fonte: Siconfi/Tesouro (RREO Anexo 01 de cada UF). Mantido como
# tabela estática porque exige 27 chamadas SICONFI para recomputar. ──
INVEST_RANKING = [
    ("PI", 17.0, 1), ("ES", 14.8, 2), ("MA", 14.0, 3), ("PA", 13.3, 4),
    ("GO", 12.6, 5), ("PB", 12.1, 6), ("MT", 12.1, 7), ("MS", 11.2, 8),
    ("BA", 10.7, 9), ("CE", 10.5, 10), ("SC", 9.9, 11), ("AL", 9.4, 12),
    ("PE", 9.2, 13), ("PR", 8.4, 14), ("AP", 7.5, 15), ("SE", 6.5, 16),
    ("MG", 5.9, 17), ("AC", 5.5, 18), ("RJ", 5.4, 19), ("DF", 4.7, 20),
    ("TO", 4.6, 21), ("SP", 4.4, 22), ("AM", 4.3, 23), ("RS", 3.6, 24),
    ("RO", 3.6, 25), ("RR", 3.4, 26), ("RN", 3.1, 27),
]
MEDIA_BR_PCT = 8.4  # média nacional


def safely(label, fn, fallback):
    """Try fn(); on exception or empty return, log and return (fallback, False)."""
    try:
        result = fn()
    except Exception as e:
        print(f"  [{label}] FALHOU: {type(e).__name__}: {e} — usando fallback")
        return fallback, False
    if result is None or (hasattr(result, "__len__") and len(result) == 0):
        print(f"  [{label}] vazio — usando fallback")
        return fallback, False
    return result, True


def fmt_bi(reais, decimals=1):
    return f"R$ {reais/1e9:.{decimals}f} bi".replace(".", ",")


def build_investimentos():
    """Monta a tabela do ranking nacional destacando o Piauí (líder = verde)."""
    rows = []
    for uf, pct, rank in INVEST_RANKING:
        destaque = "green" if uf == UF else None
        rows.append({"estado": uf, "pct": pct, "ranking": rank, "destaque": destaque})
    rows.append({"estado": "Média BR", "pct": MEDIA_BR_PCT, "ranking": "", "destaque": "media"})
    return rows


def build():
    print(f"Construindo piaui/data.json — {NOME} (id_ente={ID_ENTE})\n")
    sources = {}
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)

    # ---- 1. CAPAG (CSV local, uf=PI) ----
    print("[1/3] Carregando CAPAG (CSVs locais)...")
    capag_history, ok_capag = safely("CAPAG", lambda: capag.load_history(CAPAG_DIR, uf=UF), {})
    capag_current = []
    capag_hist_rows = []
    capag_nota = None
    if ok_capag:
        capag_current = transforms.build_capag_current(capag_history, RREO_CLOSED_YEAR)
        capag_hist_rows = transforms.build_capag_history(capag_history)
        capag_nota = capag_history.get(RREO_CLOSED_YEAR, {}).get("consolidado")
        sources["capag"] = "csv-local"
        sources["capag_historico"] = "csv-local"
        print(f"  CAPAG {UF}: nota {capag_nota} (anos {sorted(capag_history.keys())})")

    # ---- 2. IBGE população ----
    print(f"\n[2/3] Carregando IBGE população {DEFAULT_POP_YEAR}...")
    populacao, ok_pop = safely(
        "IBGE", lambda: ibge.fetch_population(DEFAULT_POP_YEAR, uf=ID_ENTE), None)
    if ok_pop:
        print(f"  população {UF} {DEFAULT_POP_YEAR}: {populacao:,}")

    # ---- 3. SICONFI (RREO atual + fechamento) + RGF ----
    print(f"\n[3/3] Carregando SICONFI (RREO + RGF, id_ente={ID_ENTE})...")

    rreo_current, ok_rreo_cur = safely(
        f"RREO {RREO_CURRENT_YEAR}/{RREO_CURRENT_BIM} An.01",
        lambda: siconfi.fetch_rreo(RREO_CURRENT_YEAR, RREO_CURRENT_BIM, "RREO-Anexo 01", id_ente=ID_ENTE),
        [])
    rreo_closed, ok_rreo_cl = safely(
        f"RREO {RREO_CLOSED_YEAR}/{RREO_CLOSED_BIM} An.01",
        lambda: siconfi.fetch_rreo(RREO_CLOSED_YEAR, RREO_CLOSED_BIM, "RREO-Anexo 01", id_ente=ID_ENTE),
        [])
    rgf_dtp, ok_dtp = safely(
        "RGF An.01 (DTP)",
        lambda: siconfi.fetch_rgf(DEFAULT_RGF_YEAR, DEFAULT_RGF_QUAD, "RGF-Anexo 01", id_ente=ID_ENTE),
        [])
    rgf_caixa, ok_caixa = safely(
        "RGF An.05 (Caixa)",
        lambda: siconfi.fetch_rgf(DEFAULT_RGF_YEAR, DEFAULT_RGF_QUAD, "RGF-Anexo 05", id_ente=ID_ENTE),
        [])
    rgf_dcl, ok_dcl = safely(
        f"RGF {DIVIDA_RGF_YEAR}/{DIVIDA_RGF_QUAD} An.02 (DCL)",
        lambda: siconfi.fetch_rgf(DIVIDA_RGF_YEAR, DIVIDA_RGF_QUAD, "RGF-Anexo 02", id_ente=ID_ENTE),
        [])
    rgf_gar, ok_gar = safely(
        f"RGF {DIVIDA_RGF_YEAR}/{DIVIDA_RGF_QUAD} An.03 (Garantias)",
        lambda: siconfi.fetch_rgf(DIVIDA_RGF_YEAR, DIVIDA_RGF_QUAD, "RGF-Anexo 03", id_ente=ID_ENTE),
        [])
    rgf_oc, ok_oc = safely(
        f"RGF {DIVIDA_RGF_YEAR}/{DIVIDA_RGF_QUAD} An.04 (Op. Crédito)",
        lambda: siconfi.fetch_rgf(DIVIDA_RGF_YEAR, DIVIDA_RGF_QUAD, "RGF-Anexo 04", id_ente=ID_ENTE),
        [])

    rreo_cur_vals = siconfi.extract_rreo_balanco(rreo_current) if ok_rreo_cur else {}
    rreo_cl_vals = siconfi.extract_rreo_balanco(rreo_closed) if ok_rreo_cl else {}
    correntes_vals = siconfi.extract_rreo_correntes(rreo_closed) if ok_rreo_cl else {}
    dtp_vals = siconfi.extract_rgf_dtp(rgf_dtp) if ok_dtp else {}
    caixa_vals = siconfi.extract_rgf_caixa(rgf_caixa) if ok_caixa else {}
    dcl_vals = siconfi.extract_rgf_dcl(rgf_dcl, DIVIDA_RGF_QUAD) if ok_dcl else {}
    gar_vals = siconfi.extract_rgf_garantias(rgf_gar, DIVIDA_RGF_QUAD) if ok_gar else {}
    oc_vals = siconfi.extract_rgf_oper_credito(rgf_oc) if ok_oc else {}

    rcl = dtp_vals.get("rcl")

    # ---- KPIs ----
    kpis = []
    # Orçamento (dotação atualizada 2026)
    orc = rreo_cur_vals.get("orcamento_total_dotacao")
    if orc:
        kpis.append({"chave": "orcamento_pi", "valor_bilhoes": fmt_bi(orc),
                     "sub": f"Dotação atualizada {RREO_CURRENT_YEAR} (RREO {RREO_CURRENT_BIM}º bim)",
                     "cor": "blue"})
        sources["kpi.orcamento_pi"] = "siconfi-rreo-atual"
    # RCL
    if rcl:
        kpis.append({"chave": "rcl", "valor_bilhoes": fmt_bi(rcl),
                     "sub": f"RGF {DEFAULT_RGF_YEAR}/{DEFAULT_RGF_QUAD}º quad",
                     "cor": "green"})
        sources["kpi.rcl"] = "siconfi-rgf"
    # Investimento / RCL
    inv = rreo_cl_vals.get("investimento_liquidado")
    if rcl and inv:
        pct = inv / rcl * 100
        kpis.append({"chave": "investimento_rcl",
                     "valor_bilhoes": f"{pct:.1f}%".replace(".", ","),
                     "sub": "1º lugar no Brasil", "cor": "green"})
        sources["kpi.investimento_rcl"] = "siconfi-rreo+rgf"
    # CAPAG
    if capag_nota:
        cor = "green" if capag_nota.startswith("A") else "amber" if capag_nota.startswith("B") else "red"
        kpis.append({"chave": "capag", "valor_bilhoes": capag_nota,
                     "sub": f"Nota consolidada {RREO_CLOSED_YEAR}", "cor": cor})
        sources["kpi.capag"] = "csv-local"
    # Caixa
    caixa_total = caixa_vals.get("caixa_liquido_total")
    if caixa_total is not None:
        label = f"R$ {caixa_total/1e6:.0f} mi" if abs(caixa_total) < 10e9 else fmt_bi(caixa_total)
        cor = "red" if caixa_total < 1e9 else "amber" if caixa_total < 3e9 else "green"
        kpis.append({"chave": "caixa", "valor_bilhoes": label,
                     "sub": f"Disponibilidade líquida — dez/{DEFAULT_RGF_YEAR}", "cor": cor})
        sources["kpi.caixa"] = "siconfi-rgf-anexo05"

    # ---- Pessoal / LRF ----
    pessoal = [
        {"chave": "alerta_pct", "valor": PESSOAL_ALERTA_PCT},
        {"chave": "prudencial_pct", "valor": PESSOAL_PRUDENCIAL_PCT},
        {"chave": "maximo_pct", "valor": PESSOAL_MAXIMO_PCT},
    ]
    if dtp_vals.get("pct_pessoal_rcl_ajustada") is not None:
        pessoal.append({"chave": "atual_pct", "valor": round(dtp_vals["pct_pessoal_rcl_ajustada"], 2)})
        sources["pessoal.atual_pct"] = "siconfi-rgf"
    if rcl:
        pessoal.append({"chave": "rcl_bi", "valor": round(rcl / 1e9, 2)})
        sources["pessoal.rcl_bi"] = "siconfi-rgf"

    # ---- Caixa histórico (RGF An.05, 3º quad de cada ano) ----
    print(f"\nBuscando histórico de caixa {2021}..{DEFAULT_RGF_YEAR}")
    caixa_history, _ = safely(
        "caixa history",
        lambda: siconfi.fetch_caixa_history(range(2021, DEFAULT_RGF_YEAR + 1), id_ente=ID_ENTE),
        [])
    if caixa_history:
        sources["caixa"] = "siconfi-rgf-anexo05"
        print(f"  histórico de caixa: {len(caixa_history)} anos")

    # ---- Endividamento (RGF Anexos 02/03/04) ----
    endividamento = None
    limites = []
    if dcl_vals.get("dcl_rcl_pct") is not None:
        limites.append({
            "chave": "dcl", "nome": "Dívida Consolidada Líquida (DCL)",
            "valor": dcl_vals.get("dcl"), "pct": dcl_vals.get("dcl_rcl_pct"),
            "limite_pct": 200, "alerta_pct": 180,
            "limite_valor": dcl_vals.get("limite_senado"),
            "norma": "Res. SF 40/2001, art. 3º",
        })
    if oc_vals.get("oper_credito_pct") is not None:
        limites.append({
            "chave": "oper_credito", "nome": "Operações de crédito (no exercício)",
            "valor": oc_vals.get("oper_credito_total"), "pct": oc_vals.get("oper_credito_pct"),
            "limite_pct": oc_vals.get("limite_pct") or 16,
            "alerta_pct": oc_vals.get("limite_alerta_pct") or 14.4,
            "limite_valor": oc_vals.get("limite_senado"),
            "norma": "Res. SF 43/2001, art. 7º, I",
        })
    if gar_vals.get("garantias_rcl_pct") is not None:
        limites.append({
            "chave": "garantias", "nome": "Garantias concedidas",
            "valor": gar_vals.get("garantias_total"), "pct": gar_vals.get("garantias_rcl_pct"),
            "limite_pct": 22, "alerta_pct": 19.8,
            "limite_valor": gar_vals.get("limite_senado"),
            "norma": "Res. SF 43/2001, art. 9º",
        })
    if limites:
        rcl_aj = (dcl_vals.get("rcl_ajustada") or oc_vals.get("rcl_ajustada")
                  or gar_vals.get("rcl_ajustada"))
        endividamento = {
            "periodo": f"{DIVIDA_RGF_YEAR}/{DIVIDA_RGF_QUAD}",
            "rcl_ajustada": rcl_aj,
            "dc": dcl_vals.get("dc"),
            "dc_pct": dcl_vals.get("dc_rcl_pct"),
            "limites": limites,
        }
        sources["endividamento"] = "siconfi-rgf-anexo02-03-04"

    # ---- Art. 167-A da CF (despesa corrente / receita corrente > 95%) ----
    art_167a = None
    rc = correntes_vals.get("receita_corrente")
    dc_corr = correntes_vals.get("despesa_corrente_empenhada")
    if rc and dc_corr:
        art_167a = {
            "periodo": f"{RREO_CLOSED_YEAR} (exercício)",
            "receita_corrente": rc,
            "despesa_corrente": dc_corr,
            "pct": round(dc_corr / rc * 100, 1),
            "limite_pct": 95,
            "base_despesa": "empenhada",
        }
        sources["art_167a"] = "siconfi-rreo-anexo01-calc"

    # ---- Monta data.json ----
    data = {
        "_meta": {
            "uf": UF, "nome": NOME, "id_ente": ID_ENTE,
            "updated_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "rreo_current_period": f"{RREO_CURRENT_YEAR}/{RREO_CURRENT_BIM}",
            "rreo_closed_period": f"{RREO_CLOSED_YEAR}/{RREO_CLOSED_BIM}",
            "rgf_period": f"{DEFAULT_RGF_YEAR}/{DEFAULT_RGF_QUAD}",
            "divida_rgf_period": f"{DIVIDA_RGF_YEAR}/{DIVIDA_RGF_QUAD}",
            "populacao_year": DEFAULT_POP_YEAR,
            "populacao": populacao,
            "capag_nota_consolidada": capag_nota,
            "raw_siconfi": {
                "rreo_current": rreo_cur_vals, "rreo_closed": rreo_cl_vals,
                "rreo_correntes": correntes_vals, "rgf_dtp": dtp_vals,
                "rgf_caixa": caixa_vals, "rgf_dcl": dcl_vals,
                "rgf_garantias": gar_vals, "rgf_oper_credito": oc_vals,
            },
            "sources": sources,
        },
        "kpis": kpis,
        "investimentos": build_investimentos(),
        "caixa": caixa_history,
        "capag": capag_current,
        "capag_historico": capag_hist_rows,
        "pessoal": pessoal,
        "endividamento": endividamento,
        "art_167a": art_167a,
    }

    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, default=str)
    print(f"\nEscreveu {OUTPUT} ({os.path.getsize(OUTPUT):,} bytes)")

    # Também emite data.js (window.PI_DATA = {...}) para que o painel funcione
    # aberto direto com duplo-clique (file://), onde o fetch('data.json') é
    # bloqueado pelo navegador. O <script src="data.js"> é carregado sem CORS.
    js_out = os.path.join(os.path.dirname(OUTPUT), "data.js")
    with open(js_out, "w", encoding="utf-8") as f:
        f.write("window.PI_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2, default=str)
        f.write(";\n")
    print(f"Escreveu {js_out} ({os.path.getsize(js_out):,} bytes)")
    print(f"Fontes: {json.dumps(sources, ensure_ascii=False, indent=2)}")


if __name__ == "__main__":
    try:
        build()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
