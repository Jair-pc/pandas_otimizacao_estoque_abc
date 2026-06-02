"""
Otimização de Estoque — Curva ABC (Olist)
=========================================

Classifica 32.951 SKUs do e-commerce Olist em classes A, B, C usando a regra de
Pareto da receita acumulada:
  - A: SKUs que somam até 80% da receita  → controle apertado, estoque alto
  - B: 80% a 95% da receita               → controle moderado
  - C: 95% a 100% da receita              → controle leve, calda longa

Dataset: Brazilian E-Commerce Olist (Kaggle)
  - olist_order_items_dataset.csv
  - olist_orders_dataset.csv
"""
from __future__ import annotations
import pandas as pd


def carregar(items_csv: str, orders_csv: str) -> pd.DataFrame:
    """Lê items + orders, mantém só pedidos entregues, devolve item + valor."""
    items = pd.read_csv(items_csv, usecols=["order_id", "product_id", "price"])
    orders = pd.read_csv(
        orders_csv, usecols=["order_id", "order_status"]
    )
    df = items.merge(orders, on="order_id", how="left")
    return df[df["order_status"] == "delivered"][["product_id", "price"]]


def curva_abc(df: pd.DataFrame) -> pd.DataFrame:
    """Retorna DataFrame por SKU com receita acumulada e classe A/B/C."""
    receita = (
        df.groupby("product_id")["price"]
        .sum()
        .sort_values(ascending=False)
        .reset_index(name="receita")
    )
    total = receita["receita"].sum()
    receita["pct_individual"] = receita["receita"] / total * 100
    receita["pct_acumulado"] = receita["pct_individual"].cumsum()
    receita["classe"] = pd.cut(
        receita["pct_acumulado"],
        bins=[0, 80, 95, 100.01],
        labels=["A", "B", "C"],
    )
    return receita


def resumo_classes(abc: pd.DataFrame) -> pd.DataFrame:
    """Tabela: quantos SKUs e quanta receita em cada classe."""
    total_skus = len(abc)
    total_receita = abc["receita"].sum()
    res = abc.groupby("classe", observed=True).agg(
        n_skus=("product_id", "count"),
        receita=("receita", "sum"),
    )
    res["pct_skus"] = (res["n_skus"] / total_skus * 100).round(1)
    res["pct_receita"] = (res["receita"] / total_receita * 100).round(1)
    return res


def main() -> None:
    df = carregar("olist_order_items_dataset.csv", "olist_orders_dataset.csv")
    abc = curva_abc(df)
    print(f"Total de SKUs: {len(abc):,}".replace(",", "."))
    print(f"Receita total: R$ {abc['receita'].sum():,.0f}\n")
    print("=== Resumo por classe ===")
    print(resumo_classes(abc).to_string())


if __name__ == "__main__":
    main()
