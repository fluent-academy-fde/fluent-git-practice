# GitHub 12｜競合の解消: プルリクエストの競合を直す

電話の窓口を追加する変更が、先に `main` に入ります。そのあとで、Chat を追加するプルリクエストを出します。

1. 自分の Fork で、`support/phone` を `main` に取り込むプルリクエストを作り、取り込みます。base repository は**自分の Fork** です。
2. 続けて、`support/chat` を `main` に取り込むプルリクエストを作ります。**ここでも base repository が自分の Fork であることを確かめてください。** 競合があり、取り込めないと表示されます。
3. 手元で、Chat を追加したブランチに移動します。

   ```bash
   git fetch
   git switch support/chat
   ```

4. 手元で、`main` の新しい変更を作業ブランチに取り込みます。

   ```bash
   git merge origin/main
   ```

5. `runbook.md` の `<<<<<<<` から `>>>>>>>` までを、両方の窓口が入った1行に置き換えます。

   ```text
   ## サポート窓口: メール・Chat・電話
   ```

   ```bash
   git add runbook.md
   python3 -m unittest
   git commit -m "Chat と電話の両方を窓口に残す"
   git diff origin/main
   git push
   ```

   `git diff origin/main` に出るのが、見出しに Chat が加わった変更だけなら、正しく直せています。

6. プルリクエストに、どう直したかと、もう一度見てほしいことを書きます。競合の表示が消えたら、取り込みます。
7. 最後に、手元の `main` を最新にします。

   ```bash
   git switch main
   git pull --ff-only
   ```

**見るところ**: `python3 app.py chat` の見出しは4件で、最後に内訳が表示されます。プルリクエストで取り込んだ変更が、すべて手元の `main` にも入りました。GitHub 1 の誤字の修正と、GitHub 4 のメモは、別のブランチに残っています。

これで後半も終わりです。

## 確認

```bash
python3 check.py github-12
```
