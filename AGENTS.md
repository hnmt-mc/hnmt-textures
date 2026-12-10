# hnmt-textures の AI 向け指示

AI（Claude Code、Codex、Copilot など）に作業を手伝わせるときの指示です。このリポジトリは公開しています。サーバーの内部情報、秘密の値、個人情報を書かないでください。

手元に `CLAUDE.local.md` があれば、作業の前に読んでください（Codex は自動では読みません）。

## 決まり

- `main` へ直接 push しない。force push しない。検査を通すために緩めない。
- ブランチは最新の `origin/main` から `feature/…`（直しは `fix/…` など）で切る。`claude/`・`codex/` は使わない。
- 運営のために作るコミットの作者は humisan。コミットと PR に AI の署名行やフッターを入れない。
- コードの読み書きは Serena と context7 を必ず使う。使えないときは理由を報告する。
- 他の作業の変更があるフォルダではブランチを切り替えず、`git worktree` を使う。
- 検査がすべて成功し直していない指摘がなければ、自分の PR はマージしてよい。ゲーム内の確認を待つ PR は待つ。
- 依頼がはっきりしないときは、作らずに聞く。確かめていないことは「未確認」と書く。

## このリポジトリの注意

- タグ（`vX.Y.Z`）を打つと、次の参加から全員にパックが配られます。タグは運営の指示があるときだけ打ちます。
- シェーダー（`arm_*/assets/minecraft/shaders`）は ASCII の文字だけで書きます。版ごとの overlay の中身は手で直さず、`tools/make_arm_overlays.py` で作ります。
- 権利はすべて留保しています。出所や利用条件が分からない素材を足しません。

## 確認

```sh
python tools/verify_pack.py
python -m unittest discover -s tools -p 'test_*.py'
```

必要なパッケージは `tools/requirements.txt` にあります。zip を人に渡すときは、中を開いて変更が入っていることを確かめます。
