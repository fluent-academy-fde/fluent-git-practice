# GitHub 4｜git fetch: 取り込まずに変更を見る

チームの人が GitHub 側で変更した場面を、自分で作ります。

1. 手元で `team/notes` に移動します。

   ```bash
   git switch team/notes
   ```

2. ブラウザーで自分の Fork を開き、ブランチを **`team/notes`** に切り替えます。`notes.md` の鉛筆のボタンを押し、最後に1行足して **Commit changes** を押します。
3. 手元で、変更を取得します。

   ```bash
   git fetch
   cat notes.md
   git diff team/notes origin/team/notes
   ```

**見るところ**: 手元の `notes.md` は変わっていません。`git diff` で、取り込む前に変更を読めます。

## 確認

```bash
python3 check.py github-04
```

次: [GitHub 5](github-05.md)
