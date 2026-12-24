# GitHub 1｜リモート: 手元と origin/main を比べる

1. ブランチを作って移動します。

   ```bash
   git switch -c practice/remote
   ```

2. `runbook.md` の「確認して**くだい**」を「確認して**ください**」に直して保存し、コミットします。

   ```bash
   git commit -am "手順書の誤字を直す"
   ```

3. `origin/main` にはなく、手元にだけあるコミットを表示します。

   ```bash
   git log --oneline origin/main..practice/remote
   ```

**見るところ**: いま作ったコミットが1つ表示されます。コミットしても `origin/main` は動きません。`origin/main` は、最後に取得した GitHub の状態です。

## 確認

```bash
python3 check.py github-01
```

次: [GitHub 2](github-02.md)
