# GitHub 5｜git pull: 変更を手元に取り込む

`team/notes` にいる状態で実行します。

```bash
git pull --ff-only
cat notes.md
git log --oneline -2
```

**見るところ**: GitHub で足した行が、手元のファイルにも入りました。`--ff-only` は、手元に別のコミットがあるときに、混ぜずに止まる指定です。

## 確認

```bash
python3 check.py github-05
```

次: [GitHub 6](github-06.md)
