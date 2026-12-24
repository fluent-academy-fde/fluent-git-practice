# Git 5｜ステージング: 1つのファイルだけを選ぶ

1. `runbook.md` を開き、「確認して**くだい**」を「確認して**ください**」に直して保存します。
2. 2つのファイルが変わっていることを確かめます。

   ```bash
   git status -s
   ```

3. 設定の変更だけを選びます。

   ```bash
   git add config.json
   git status -s
   ```

**見るところ**: `config.json` の M は左の列、`runbook.md` の M は右の列です。次のコミットに入るのは `config.json` だけです。

## 確認

```bash
python3 check.py git-05
```

次: [Git 6](git-06.md)
