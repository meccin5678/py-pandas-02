from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="売上ダッシュボード", page_icon="📊")

st.title("店舗売上ダッシュボード")

sales_path = Path(__file__).parent / "data" / "sales.csv"
sales = pd.read_csv(sales_path)

if sales.isna().any().any():
    st.warning("空欄のあるデータがあります。集計結果を確認してください。")

left, right = st.columns(2)

if left.button("支店ごとの合計値を出す"):
    st.session_state["result"] = "summary"

if right.button("10万円未満を抽出する"):
    st.session_state["result"] = "under_target"

if st.session_state.get("result") == "summary":
    st.subheader("支店ごとの売上合計")
    summary = sales.groupby("store", as_index=False)["sales_yen"].sum()
    summary = summary.sort_values("sales_yen", ascending=False)
    st.dataframe(summary, hide_index=True)
elif st.session_state.get("result") == "under_target":
    st.subheader("10万円未満の売上")
    under_target = sales[sales["sales_yen"] < 100000]
    st.dataframe(under_target, hide_index=True)

st.subheader("すべての売上データ")
st.dataframe(sales, hide_index=True)
