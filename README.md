# Git / GitHub 練習用リポジトリ

講義の「ラボで確認しましょう」で使う、小さな問い合わせ一覧アプリです。1つの講義で1つの操作を、動画を止めながら手元で試します。

前半と後半で、別のフォルダーを使います。どちらも上から順に進めてください。前のラボの状態を次で使います。

## 前半: Git（自分のPCだけで進めます）

| ラボ | すること |
| --- | --- |
| [準備](labs/git-00.md) | 練習用のファイルを用意する |
| [Git 1](labs/git-01.md) | リポジトリ: 保存とコミットの違いを見る |
| [Git 2](labs/git-02.md) | git clone: 複製に入る値を予想する |
| [Git 3](labs/git-03.md) | git status: 2文字の記号を読む |
| [Git 4](labs/git-04.md) | git diff: 変えた行を読む |
| [Git 5](labs/git-05.md) | ステージング: 1つのファイルだけを選ぶ |
| [Git 6](labs/git-06.md) | ステージ済みの差分: コミットに入る行を確かめる |
| [Git 7](labs/git-07.md) | git commit: 目的ごとに2つに分ける |
| [Git 8](labs/git-08.md) | git log: 値を変えた理由を探す |
| [Git 9](labs/git-09.md) | ブランチ: 修正用のブランチを作る |
| [Git 10](labs/git-10.md) | git switch: 修正をブランチだけに記録する |
| [Git 11](labs/git-11.md) | git merge: 修正を main に取り込む |
| [Git 12](labs/git-12.md) | 競合の解消: 両方の変更を残す |

## 後半: GitHub（自分の Fork で進めます）

| ラボ | すること |
| --- | --- |
| [準備](labs/github-00.md) | Fork して、自分の Fork を clone する |
| [GitHub 1](labs/github-01.md) | リモート: 手元と origin/main を比べる |
| [GitHub 2](labs/github-02.md) | Issue: 不具合を再現できるように書く |
| [GitHub 3](labs/github-03.md) | git remote: 送り先を確かめる |
| [GitHub 4](labs/github-04.md) | git fetch: 取り込まずに変更を見る |
| [GitHub 5](labs/github-05.md) | git pull: 変更を手元に取り込む |
| [GitHub 6](labs/github-06.md) | git push: 修正を GitHub に送る |
| [GitHub 7](labs/github-07.md) | プルリクエスト: base と compare を選ぶ |
| [GitHub 8](labs/github-08.md) | PRの説明: 目的から未確認の点まで書く |
| [GitHub 9](labs/github-09.md) | 差分レビュー: 説明にない変更を見つける |
| [GitHub 10](labs/github-10.md) | レビューへの対応: 指摘された行だけを直す |
| [GitHub 11](labs/github-11.md) | チェック結果: 失敗したテストを読む |
| [GitHub 12](labs/github-12.md) | 競合の解消: プルリクエストの競合を直す |

## できたか確かめる

ラボに「確認」があるときは、ラボの名前を付けて実行します。足りないところが表示されます。状態を読むだけで、ファイルや履歴は変更しません。

```bash
python3 check.py git-05
```

Windows では Git Bash を使い、`python3` を `py` に読み替えてください。

## 困ったとき

- **長い表示から戻れない**: `q` を押します。
- **コミットの説明を書く画面（vim）が開いた**: `Esc` を押し、`:wq` と入力して Enter を押すと、そのままの説明で保存して終わります。
- **マージを途中でやめたい**: `git merge --abort` を実行します。
- **やり直したい**: 前半は、別の場所に clone し直せば最初の状態に戻ります。後半は、GitHub で**自分の Fork** を削除し、手元の `my-fork` フォルダーも削除してから、[準備](labs/github-00.md) をやり直します。Fork に作った Issue とプルリクエストも消えます。削除の画面で、名前が `自分のユーザー名/fluent-git-practice` であることを確かめてください。

アプリに出てくる会社、人、問い合わせはすべて架空のものです。
