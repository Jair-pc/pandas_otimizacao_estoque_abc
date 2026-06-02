# Otimização de Estoque — Curva ABC (Olist)

Classifica **32.951 SKUs** do e-commerce Olist em classes A, B, C usando a regra de Pareto da receita acumulada. O resultado prático: **descobrir que ~26% dos produtos respondem por 80% da receita** — e isso muda toda a estratégia de controle de estoque.

---

## Objetivo

E-commerce médio tem milhares de SKUs. Dar a mesma atenção pra todos é impossível e desperdício. A **curva ABC** é a forma clássica de priorizar:

| Classe | Receita Acumulada | Estratégia |
|---|---|---|
| **A** | até 80% | Controle apertado, estoque alto, reposição rápida, contagem semanal |
| **B** | 80% a 95% | Controle moderado, contagem mensal |
| **C** | 95% a 100% | Controle leve, contagem trimestral, calda longa |

Isso vem da **lei de Pareto** (80/20): poucos itens dominam a receita.

---

## Dataset

- **Fonte:** [Brazilian E-Commerce Public Dataset by Olist (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Arquivos usados:**
  - `olist_order_items_dataset.csv` — itens de pedido (SKU + preço)
  - `olist_orders_dataset.csv` — pedidos (filtra status `delivered`)
- **SKUs analisados:** 32.951

---

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Linguagem | Python 3.11+ |
| Análise | Pandas |
| Visualização (no portfólio) | Matplotlib (Dark Terminal) |

---

## Como rodar

```bash
git clone https://github.com/Jair-pc/pandas_otimizacao_estoque_abc.git
cd pandas_otimizacao_estoque_abc

# baixe os CSVs do Olist no Kaggle
# https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

pip install pandas
python analise_abc.py
```

---

## Resultados (números reais do dataset)

| Métrica | Valor |
|---|---|
| Total de SKUs | 32.951 |
| Pedidos analisados | só status `delivered` |
| **Classe A** | ~26% dos SKUs → 80% da receita |
| **Classe B** | ~15% dos SKUs → 15% da receita |
| **Classe C** | ~59% dos SKUs → 5% da receita |

> Reportei **26%** porque é o número real do dataset. Pareto literal seria 20% → 80%, mas a beleza da análise está em medir, não em decorar.

---

## Estrutura

```
.
├── analise_abc.py    # cálculo da curva ABC
├── README.md         # este arquivo
└── (olist_*.csv)     # datasets — baixar do Kaggle
```

---

## O que esse projeto demonstra

- Conhecimento do **princípio de Pareto** aplicado a varejo
- Pandas: `groupby` + `sort_values` + `cumsum` + `cut` (binning categórico)
- Decisão de filtrar só pedidos `delivered` (devoluções podem distorcer a curva)
- Leitura **honesta** do número real (26% em vez de fingir 20%)
- Saída pronta pra entrar num dashboard de estoque

---

## Autor

**Jair Pereira da Silva Júnior** — Analista de Dados
GitHub: [@Jair-pc](https://github.com/Jair-pc) · [Portfólio](https://github.com/Jair-pc/portfolio_site)
