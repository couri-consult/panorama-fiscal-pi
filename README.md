# Panorama Fiscal do Piauí

Painel de indicadores fiscais do estado do **Piauí** (2017–2026), a partir de **dados abertos
oficiais**: **SICONFI/Tesouro Nacional** (RREO + RGF + DCA, `id_ente=22`), os relatórios de
**CAPAG** da STN e o **IPCA** (BCB) para deflacionar.

Página estática única e **autocontida** (`index.html`): todos os dados, o CSS e o motor de
gráficos (SVG próprio, sem bibliotecas nem CDN) estão embutidos no arquivo. Abre por
duplo-clique (`file://`) ou servido por HTTP — sem build para exibir.

**🔗 Painel no ar:** https://couri-consult.github.io/panorama-fiscal-pi/

O painel tem 15 seções: resultado primário e corrente; composição da despesa; receitas;
valores reais e crescimento por componente; radiografia das inversões; investimento direto ×
ampliado; endividamento; decomposição da dívida/RCL; despesa com pessoal (LRF); limites de
endividamento; disponibilidade de caixa; CAPAG; tabela histórica; leitura crítica; e síntese.

---

## Destaques do Piauí

| Indicador | Valor | Leitura |
|---|---|---|
| Investimento / RCL | **~17%** | **1º lugar no Brasil** (2024); investimento real +216% desde 2017 |
| Dívida Consolidada Líquida | **71% da RCL** (2025) | abaixo do teto (200%), mas **em alta acelerada** (era 41% em 2017) |
| Operações de crédito | **15,4% da RCL** | **coladas no teto anual de 16%** — principal ponto de atenção |
| Despesa com pessoal | **37,8% da RCL** | saneada: caiu de ~48% (2017–2019, acima do prudencial) |
| Resultado primário | **déficit** | padrão de um Estado que se endivida para investir |
| Nota CAPAG | **B+** (2024–2025) | melhorou frente a "C" (2018/2020) |

Retrato-síntese: **um Estado pequeno e dependente de transferências (~64% da receita corrente)
que se alavancou de forma agressiva para investir** — investimento recorde no país, financiado
por operações de crédito, com dívida subindo rápido, mas ainda dentro dos limites legais.

---

## Estrutura do repositório

```
panorama-fiscal-pi/
├── index.html          # O painel (autocontido). Dados + CSS + JS/SVG inline.
├── capag/              # CSVs anuais da CAPAG (download manual do Tesouro), 2018–2025.
└── scripts/            # Pipeline de atualização
    ├── build.py        # Orquestrador: coleta, deflaciona e reembute os dados no index.html.
    ├── collect.py      # Baixa RREO/RGF do SICONFI (parametrizado por ente) → raw/.
    ├── process.py      # Consolida o dataset fiscal.
    ├── capag.py        # Extrai a série da CAPAG do estado dos CSVs em capag/.
    ├── deflate.py      # Deflaciona pelo IPCA (BCB SGS 433) e decompõe a dívida/RCL.
    └── inversoes.py    # Detalha as inversões financeiras por elemento (DCA-Anexo I-D).
```

O `index.html` **não depende** de nenhum outro arquivo em runtime — é totalmente
autossuficiente. Os scripts servem só para **regerar** os dados nele embutidos.

---

## Atualizar os dados

```bash
pip install requests            # uma vez

python scripts/build.py         # coleta SICONFI + IPCA, deflaciona e reembute no index.html

git commit -am "atualiza dados" # revise o painel antes
git push
```

`build.py` faz tudo: busca o IPCA no BCB, roda o pipeline do SICONFI (`ENTE=22`), gera as séries
(inclusive as deflacionadas, base = preços do último ano completo) e **substitui apenas os 4
blocos de dados** do `index.html`, preservando todo o texto e o layout. Arquivos transitórios
ficam em `scripts/_build/` (ignorado pelo git). O GitHub Pages republica ~30–90s após o push
(branch `main`, raiz `/`); force reload com `Ctrl+Shift+R`.

**Frequência das fontes:** RREO é bimestral, RGF é quadrimestral, IPCA é mensal, CAPAG é anual.
Vale reatualizar algumas vezes por ano.

### Atualizar a CAPAG (anual)

Baixe o CSV em
[tesourotransparente.gov.br → CAPAG](https://www.tesourotransparente.gov.br/temas/estados-e-municipios/capacidade-de-pagamento-capag),
salve como `capag/capagdosestados{ANO}.csv` e rode `python scripts/build.py`.

---

## Fontes por indicador

| Campo | Fonte |
|---|---|
| Receitas e despesas por natureza | SICONFI RREO Anexo 01 (realizada / liquidada) |
| RCL | SICONFI RREO Anexo 03 / RGF Anexo 01 (12 meses) |
| Resultado primário | SICONFI RREO Anexo 06 (acima da linha) |
| Dívida (DC, DCL) e % da RCL | SICONFI RGF Anexo 02 |
| Pessoal / LRF (DTP) | SICONFI RGF Anexo 01 (limites 44,1% / 46,55% / 49%) |
| Operações de crédito e garantias | SICONFI RGF Anexos 04 e 03 (limites 16% e 22%) |
| Disponibilidade de caixa | SICONFI RGF Anexo 05 |
| Inversões financeiras (detalhe) | SICONFI DCA-Anexo I-D, grupo 4.5 |
| Deflator (valores reais) | IPCA — BCB SGS série 433 (média anual) |
| Nota CAPAG + histórico | CSVs locais em `capag/` |

Cifras em reais correntes (salvo séries deflacionadas, marcadas "base 2025"); dados parciais de
2026 sinalizados no painel. Formatação em padrão brasileiro (`.` milhar, `,` decimal), pt-BR.

---

## Adaptar para outro estado

No topo de `scripts/build.py`, troque `ENTE` / `UF` / `NOME`. Todo o pipeline é parametrizado
por ente — o painel de São Paulo (`id_ente=35`) usa exatamente os mesmos scripts e o mesmo
motor de gráficos; muda apenas o texto analítico, específico de cada estado.

---

## Sincronia com o painel de SP

Este painel e o de **[São Paulo](https://github.com/couri-consult/panorama-fiscal-sp)**
compartilham o mesmo **motor** — o CSS e as funções de gráfico em JS são idênticos; só mudam os
**dados** e a **narrativa** de cada estado. Para não deixarem divergir sem querer, rode antes de
publicar mudanças no motor:

```bash
python scripts/comparar_paineis.py      # assume os dois repos lado a lado em projetos/
```

Ele extrai o motor dos dois `index.html` e avisa: *"motor IDÊNTICO ✅"* ou lista exatamente o que
divergiu (para você decidir se é motor — replicar no outro — ou conteúdo específico do estado).

---

## Fontes

- **SICONFI / Tesouro Nacional** — https://apidatalake.tesouro.gov.br/docs/siconfi/
- **CAPAG / Tesouro Transparente** — https://www.tesourotransparente.gov.br/temas/estados-e-municipios/capacidade-de-pagamento-capag
- **IPCA** — Banco Central do Brasil, série SGS 433
