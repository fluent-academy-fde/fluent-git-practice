# Git 9｜ブランチ: 修正用のブランチを作る

```bash
git branch fix/notice
git branch
git log --oneline -3
```

**見るところ**

- `git branch` の `*` は、いまいるブランチです。作っただけでは移動せず、`main` のままです。
- `git log` の1行目に、`main` と `fix/notice` が並んでいます。どちらも同じコミットを指しています。

## 確認

```bash
python3 check.py git-09
```

次: [Git 10](git-10.md)
