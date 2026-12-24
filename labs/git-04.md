# Git 4｜git diff: 変えた行を読む

1. 作業ツリーとステージを比べます。

   ```bash
   git diff
   ```

   - `-` で始まる行は変更前（30）、`+` で始まる行は変更後（60）です。
   - `retries` の行には印がありません。変わっていない行です。

2. ステージに入れて、もう一度比べます。

   ```bash
   git add config.json
   git diff
   git diff --cached
   ```

3. 次のラボのために、ステージから外します。編集した内容は消えません。

   ```bash
   git restore --staged config.json
   ```

**見るところ**: 2 の `git diff` には何も表示されません。変更が消えたのではなく、作業ツリーとステージが同じ内容になったためです。`--cached` を付けると、ステージと最後のコミットの差が表示されます。

次: [Git 5](git-05.md)
