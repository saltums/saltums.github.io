# しゅがの作品集

歩ける3Dのライブハウスと、バンドのARCHIVEをまとめた入口。https://saltums.github.io/

## 作品を足す

1. `img/` に絵を置く（大きい絵と、一覧用の小さい絵 `-s.jpg`）
2. `works.json` の `works` に1件足す。これだけでトップに並ぶ
3. `python tools/build.py` を動かす。Xなどに貼る用のページ `w/<id>/` と絵ができる

| 項目 | 中身 |
|---|---|
| `id` | URLに使う英数字。`https://saltums.github.io/w/<id>/` が貼る用のURL |
| `show` | `false` にすると出ない |
| `kind` | `walk`（歩く3D。横長の絵が全面に出る）か `read`（読むARCHIVE。縦長の表紙が出る） |
| `video` | 絵の上に流す無音の短い動画（なくてもよい）。動きを減らす設定・通信を節約する設定の人には出ない |
| `official` | `false` なら非公式の作品 |
| `ground` / `ink` / `button` / `buttonInk` | 背景・文字・ボタン・ボタンの文字の色 |
| `url` | 作品のURL。GitHubの作品は末尾に `?from=works` を付けると、戻るボタンがここへ戻る |

「作った人」の文は `works.json` の `me`。

手元で見るときは `python -m http.server` で開く（ファイルを直接開くと works.json を読めない）。
