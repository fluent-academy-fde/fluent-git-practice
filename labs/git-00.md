# Git の準備

Git と Python 3.9 以上を使います。ターミナルで次を実行し、どちらもバージョンが表示されることを確かめます。

```bash
git --version
python3 --version
```

1. このページの上にある **Code** を押し、HTTPS の URL をコピーします。
2. 練習用のファイルを用意します。`clone` の意味は「Git 2」で学びます。

   ```bash
   git clone コピーしたURL fluent-git-practice
   cd fluent-git-practice
   ```

3. コミットに残す名前とメールアドレスを設定します。前半のコミットは自分のPCの中だけに残ります。

   ```bash
   git config user.name "表示したい名前"
   git config user.email "メールアドレス"
   ```

4. アプリを動かします。「問い合わせ一覧（12件）」と表示されれば準備完了です。

   ```bash
   python3 app.py
   ```

## 確認

```bash
python3 check.py git-00
```

次: [Git 1](git-01.md)
