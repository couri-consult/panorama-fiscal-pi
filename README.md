# Panorama Fiscal do Piauí

Painel de indicadores fiscais do estado do **Piauí**, montado a partir de **dados abertos
oficiais**: o **SICONFI/Tesouro Nacional** (RREO + RGF, `id_ente=22`) e os relatórios de
**CAPAG** da STN. Página estática única e **autocontida** (`index.html`): todos os dados,
o CSS e o motor de gráficos (SVG próprio, sem bibliotecas externas) estão embutidos no
próprio arquivo — abre por duplo-clique (`file://`) ou servido por HTTP, sem build.

**🔗 Painel no ar:** https://couri-consult.github.io/panorama-fiscal-pi/

> **Atualização (ago/2026):** o `index.html` passou a ser a **versão detalhada** do painel
> (15 seções: valores reais deflacionados pelo IPCA, crescimento por componente,
> decomposição da dívida/RCL, radiografia das inversões, investimento direto × ampliado,
> limites da LRF, CAPAG, leitura crítica e síntese). A versão anterior — modular, com
> `data.json` + Chart.js — foi preservada em **[`index-antigo.html`](index-antigo.html)**.

---

## Destaques do Piauí (2025)

| Indicador | Valor | Leitura |
|---|---|---|
| Investimento / RCL | **~17,0%** | **1º lugar no Brasil** (2024) — investimento público direto real +216% desde 2017 |
| Nota CAPAG | **B+** | consolidada 2024–2025; melhorou frente a "C" (2018/2020) |
| Despesa com pessoal | **37,8% da RCL** | saneada: caiu de ~48% (2017–2019, acima do prudencial) para folga confortável |
| Dívida Consolidada Líquida | **71% da RCL** | ainda abaixo do teto de 200%, mas **em alta acelerada** (era 41% em 2017) |
| Operações de crédito | **15,4% da RCL** | **coladas no teto anual de 16%** do Senado — principal ponto de atenção |
| Resultado primário | **déficit** | negativo em vários anos — padrão de um Estado que se endivida para investir |

Retrato-síntese: **um Estado pequeno e dependente de transferências (~64% da receita
corrente) que se alavancou de forma agressiva para investir** — investimento recorde no
país, financiado por operações de crédito, com dívida subindo rápido, mas ainda dentro dos
limites legais e com o pessoal saneado.

---

## Estrutura do repositório

```
panorama-fiscal-pi/
├── index.html          # Painel atual (detalhado, autocontido). Dados + CSS + JS/SVG inline.
├── index-antigo.html   # Versão anterior (modular): lê data.json e usa Chart.js (CDN).
├── data.json           # Dados da versão anterior. Gerado por scripts/build_pi.py.
├── data.js             # window.PI_DATA = {...} — cópia p/ abrir a versão anterior via file://.
├── styles/tokens.css   # Design tokens da versão anterior.
├── capag/              # CSVs anuais da CAPAG (download manual do Tesouro), 2018–2025.
└── scripts/            # Pipeline da versão anterior (build_pi.py, loaders/, transforms.py).
```

- **`index.html` (atual)** não depende de `data.json`, `data.js`, `styles/`, `scripts/` nem
  de CDN — é totalmente autossuficiente. É só abrir/servir o arquivo.
- **`index-antigo.html`** continua funcionando com os arquivos modulares (`data.json` etc.)
  e o `scripts/build_pi.py`.

---

## Como atualizar os dados

O painel atual (`index.html`) tem os dados **embutidos**; para regerá-los usa-se um pipeline
parametrizado por ente (SICONFI RREO Anexos 01/03/06 + RGF Anexos 01–05, DCA-Anexo I-D para
inversões, IPCA da série 433 do BCB para deflacionar, e os CSVs da CAPAG). Esse pipeline vive
no projeto irmão `panorama-fiscal-sp/data/` (scripts `collect.py`, `process.py`, `capag.py`,
`deflate.py`, `inversoes.py`), executado com `ENTE=22 UF=PI`. O `index.html` é então
remontado embutindo os JSON gerados.

> A versão anterior (`index-antigo.html`) continua sendo atualizada por
> `python scripts/build_pi.py`, que reescreve `data.json` + `data.js`.

### Publicar

```bash
git add -A && git commit -m "atualiza painel do Piauí" && git push
```

O GitHub Pages republica em ~30–90s após o push (branch `main`, raiz `/`). Para forçar
reload no navegador: `Ctrl+Shift+R`.

### Atualizar a CAPAG

Baixe o CSV anual em
[tesourotransparente.gov.br → CAPAG](https://www.tesourotransparente.gov.br/temas/estados-e-municipios/capacidade-de-pagamento-capag),
salve como `capag/capagdosestados{ANO}.csv` e regere os dados.

---

## Fontes por indicador (painel atual)

| Campo | Fonte | Notas |
|---|---|---|
| Receitas e despesas por natureza | SICONFI RREO Anexo 01 | realizada (receita) / liquidada (despesa), id_ente=22 |
| RCL | SICONFI RREO Anexo 03 / RGF Anexo 01 | últimos 12 meses |
| Resultado primário | SICONFI RREO Anexo 06 | valor oficial "acima da linha" |
| Dívida (DC, DCL), % da RCL | SICONFI RGF Anexo 02 | saldo ao fim do período |
| Pessoal / LRF (DTP) | SICONFI RGF Anexo 01 | Executivo estadual: limites 44,1% / 46,55% / 49% |
| Operações de crédito e garantias | SICONFI RGF Anexos 04 e 03 | limites de 16% e 22% da RCL |
| Disponibilidade de caixa | SICONFI RGF Anexo 05 | bruta e líquida |
| Inversões financeiras (detalhe) | SICONFI DCA-Anexo I-D, grupo 4.5 | por elemento de despesa |
| Deflator (valores reais) | IPCA — BCB SGS série 433 | média anual, base 2025 |
| Nota CAPAG + histórico | CSVs locais `capag/` | atualização anual da STN |

Cifras em reais correntes (salvo séries deflacionadas, marcadas como "base 2025"); dados
parciais de 2026 sinalizados no painel. Formatação numérica em padrão brasileiro
(`.` milhar, `,` decimal), copy em pt-BR.

---

## Adaptando para outro estado

Todo o pipeline em `panorama-fiscal-sp/data/` é parametrizado por ente (`ENTE`, `UF`,
`DATADIR`, `FISCAL_JSON`, `CAPAG_JSON`). O painel de São Paulo (id_ente=35) usa exatamente os
mesmos scripts e o mesmo motor de gráficos — muda apenas o texto analítico, que é específico
de cada estado.

---

## Fontes

- **SICONFI / Tesouro Nacional** — https://apidatalake.tesouro.gov.br/docs/siconfi/
- **CAPAG / Tesouro Transparente** — https://www.tesourotransparente.gov.br/temas/estados-e-municipios/capacidade-de-pagamento-capag
- **IPCA (deflator)** — Banco Central, série SGS 433
