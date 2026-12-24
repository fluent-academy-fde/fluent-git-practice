# GitHub 3｜git remote: 送り先を確かめる

1. いまのフォルダーの接続先を表示します。

   ```bash
   git remote -v
   ```

2. 前半で使ったフォルダーの接続先と比べます。フォルダー名が違うときは読み替えてください。

   ```bash
   git -C ../fluent-git-practice remote -v
   ```

**見るところ**: どちらも名前は `origin` ですが、URL が違います。後半のフォルダーの URL に、**自分のユーザー名**が入っていることを確かめてください。

次: [GitHub 4](github-04.md)
