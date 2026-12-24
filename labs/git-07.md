# Git 7｜git commit: 目的ごとに2つに分ける

1. ステージに入っている設定の変更を記録します。

   ```bash
   git commit -m "応答を待つ時間を60秒に延ばす"
   ```

2. 残った手順書の変更を、別のコミットにします。

   ```bash
   git add runbook.md
   git diff --cached
   git commit -m "手順書の誤字を直す"
   ```

3. 結果を見ます。

   ```bash
   git status
   git log --oneline -3
   ```

**見るところ**: 目的の違う変更が、2つのコミットに分かれています。

## 確認

```bash
python3 check.py git-07
```

次: [Git 8](git-08.md)
