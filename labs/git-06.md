# Git 6｜ステージ済みの差分: コミットに入る行を確かめる

1. 2つの差分を見比べます。

   ```bash
   git diff
   git diff --cached
   ```

   `git diff` には `runbook.md`、`--cached` には `config.json` が表示されます。

2. `config.json` の 60 を **90** に変えて保存し、`--cached` をもう一度実行します。

   ```bash
   git diff --cached
   ```

   表示は 60 のままです。ステージには、`git add` した時点の内容が入っています。

3. 作業ツリーを、ステージの内容（60）に戻します。**ステージに入れていない編集（90）は消え、元に戻せません。** Git 3 で使った `--staged` 付きのコマンドとは、働きが違います。

   ```bash
   git restore config.json
   cat config.json
   ```

## 確認

```bash
python3 check.py git-06
```

次: [Git 7](git-07.md)
