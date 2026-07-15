window.PI_DATA = {
  "_meta": {
    "uf": "PI",
    "nome": "Piauí",
    "id_ente": 22,
    "updated_at": "2026-07-15T19:53:54",
    "rreo_current_period": "2026/2",
    "rreo_closed_period": "2025/6",
    "rgf_period": "2025/3",
    "divida_rgf_period": "2026/1",
    "populacao_year": 2024,
    "populacao": 3375646,
    "capag_nota_consolidada": "B+",
    "raw_siconfi": {
      "rreo_current": {
        "orcamento_total_dotacao": 29839280308.54,
        "investimento_liquidado": 1212277471.03,
        "receita_impostos_realizada": 2258351793.31
      },
      "rreo_closed": {
        "orcamento_total_dotacao": 32409830111.61,
        "investimento_liquidado": 3192024671.69,
        "receita_impostos_realizada": 6388518032.6
      },
      "rreo_correntes": {
        "receita_corrente": 19568651527.29,
        "despesa_corrente_empenhada": 18192533067.77
      },
      "rgf_dtp": {
        "rcl": 18732289115.6,
        "rcl_ajustada": 18659063456.64,
        "despesa_pessoal_total": null,
        "pct_pessoal_rcl_ajustada": 37.8
      },
      "rgf_caixa": {
        "caixa_liquido_total": 1087624987.44,
        "caixa_liquido_nao_vinculado": 137803819.97
      },
      "rgf_dcl": {
        "dcl": 12843933175.86,
        "dc": 16997914853.39,
        "rcl": 19710023460.7,
        "rcl_ajustada": 19695114338.96,
        "dcl_rcl_pct": 65.21,
        "dc_rcl_pct": 86.31,
        "limite_senado": 39390228677.92,
        "limite_alerta": 35451205810.13
      },
      "rgf_garantias": {
        "garantias_total": null,
        "rcl_ajustada": 19695114338.96,
        "garantias_rcl_pct": null,
        "limite_senado": 4332925154.57,
        "limite_alerta": 3899632639.11
      },
      "rgf_oper_credito": {
        "oper_credito_total": 2091608532.89,
        "oper_credito_pct": 10.62,
        "rcl_ajustada": 19695114338.96,
        "limite_senado": 3151218294.23,
        "limite_pct": 16,
        "limite_alerta_pct": 14.4,
        "aro_limite": 1378658003.73
      }
    },
    "sources": {
      "capag": "csv-local",
      "capag_historico": "csv-local",
      "kpi.orcamento_pi": "siconfi-rreo-atual",
      "kpi.rcl": "siconfi-rgf",
      "kpi.investimento_rcl": "siconfi-rreo+rgf",
      "kpi.capag": "csv-local",
      "kpi.caixa": "siconfi-rgf-anexo05",
      "pessoal.atual_pct": "siconfi-rgf",
      "pessoal.rcl_bi": "siconfi-rgf",
      "caixa": "siconfi-rgf-anexo05",
      "endividamento": "siconfi-rgf-anexo02-03-04",
      "art_167a": "siconfi-rreo-anexo01-calc"
    }
  },
  "kpis": [
    {
      "chave": "orcamento_pi",
      "valor_bilhoes": "R$ 29,8 bi",
      "sub": "Dotação atualizada 2026 (RREO 2º bim)",
      "cor": "blue"
    },
    {
      "chave": "rcl",
      "valor_bilhoes": "R$ 18,7 bi",
      "sub": "RGF 2025/3º quad",
      "cor": "green"
    },
    {
      "chave": "investimento_rcl",
      "valor_bilhoes": "17,0%",
      "sub": "1º lugar no Brasil",
      "cor": "green"
    },
    {
      "chave": "capag",
      "valor_bilhoes": "B+",
      "sub": "Nota consolidada 2025",
      "cor": "amber"
    },
    {
      "chave": "caixa",
      "valor_bilhoes": "R$ 1088 mi",
      "sub": "Disponibilidade líquida — dez/2025",
      "cor": "amber"
    }
  ],
  "investimentos": [
    {
      "estado": "PI",
      "pct": 17.0,
      "ranking": 1,
      "destaque": "green"
    },
    {
      "estado": "ES",
      "pct": 14.8,
      "ranking": 2,
      "destaque": null
    },
    {
      "estado": "MA",
      "pct": 14.0,
      "ranking": 3,
      "destaque": null
    },
    {
      "estado": "PA",
      "pct": 13.3,
      "ranking": 4,
      "destaque": null
    },
    {
      "estado": "GO",
      "pct": 12.6,
      "ranking": 5,
      "destaque": null
    },
    {
      "estado": "PB",
      "pct": 12.1,
      "ranking": 6,
      "destaque": null
    },
    {
      "estado": "MT",
      "pct": 12.1,
      "ranking": 7,
      "destaque": null
    },
    {
      "estado": "MS",
      "pct": 11.2,
      "ranking": 8,
      "destaque": null
    },
    {
      "estado": "BA",
      "pct": 10.7,
      "ranking": 9,
      "destaque": null
    },
    {
      "estado": "CE",
      "pct": 10.5,
      "ranking": 10,
      "destaque": null
    },
    {
      "estado": "SC",
      "pct": 9.9,
      "ranking": 11,
      "destaque": null
    },
    {
      "estado": "AL",
      "pct": 9.4,
      "ranking": 12,
      "destaque": null
    },
    {
      "estado": "PE",
      "pct": 9.2,
      "ranking": 13,
      "destaque": null
    },
    {
      "estado": "PR",
      "pct": 8.4,
      "ranking": 14,
      "destaque": null
    },
    {
      "estado": "AP",
      "pct": 7.5,
      "ranking": 15,
      "destaque": null
    },
    {
      "estado": "SE",
      "pct": 6.5,
      "ranking": 16,
      "destaque": null
    },
    {
      "estado": "MG",
      "pct": 5.9,
      "ranking": 17,
      "destaque": null
    },
    {
      "estado": "AC",
      "pct": 5.5,
      "ranking": 18,
      "destaque": null
    },
    {
      "estado": "RJ",
      "pct": 5.4,
      "ranking": 19,
      "destaque": null
    },
    {
      "estado": "DF",
      "pct": 4.7,
      "ranking": 20,
      "destaque": null
    },
    {
      "estado": "TO",
      "pct": 4.6,
      "ranking": 21,
      "destaque": null
    },
    {
      "estado": "SP",
      "pct": 4.4,
      "ranking": 22,
      "destaque": null
    },
    {
      "estado": "AM",
      "pct": 4.3,
      "ranking": 23,
      "destaque": null
    },
    {
      "estado": "RS",
      "pct": 3.6,
      "ranking": 24,
      "destaque": null
    },
    {
      "estado": "RO",
      "pct": 3.6,
      "ranking": 25,
      "destaque": null
    },
    {
      "estado": "RR",
      "pct": 3.4,
      "ranking": 26,
      "destaque": null
    },
    {
      "estado": "RN",
      "pct": 3.1,
      "ranking": 27,
      "destaque": null
    },
    {
      "estado": "Média BR",
      "pct": 8.4,
      "ranking": "",
      "destaque": "media"
    }
  ],
  "caixa": [
    {
      "ano": "2021",
      "caixa_liquido": 2473041239.9,
      "nao_vinculado": 984116003.45
    },
    {
      "ano": "2022",
      "caixa_liquido": 937176902.79,
      "nao_vinculado": 334256051.7
    },
    {
      "ano": "2023",
      "caixa_liquido": 1546841621.42,
      "nao_vinculado": 225808032.15
    },
    {
      "ano": "2024",
      "caixa_liquido": 1252800805,
      "nao_vinculado": 222478976.32
    },
    {
      "ano": "2025",
      "caixa_liquido": 1087624987.44,
      "nao_vinculado": 137803819.97
    }
  ],
  "capag": [
    {
      "indicador": "Endividamento (% da RCL)",
      "nota": "B",
      "badge": "amber",
      "valor": "76,71%",
      "obs": "",
      "conceito": "Mede a dívida consolidada do estado em relação à receita corrente líquida. Quanto menor, melhor. Abaixo de 60% da RCL = nota A."
    },
    {
      "indicador": "Poupança Corrente (Despesa/Receita)",
      "nota": "B",
      "badge": "amber",
      "valor": "91,99%",
      "obs": "",
      "conceito": "Mede quanto das receitas correntes é consumido pelas despesas correntes. Acima de 95% significa que o estado gasta quase tudo que arrecada só para se manter, sem sobrar para investir."
    },
    {
      "indicador": "Liquidez Relativa (Dívida/RCL)",
      "nota": "B",
      "badge": "amber",
      "valor": "3,13%",
      "obs": "",
      "conceito": "Mede se o estado tem recursos disponíveis em caixa para honrar suas obrigações de curto prazo. Entre 0% e 5% = nota B."
    }
  ],
  "capag_historico": [
    {
      "ano": "2018",
      "endividamento": "ND",
      "poupanca": "ND",
      "liquidez": "ND",
      "consolidado": "C"
    },
    {
      "ano": "2019",
      "endividamento": "B",
      "poupanca": "B",
      "liquidez": "A",
      "consolidado": "B"
    },
    {
      "ano": "2020",
      "endividamento": "A",
      "poupanca": "C",
      "liquidez": "C",
      "consolidado": "C"
    },
    {
      "ano": "2021",
      "endividamento": "A",
      "poupanca": "B",
      "liquidez": "A",
      "consolidado": "B"
    },
    {
      "ano": "2022",
      "endividamento": "B",
      "poupanca": "A",
      "liquidez": "A",
      "consolidado": "B"
    },
    {
      "ano": "2023",
      "endividamento": "B",
      "poupanca": "B",
      "liquidez": "A",
      "consolidado": "B"
    },
    {
      "ano": "2024",
      "endividamento": "B",
      "poupanca": "B",
      "liquidez": "B",
      "consolidado": "B+"
    },
    {
      "ano": "2025",
      "endividamento": "B",
      "poupanca": "B",
      "liquidez": "B",
      "consolidado": "B+"
    }
  ],
  "pessoal": [
    {
      "chave": "alerta_pct",
      "valor": 44.1
    },
    {
      "chave": "prudencial_pct",
      "valor": 46.55
    },
    {
      "chave": "maximo_pct",
      "valor": 49.0
    },
    {
      "chave": "atual_pct",
      "valor": 37.8
    },
    {
      "chave": "rcl_bi",
      "valor": 18.73
    }
  ],
  "endividamento": {
    "periodo": "2026/1",
    "rcl_ajustada": 19695114338.96,
    "dc": 16997914853.39,
    "dc_pct": 86.31,
    "limites": [
      {
        "chave": "dcl",
        "nome": "Dívida Consolidada Líquida (DCL)",
        "valor": 12843933175.86,
        "pct": 65.21,
        "limite_pct": 200,
        "alerta_pct": 180,
        "limite_valor": 39390228677.92,
        "norma": "Res. SF 40/2001, art. 3º"
      },
      {
        "chave": "oper_credito",
        "nome": "Operações de crédito (no exercício)",
        "valor": 2091608532.89,
        "pct": 10.62,
        "limite_pct": 16,
        "alerta_pct": 14.4,
        "limite_valor": 3151218294.23,
        "norma": "Res. SF 43/2001, art. 7º, I"
      }
    ]
  },
  "art_167a": {
    "periodo": "2025 (exercício)",
    "receita_corrente": 19568651527.29,
    "despesa_corrente": 18192533067.77,
    "pct": 93.0,
    "limite_pct": 95,
    "base_despesa": "empenhada"
  }
};
