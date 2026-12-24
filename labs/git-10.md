# Git 10｜git switch: 修正をブランチだけに記録する

1. ブランチを切り替えます。

   ```bash
   git switch fix/notice
   ```

2. `runbook.md` の「毎朝の確認」の3番を、次のように書き換えて保存します。

   ```text
   3. 急ぎのものは30分以内に担当者に伝える。
   ```

3. コミットします。`-am` は、変更したファイルのステージとコミットをまとめて行う書き方です。

   ```bash
   git commit -am "急ぎの連絡に期限を決める"
   ```

4. `main` に戻り、`runbook.md` を開きます。

   ```bash
   git switch main
   ```

   `M runbook.md` と表示されたら、まだコミットしていません。`git switch fix/notice` で戻り、手順3を実行してください。

**見るところ**: `main` の3番は、元の文のままです。修正は `fix/notice` にだけあります。

## 確認

```bash
python3 check.py git-10
```

次: [Git 11](git-11.md)
