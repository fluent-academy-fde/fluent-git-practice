# Git 2｜git clone: 複製に入る値を予想する

いま、作業ツリーは 60、コミットは 30 です。このリポジトリを clone すると、複製の値はどちらでしょうか。予想してから実行してください。

```bash
git clone . ../copy-test
cat ../copy-test/config.json
git -C ../copy-test log --oneline -3
```

**見るところ**: 複製の値は 30 です。clone で届くのは、コミットされた内容とその履歴です。

確かめたら、一つ上のフォルダーにできた `copy-test` は削除してかまいません。

次: [Git 3](git-03.md)
