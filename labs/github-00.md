# GitHub の準備

後半は、GitHub にある自分用のコピー（Fork）で進めます。前半のフォルダーはそのまま残し、新しいフォルダーを使います。

1. GitHub にログインし、元のリポジトリのページで **Fork** を押します。**「Copy the `main` branch only」のチェックを外して**から作成します。
2. 自分の Fork で、2つの機能を有効にします。Fork では最初は止まっています。
   - **Settings → General → Features** の **Issues** にチェックを入れる
   - **Actions** タブを開き、有効にするボタンを押す
3. [GitHub CLI](https://cli.github.com/) を入れて、ログインします。

   ```bash
   gh auth login
   ```

   質問には次のように答えます（順番はバージョンによって変わります）。最後に、表示されたコードをブラウザーに入力します。

   - 接続先: `GitHub.com`
   - 接続の方法: `HTTPS`
   - `Authenticate Git with your GitHub credentials?`: **Yes**（この設定で `git push` ができるようになります）
   - ログインの方法: `Login with a web browser`

   Windows では、gh を入れたあとに Git Bash を開き直し、`winpty gh auth login` と入力します。先頭に `winpty` がないと、選択肢を選べないことがあります。

4. 前半のフォルダーの外に移動し、**自分の Fork** を clone します。

   ```bash
   cd ..
   git clone https://github.com/自分のユーザー名/fluent-git-practice.git my-fork
   cd my-fork
   ```

5. 名前とメールアドレスを設定します。**後半のコミットは公開されます。**

   普段のアドレスを出したくないときは、先に GitHub の右上の**プロフィール画像 → Settings → Emails**（リポジトリの Settings とは別の画面です）で、**Keep my email addresses private** を有効にします。GitHub の画面で行う編集やマージにも、普段のアドレスが使われなくなります。同じ画面に表示される `…@users.noreply.github.com` を、下のメールアドレスに入れてください。

   ```bash
   git config user.name "表示したい名前"
   git config user.email "メールアドレス"
   ```

## 確認

```bash
python3 check.py github-00
```

次: [GitHub 1](github-01.md)
