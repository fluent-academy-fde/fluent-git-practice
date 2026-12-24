# Git 8｜git log: 値を変えた理由を探す

`config.json` の `retries`（再試行の回数）は、いま 3 です。以前は別の値でした。**なぜ変えたのか**を履歴から探します。

1. `config.json` を変えたコミットだけを一覧にします。

   ```bash
   git log --oneline -- config.json
   ```

2. それらしいコミットの説明と差分を読みます。`識別子` は、左端の英数字に置き換えます。

   ```bash
   git show 識別子
   ```

**見るところ**: 差分には「何を」、コミットの説明には「なぜ」が残っています。

## 確認

```bash
python3 check.py git-08 識別子
```

次: [Git 9](git-09.md)
