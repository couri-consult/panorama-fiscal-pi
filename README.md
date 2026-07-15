# Panorama Fiscal do Piauí

Painel de indicadores fiscais do estado do **Piauí**, montado a partir de **dados abertos
oficiais**: o **SICONFI/Tesouro Nacional** (RREO + RGF, `id_ente=22`) e os relatórios de
**CAPAG** da STN. Página estática única (`index.html`) que lê os dados de um `data.json`
gerado offline por um script Python.

**🔗 Painel no ar:** https://couri-consult.github.io/panorama-fiscal-pi/

---

## Destaques do Piauí

| Indicador | Valor | Leitura |
|---|---|---|
| Investimento / RCL | **17,0%** | **1º lugar no Brasil** (2025) — mais que o dobro da média nacional (8,4%) |
| Nota CAPAG | **B+** | consolidada 2025 (endividamento, poupança e liquidez todos em B) |
| Despesa com pessoal | **37,8% da RCL** | folga confortável frente ao limite da LRF (49%) |
| Dívida Consolidada Líquida | **65% da RCL** | bem abaixo do teto do Senado (200%) |
| Art. 167-A (desp./rec. corrente) | **93%** | abaixo do teto de 95% — sem gatilho de vedações |

---

## Como funciona

```
panorama-fiscal-pi/
├── index.html          # Dashboard (HTML + CSS + JS inline). Sem build/framework.
├── data.json           # Dados do painel. Gerado por scripts/build_pi.py. Versionado.
├── data.js             # window.PI_DATA = {...} — cópia do data.json p/ abrir via file://.
├── styles/tokens.css   # Variáveis de design (cores, tipografia).
├── capag/              # CSVs anuais da CAPAG (download manual do Tesouro), 2018–2025.
└── scripts/
    ├── build_pi.py     # Orquestrador: chama os loaders, escreve data.json + data.js.
    ├── transforms.py   # Formatação/agregação (CAPAG).
    └── loaders/
        ├── _http.py    # GET com retry/backoff (o ORDS do SICONFI limita muito).
        ├── siconfi.py  # RREO + RGF (parametrizado por id_ente).
        ├── ibge.py     # População estimada (SIDRA).
        └── capag.py    # Lê os CSVs locais da CAPAG.
```

### Fluxo em runtime (navegador)

1. `index.html` usa os dados embutidos em `data.js` (`window.PI_DATA`); se ausentes, faz
   `fetch('data.json')`. Por isso o painel **funciona tanto por duplo-clique (`file://`)
   quanto servido por HTTP**.
2. Cada seção é desenhada por uma função `renderXxx`. Os gráficos usam **Chart.js** (CDN).

### Fluxo de build (Python, roda localmente)

`python scripts/build_pi.py`:
1. Lê os CSVs da CAPAG (`capag/`, `uf=PI`) → tabela + histórico.
2. Busca a população no IBGE (SIDRA, UF=22).
3. Busca no SICONFI (`id_ente=22`): RREO Anexo 01 (orçamento, investimento, correntes) e
   RGF Anexos 01/02/03/04/05 (pessoal, dívida, garantias, operações de crédito, caixa).
4. Calcula os KPIs derivados e escreve `data.json` **e** `data.js` na raiz.

Cada chamada de API é embrulhada em `safely(...)`: se a API falhar, a seção correspondente
fica `null` e **se auto-oculta** no painel — a página sempre renderiza.

---

## Fontes por indicador

| Campo | Fonte | Notas |
|---|---|---|
| Orçamento 2026 | SICONFI RREO 2026/2 — `TotalDespesas`, coluna DOTAÇÃO ATUALIZADA | id_ente=22 |
| RCL | SICONFI RGF Anexo 01 — `ReceitaCorrenteLiquidaLimiteLegal` | 2025/3º quad |
| Investimento / RCL | calc: investimento liquidado (RREO 2025/6) ÷ RCL (RGF) | |
| Nota CAPAG + histórico | CSVs locais `capag/` | atualização anual da STN |
| Caixa (KPI + série 2021–2025) | SICONFI RGF Anexo 05 (3º quad de cada ano) | disponibilidade líquida após RPNP |
| Endividamento (DCL, op. crédito, garantias) | SICONFI RGF Anexos 02/03/04 | período mais recente publicado |
| Art. 167-A | calc: despesa corrente empenhada ÷ receita corrente (RREO Anexo 01) | teto de 95% (EC 109/2021) |
| Pessoal / LRF | SICONFI RGF Anexo 01 (DTP) + limites legais da LRF | Executivo estadual: 49%/46,55%/44,1% |
| Ranking Investimento/RCL (27 UFs) | Siconfi/Tesouro | tabela estática em `build_pi.py` (`INVEST_RANKING`) |

> **Não incluído** (sem fonte aberta padronizada para o estado): benefícios tributários,
> riscos fiscais (Anexo XII do PLDO), PPPs e ranking de competitividade. Podem ser
> adicionados caso surja uma planilha-fonte do Piauí.

---

## Rodando / atualizando

```bash
# Dependências (uma vez)
pip install requests

# Atualizar os dados (rebuild do data.json + data.js)
python scripts/build_pi.py

# Ver localmente
python -m http.server 3000
# → http://localhost:3000
#   (ou simplesmente abra o index.html com duplo-clique)

# Publicar
git add -A && git commit -m "atualiza dados do Piauí" && git push
```

O GitHub Pages republica em ~30–90s após o push (branch `main`, raiz `/`). Para forçar
reload no navegador: `Ctrl+Shift+R`.

### Atualizar a CAPAG

Baixe o CSV anual em
[tesourotransparente.gov.br → CAPAG](https://www.tesourotransparente.gov.br/temas/estados-e-municipios/capacidade-de-pagamento-capag),
salve como `capag/capagdosestados{ANO}.csv` e rode `python scripts/build_pi.py`.

---

## Adaptando para outro estado

`scripts/build_pi.py` é parametrizado no topo por `UF` / `ID_ENTE` / `NOME`. Troque esses
três valores (e ajuste `INVEST_RANKING` e os textos de diagnóstico) para gerar o painel de
qualquer UF a partir das mesmas fontes.

---

## Fontes

- **SICONFI / Tesouro Nacional** — https://apidatalake.tesouro.gov.br/docs/siconfi/
- **CAPAG / Tesouro Transparente** — https://www.tesourotransparente.gov.br/temas/estados-e-municipios/capacidade-de-pagamento-capag
- **IBGE / SIDRA** — estimativas de população

Todas as cifras são em reais correntes. Formatação numérica em padrão brasileiro
(`.` milhar, `,` decimal). Copy e rótulos em pt-BR.
