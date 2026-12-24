# GitHub 6｜git push: 修正を GitHub に送る

Issue に書いた件数の不具合を直します。

1. `main` から修正用のブランチを作ります。

   ```bash
   git switch main
   git switch -c fix/channel-count
   ```

2. `app.py` の `render` の中にある、次の行を探します。

   ```python
       lines = [title(rows)]
   ```

   かっこの中の `rows` だけを `shown` に書き換えて保存します。**行の先頭にある空白は消さないでください。** `rows` はすべての問い合わせ、`shown` は絞り込んだ問い合わせです。

   ```python
       lines = [title(shown)]
   ```

3. 動作を確かめて、コミットします。`python3 -m unittest` は、正しく動くかを確かめるプログラム（テスト）を実行するコマンドです。最後に `OK` と表示されれば成功です。

   ```bash
   python3 app.py chat
   python3 -m unittest
   git commit -am "絞り込んだ件数を見出しに表示する"
   ```

4. 送るコミットを確かめてから、このブランチだけを送ります。

   ```bash
   git log --oneline origin/main..HEAD
   git push -u origin fix/channel-count
   ```

**見るところ**: GitHub のブランチ一覧に `fix/channel-count` が増えています。`main` は変わっていません。

## 確認

```bash
python3 check.py github-06
```

次: [GitHub 7](github-07.md)
