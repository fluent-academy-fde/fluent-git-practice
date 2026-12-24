# Git 11｜git merge: 修正を main に取り込む

マージは「**いまいるブランチに**、指定したブランチを取り込む」操作です。

1. `main` にいることと、これから入る変更を確かめます。

   ```bash
   git branch
   git diff main fix/notice
   ```

2. 取り込みます。

   ```bash
   git merge --ff-only fix/notice
   git log --oneline -3
   ```

**見るところ**: `Fast-forward` と表示され、`main` が `fix/notice` と同じコミットに進みます。`--ff-only` は、進めるだけで済まないときに何もせず止まる指定です。

## 確認

```bash
python3 check.py git-11
```

次: [Git 12](git-12.md)
