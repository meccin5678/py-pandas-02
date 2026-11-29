# padas標準ライブラリをインポート、以後pdとして使用する
import pandas as pd

# 売上の元データを読み込む
sales = pd.read_csv("data/sales.csv")

# 店舗ごとの売上合計を計算し、売上が高い順に並べる
summary = sales.groupby("store", as_index=False)["sales_yen"].sum()
summary = summary.sort_values("sales_yen", ascending=False)

# 行番号を含めずに集計結果をCSVに保存する
summary.to_csv("data/summary.csv", index=True)
# 売上が10万円未満の行を抽出する
under_target = sales[sales["sales_yen"] < 100000]

# 抽出結果をCSVに保存する
under_target.to_csv("data/under_target.csv", index=False)
