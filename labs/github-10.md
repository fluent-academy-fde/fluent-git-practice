# GitHub 10｜レビューへの対応: 指摘された行だけを直す

今度は、変更した担当者の立場で直します。見出しの変更は意図したものではありませんでした。

1. ブランチに移動します。

   ```bash
   git switch review/summary
   ```

2. `app.py` の `HEADING` を「問い合わせ一覧」に戻します。**内訳の表示は残します。**
3. 見出しだけが変わったことを確かめ、コミットして送ります。

   ```bash
   git diff
   python3 -m unittest
   git commit -am "見出しを問い合わせ一覧に戻す"
   git push
   ```

4. プルリクエストのコメントに、何を直したかを返信します。

**見るところ**: 新しいコミットが、同じプルリクエストに加わりました。

## 確認

```bash
python3 check.py github-10
```

次: [GitHub 11](github-11.md)
