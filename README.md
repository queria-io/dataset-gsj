# 産総研 地質調査総合センター

[20万分の1日本シームレス地質図V2](https://gbank.gsj.jp/seamless/) の全国一括シェープファイルをテーブルにしたデータセットです。

| テーブル | 内容 |
| --- | --- |
| `seamless_geology.units` | 地質の区分の多角形。凡例の形成時代・大区分・岩相つき |
| `seamless_geology.lines` | 断層などの線 |
| `seamless_geology.source_files` | 元にしたファイル |

出典：産総研地質調査総合センター、20万分の1日本シームレス地質図V2。[政府標準利用規約（第2.0版）](https://gbank.gsj.jp/seamless/agreement.html) に基づいて Queria が加工しています。

## 使い方

```sql
SELECT lithology, count(*) FROM gsj.seamless_geology.units GROUP BY ALL ORDER BY 2 DESC;
```

## ビルド

```bash
git clone https://github.com/queria-io/dataset-shared.git shared
uv sync
scripts/build.sh
```
