# Git 3｜git status: 2文字の記号を読む

1. いまの状態を短い形式で表示します。

   ```bash
   git status -s
   ```

   ` M config.json` と表示されます。**M が右の列**なので、まだステージに入っていない変更です。

2. ステージに入れて、もう一度表示します。

   ```bash
   git add config.json
   git status -s
   ```

   `M  config.json` に変わり、**M が左の列**に移りました。

3. ステージから外して、元の状態に戻します。編集した内容は消えません。

   ```bash
   git restore --staged config.json
   git status -s
   ```

**見るところ**: 左の列はステージ、右の列は作業ツリーの変更です。

次: [Git 4](git-04.md)
