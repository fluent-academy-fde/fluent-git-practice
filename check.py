"""ラボができているかを確かめる。状態を読むだけで、ファイルや履歴は変更しない。

python3 check.py git-05
python3 check.py git-08 識別子
"""
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROBE = """
import app
rows = app.load()
print(app.render(rows).splitlines()[0])
print(app.render(rows, "chat").splitlines()[0])
print(app.render(rows).splitlines()[-1])
"""


class NotYet(Exception):
    """まだできていない。説明は、次に何をすればよいか。"""


def git(*args, raw=False):
    done = subprocess.run(["git", "--no-pager", *args], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode:
        return None
    return done.stdout if raw else done.stdout.decode("utf-8", "replace").strip()


def need(ok, message):
    if not ok:
        raise NotYet(message)


def commit(name):
    return git("rev-parse", "--verify", "--quiet", name + "^{commit}")


def branch(name):
    found = commit("refs/heads/" + name)
    need(found, f"ブランチ {name} が見つかりません。名前を git branch で確かめてください。")
    return found


def remote(name):
    found = commit("refs/remotes/origin/" + name)
    need(found, f"origin/{name} が見つかりません。push したか、git branch -r で確かめてください。")
    return found


def contains(new, old):
    return git("merge-base", "--is-ancestor", old, new) is not None


def start():
    """練習を始めたときの main。このファイルを追加したコミットを目印にする。"""
    found = git("log", "--all", "--diff-filter=A", "--format=%H", "--", "check.py")
    need(found, "練習用の履歴が見つかりません。git clone したフォルダーの中で実行してください。")
    return found.split()[-1]


def text(ref, path):
    return git("show", f"{ref}:{path}") or ""


def files(ref):
    return (git("diff-tree", "--no-commit-id", "--name-only", "-r", ref) or "").split()


def config(ref):
    try:
        return json.loads(text(ref, "config.json"))
    except ValueError:
        raise NotYet("config.json を読めません。カンマや引用符が消えていないか確かめてください。")


def saved():
    need(not git("status", "--porcelain"), "まだコミットしていない変更があります。git status で確かめてください。")


def outside(ref, code):
    """そのコミットのファイルを一時フォルダーに取り出して、Python を動かす。"""
    with tempfile.TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", ref, raw=True))) as archive:
            for member in archive.getmembers():
                if member.isfile() and not member.name.startswith(("/", "..")):
                    target = Path(folder, member.name)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(archive.extractfile(member).read())
        done = subprocess.run([sys.executable, *code], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"})
        return done.returncode, done.stdout.decode("utf-8", "replace").splitlines()


def shown(ref):
    code, lines = outside(ref, ["-c", PROBE])
    need(code == 0 and len(lines) == 3, "app.py がエラーで止まります。python3 app.py を実行して確かめてください。")
    return lines


def tests(ref):
    need(outside(ref, ["-m", "unittest"])[0] == 0, "テストが失敗します。python3 -m unittest を実行して確かめてください。")


def heading(ref):
    return next((line for line in text(ref, "runbook.md").splitlines() if line.startswith("## サポート窓口")), "")


def unmerged():
    need(not commit("MERGE_HEAD"), "マージの途中です。競合を直して git add し、git commit で終わらせてください。")


def here(path):
    try:
        return (ROOT / path).read_text(encoding="utf-8")
    except FileNotFoundError:
        raise NotYet(f"{path} が見つかりません。消してしまったときは git restore --staged --worktree {path} で戻せます。")


def names(*args):
    return (git("diff", "--name-only", *args) or "").split()


def made_two():
    """Git 7 の2つのコミットが main にあるか。"""
    main = commit("refs/heads/main")
    first = (git("rev-list", "--first-parent", "--reverse", f"{start()}..{main}") or "").split()[:2] if main else []
    return [files(one) for one in first] == [["config.json"], ["runbook.md"]]


def fork():
    url = git("remote", "get-url", "origin") or ""
    need(url, "接続先 (origin) がありません。git clone で複製したフォルダーで実行してください。")
    return url


def git_00(_):
    start()
    fork()
    need(git("config", "user.name") and git("config", "user.email"), "コミットに残す名前とメールアドレスを設定してください。")
    shown("HEAD")


def git_01(_):
    if made_two():
        return
    need(json.loads(here("config.json")).get("timeout_seconds") == 60, "config.json の timeout_seconds を 60 にして保存してください。")
    need(config("HEAD").get("timeout_seconds") == 30, "もうコミットされています。このラボでは保存だけにします。次の2つを順に実行すると、コミットする前に戻ります。\n    git reset --soft HEAD~1\n    git restore --staged config.json")


def git_05(_):
    if made_two():
        return
    need("くだい" not in here("runbook.md"), "runbook.md の「くだい」がまだ残っています。直して保存してください。")
    need(names("--cached") == ["config.json"], "ステージに入れるのは config.json だけです。git status -s の左の列を確かめてください。\n  runbook.md を外すときは git restore --staged runbook.md を実行します。")
    need("runbook.md" in names(), "runbook.md は、ステージに入れずに残してください。")


def git_06(_):
    if made_two():
        return
    need("config.json" in names("--cached"), "config.json がステージに入っていません。git add config.json を実行してください。")
    need(names("--cached") == ["config.json"], "ステージに入れるのは config.json だけです。git restore --staged runbook.md を実行してください。")
    need(json.loads(text("", "config.json")).get("timeout_seconds") == 60, "ステージの値が 60 ではありません。60 に直して git add し直してください。")
    need("config.json" not in names(), "作業ツリーの値がまだ違います。git restore config.json で 60 に戻してください。")


def git_07(_):
    main, base = branch("main"), start()
    need(config(main).get("timeout_seconds") == 60 and config(main).get("retries") == 3, "main の config.json は、timeout_seconds が 60、retries が 3 になるはずです。")
    need("くだい" not in text(main, "runbook.md"), "手順書の誤字の修正が、まだコミットされていません。")
    again = "まとめてコミットしたときは、次の2つを順に実行し、Git 7 の手順1からやり直してください。\n    git reset --soft HEAD~1\n    git restore --staged runbook.md"
    need(made_two(), "設定と手順書が、別々のコミットに分かれていません。" + (again if git("rev-list", "--count", f"{base}..{main}") == "1" else "git show --stat で中身を確かめてください。"))


def git_08(args):
    need(args, "見つけたコミットの識別子を付けてください。例: python3 check.py git-08 a1b2c3d")
    found = commit(args[0]) if re.fullmatch(r"[0-9a-fA-F]{4,40}", args[0]) else None
    need(found, f"{args[0]} というコミットは見つかりません。git log --oneline -- config.json の左端の英数字を付けてください。")
    need(commit(found + "^") and "config.json" in files(found) and text(found + "^", "config.json"), "そのコミットは config.json の値を変えていません。git show で差分を確かめてください。")
    need(config(found + "^").get("retries") == 5 and config(found).get("retries") == 3, "そのコミットは retries を変えていません。別のコミットを git show で見てください。")
    print("  変えた理由:", git("show", "-s", "--format=%b", found))


def git_09(_):
    need(contains(branch("fix/notice"), branch("main")) or contains(branch("main"), branch("fix/notice")), "fix/notice は main から作ってください。")
    need(config(branch("fix/notice")).get("timeout_seconds") == 60, "fix/notice に Git 7 のコミットが入っていません。main から作り直してください。")


def git_10(_):
    fix, main = branch("fix/notice"), branch("main")
    if contains(main, fix) and "30分以内" in text(fix, "runbook.md"):
        return
    need("30分以内" not in text(main, "runbook.md"),
         "修正が main にコミットされています。次の3つを順に実行すると、fix/notice にも入ります。終わったら Git 11 に進んでください。\n    git switch fix/notice\n    git merge --no-edit main\n    git switch main")
    need("30分以内" in text(fix, "runbook.md"),
         "fix/notice に「30分以内」の修正がコミットされていません。git switch fix/notice で移動し、runbook.md を保存してからコミットしてください。")


def git_11(_):
    fix, main = branch("fix/notice"), branch("main")
    need("30分以内" in text(fix, "runbook.md"), "fix/notice に「30分以内」の修正がコミットされていません。")
    need(contains(main, fix), "main に fix/notice がまだ入っていません。main に移動してから取り込んでください。")


def both(ref, name):
    page = text(ref, "runbook.md")
    move = f"git switch {name} で移動し、"
    need(not re.search(r"^(<{7}|={7}|>{7})", page, re.M), f"{name} の runbook.md に、競合の印（<<<<<<< など）が残っています。{move}消してからコミットしてください。")
    line = heading(ref)
    need(all(word in line for word in ("メール", "Chat", "電話")), f"{name} の見出しに、メール、Chat、電話の3つを残してください。いまは「{line}」です。{move}直してコミットしてください。")
    need("- 電話:" in page, f"{name} の runbook.md から、電話の受付時間が消えています。担当者の変更は残してください。")


def git_12(_):
    unmerged()
    chat, main = branch("support/chat"), branch("main")
    need(contains(chat, remote("support/phone")), "support/chat に origin/support/phone が入っていません。")
    if contains(main, chat):
        both(main, "main")
        return saved()
    both(chat, "support/chat")
    need(contains(main, chat), "main に support/chat がまだ入っていません。main に移動してから取り込んでください。")
    saved()


def github_00(_):
    git_00(_)
    print("  接続先:", re.sub(r"//[^/@]*@", "//", fork()))
    print("  自分のユーザー名が入っているか確かめてください。")
    need(all(commit("refs/remotes/origin/" + name) for name in ("review/summary", "support/chat", "support/phone", "team/notes")),
         "ラボで使うブランチがありません。「Copy the main branch only」のチェックを外して Fork を作り直してください。")
    need(commit("refs/heads/main") and not made_two(), "前半で使ったフォルダーのようです。自分の Fork を新しく clone してください。")


def github_01(_):
    tip = branch("practice/remote")
    need("くだい" not in text(tip, "runbook.md"), "practice/remote に、誤字の修正がコミットされていません。")
    need(not contains(remote("main"), tip), "practice/remote は、手元だけに残してください。")


def notes():
    there = remote("team/notes")
    need(files(there) == ["notes.md"] and not contains(start(), there) and commit(there + "^") != start(),
         "GitHub の変更がまだ届いていません。team/notes の notes.md に1行足したあと、git fetch を実行してください。")
    return branch("team/notes"), there


def github_04(_):
    notes()


def github_05(_):
    mine, there = notes()
    need(mine == there, "手元の team/notes が origin/team/notes と同じになっていません。team/notes に移動して git pull --ff-only を実行してください。")


def github_06(_):
    fix = branch("fix/channel-count")
    total, chat, _last = shown(fix)
    need(chat.endswith("（4件）"), f"python3 app.py chat の見出しが「{chat}」です。直してコミットしたか確かめてください。")
    need(total.endswith("（12件）"), f"絞り込まないときの見出しが「{total}」です。12件のままにしてください。")
    tests(fix)
    need(remote("fix/channel-count") == fix, "GitHub に最新のコミットが届いていません。git push を実行してください。")


def github_08(_):
    need(shown(remote("main"))[1].endswith("（4件）"),
         "自分の Fork の main に、修正がまだ入っていません。取り込んだあと、git fetch を実行してください。")


def github_10(_):
    there = remote("review/summary")
    total, _chat, last = shown(there)
    need(total.startswith("問い合わせ一覧"), f"GitHub の review/summary の見出しが「{total}」のままです。元の言葉に戻してコミットし、push してください。")
    need(last.startswith("内訳:"), "内訳の表示が消えています。戻すのは見出しの言葉だけです。")
    tests(there)


def github_11(_):
    total, _chat, last = shown(remote("main"))
    need(last.startswith("内訳:"), "自分の Fork の main に、内訳の変更がまだ入っていません。取り込んだあと、git fetch を実行してください。")
    need(total.startswith("問い合わせ一覧"), "見出しを直す前の変更が main に入っています。GitHub 10 の修正も取り込んでください。")


def github_12(_):
    unmerged()
    main, there = branch("main"), remote("main")
    both(remote("support/chat"), "support/chat")
    need(contains(there, branch("support/chat")), "自分の Fork の main に、support/chat がまだ入っていません。取り込んだあと、git fetch を実行してください。")
    need(main == there, "手元の main が origin/main と同じになっていません。main に移動して git pull --ff-only を実行してください。")
    both(main, "main")
    total, chat, last = shown(main)
    need(total == "問い合わせ一覧（12件）" and chat.endswith("（4件）") and last.startswith("内訳:"), "main の表示が期待と違います。GitHub 8 と 11 の変更が入っているか確かめてください。")
    tests(main)
    saved()


def run():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    name = sys.argv[1].lower() if len(sys.argv) > 1 else ""
    if not (re.fullmatch(r"git(hub)?-\d\d", name) and (ROOT / "labs" / f"{name}.md").exists()):
        print("ラボの名前を付けてください。例: python3 check.py git-05")
        return 2
    lab = globals().get(name.replace("-", "_"))
    if not lab:
        print(f"{name}: このラボは「見るところ」を画面で確かめます。")
        return 0
    try:
        lab(sys.argv[2:])
    except NotYet as reason:
        print(f"{name}: まだです\n  {reason}")
        return 1
    except ValueError:
        print(f"{name}: まだです\n  config.json を読めません。カンマや引用符が消えていないか確かめてください。")
        return 1
    print(f"{name}: できました")
    return 0


if __name__ == "__main__":
    sys.exit(run())
