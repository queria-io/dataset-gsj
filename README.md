# 産総研 地質調査総合センター

[20万分の1日本シームレス地質図V2](https://gbank.gsj.jp/seamless/) の全国一括シェープファイルをテーブルにしたデータセットです。

| テーブル | 内容 |
| --- | --- |
| `seamless_geology.units` | 地質の区分の多角形。凡例の形成時代・大区分・岩相つき |
| `seamless_geology.lines` | 地質の境界・断層・撓曲・海岸線などの線 |
| `seamless_geology.source_files` | 元にしたファイル |

出典：産総研地質調査総合センター、20万分の1日本シームレス地質図V2。[政府標準利用規約（第2.0版）](https://gbank.gsj.jp/seamless/agreement.html) に基づいて Queria が加工しています。

## 使い方

```sql
SELECT lithology, count(*) FROM gsj.seamless_geology.units GROUP BY ALL ORDER BY 2 DESC;
```

## ライセンス

このリポジトリのコードのライセンスは [MIT](LICENSE.md) です。データには適用されません。データの利用条件は、出典の説明を確認してください。
