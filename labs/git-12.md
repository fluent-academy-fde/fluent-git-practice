# Git 12｜競合の解消: 両方の変更を残す

サポート窓口に Chat を追加します。別の担当者も、同じ見出しに電話を追加していました。その変更は、clone したときに `origin/support/phone` という名前で一緒に届いています（`origin/` の意味は「GitHub 1」で学びます）。**両方の窓口を残す**のが、チームで決めた内容です。

1. ブランチを作って移動します。

   ```bash
   git switch -c support/chat
   ```

2. `runbook.md` の見出しを書き換えて保存し、コミットします。

   ```text
   ## サポート窓口: メール・Chat
   ```

   ```bash
   git commit -am "サポート窓口に Chat を追加"
   ```

   `nothing to commit` と表示されたら、保存できていません。保存してから、もう一度コミットしてください。

3. 担当者の変更を取り込みます。`CONFLICT` と表示されますが、故障ではありません。

   ```bash
   git merge origin/support/phone
   ```

4. `runbook.md` を開きます。`<<<<<<<` から `>>>>>>>` までを、次の1行に置き換えて保存します。

   ```text
   ## サポート窓口: メール・Chat・電話
   ```

5. 直したことを Git に伝え、マージを終わらせます。

   ```bash
   git add runbook.md
   git commit -m "Chat と電話の両方を窓口に残す"
   ```

6. `main` に取り込みます。

   ```bash
   git switch main
   git merge --ff-only support/chat
   ```

**見るところ**: 見出しには3つの窓口があります。離れた行にある電話の受付時間は、自動で入っています。

これで前半は終わりです。

## 確認

```bash
python3 check.py git-12
```

次: [GitHub の準備](github-00.md)
