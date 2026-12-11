<!-- source-sha: 32f5d9288ce7 -->
# レベル 5 — デザイン: スタイルブック、Theme CSS、ファビコン、ロゴ

⏱ **約 45 分**（講義とナレッジチェックを含む）· **前提:** レベル 3 と 4

**作るもの:** すべてのページに Clarity のブランドを適用します。まずスタイルブックですばやく確認し、次に Clarity 独自の Theme CSS とファビコンのクライアントエクステンションを作ってマスターページに結び付け、サイトのロゴを設定します。

<!-- walkthrough: level-5 -->

▶ **まず見る:** 5.1〜5.3 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 4 分のウォークスルーです。

🔄 **まず、コースの最新の更新を取得します。** コースのリポジトリーは、プロンプト、スキル、キャッチアップキットの修正のため、コース中に変わることがあります。VS Code のターミナルで、ワークスペースのルートで実行します。
```bash
git pull --ff-only
```
`Already up to date.` と出ても、更新されたファイルの一覧が出ても、最新の状態です。代わりに git が拒否した場合（自分の変更がじゃまになっている、または fast-forward できない場合）は、エージェントに頼みます。
```
Get the latest course updates from origin main without losing my work. If
my uncommitted changes are in the way, stash them, pull, and reapply them.
If my branch has commits of its own, merge origin main. Show me which
files changed. If there's a conflict, stop and tell me instead of
resolving it.
```
そのあと、新しいエージェントのセッションを始めて（方法はワークブックの *Working rules* に、エージェントごとに書かれています）、更新されたスキルを読ませます。

**用語**
- **デザイントークン:** テーマの名前付きのデザイン値（色、フォント、余白）です。たとえば *Color Brand Primary* です。
- **スタイルブック:** テーマのデザイントークンへの変更をまとめたもので、CSS を使わずに作ります。スタイルブックはそれぞれ、作成元のテーマに属します。
- **Theme CSS クライアントエクステンション:** テーマの CSS を丸ごと置き換え、独自のトークンを宣言するクライアントエクステンションです。宣言したトークンは、ページエディターのスタイルオプションに表示されます。
- **ファビコン:** ブラウザーのタブに表示される小さなアイコンです。Clarity は専用のクライアントエクステンションからこれを配信します。

ℹ️ **注:** Liferay は、**ページに何があるか** と **どう見えるか** を分けています。マスターページが Theme CSS を持つので、それを使うすべてのページがそれに従います。

### 5.1 — ブランドをすばやく確かめるスタイルブック

🎯 **目標:** Classic テーマ用の **Clarity Style Book**。Clarity のプライマリーカラーを持ち、デフォルトに設定されています。

**要件:** R5 · **スキル:** `theme-and-design`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 5.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the theme-and-design skill, add a style book named "Clarity Style
Book" for the Classic theme to client-extensions/clarity-site, setting only
the Primary theme color to #187373, and make it the site's default style
book. Deploy with scripts/deploy_site.sh and confirm the style book exists
and is the default.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Site Menu* → *Design* → *Style Books*: **Clarity Style Book** がデフォルトになっています（カードのチェックマーク）。
2. それを開き、*Color System* → *Theme Colors*: *Primary* が `#187373` で、プレビューのボタンが青緑色です。公開せずにスタイルブックエディターを離れます。
3. **Home** を開きます。*Explore Products* ボタンが青緑色です。

![Design → Style Books: デフォルトに設定された Clarity Style Book。](screenshots/5-1-style-books.png)

🧪 **受け入れ基準**（レベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 5.1-1** · *ブラウザー（管理者として）:* *Design* → *Style Books* に Clarity Style Book が、デフォルトとして表示されています。

### 5.2 — Clarity の Theme CSS とファビコンのクライアントエクステンション

🎯 **目標:** 2 つのフロントエンドのクライアントエクステンションです。ブリーフのセクション 5 にある Clarity のブランドすべてを持ち、ページエディター用に色のトークンを宣言する **Clarity Theme CSS** と、**Clarity Favicon** です。

**要件:** R5 · **スキル:** `theme-and-design`、`scaffold-client-extension`、`deploy-and-verify`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 5.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the theme-and-design and scaffold-client-extension skills, create a
frontend client extension project client-extensions/clarity-theme with:

1. A themeCSS client extension "Clarity Theme CSS", built on the Classic
   theme's CSS, applying the brand in section 5 of
   context-source/clarity-brief.md: the brand primary and secondary colors
   with their darker and lighter shades, the neutral colors, Poppins as the
   font, card and button radii. Include a frontend-token-definition.json
   that declares the brand colors (Color Brand Primary, its shades, Color
   Brand Secondary, Color Neutral 0 to 10) so they appear in the page
   editor's style options.
2. A themeFavicon client extension "Clarity Favicon" serving
   context-source/assets/branding/clarity-favicon.svg.

Keep these in their own project: a frontend project can't share one with
the site initializer. Deploy it and confirm both client extensions are
registered and the CSS URL answers 200.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Applications* → *Client Extensions*: **Clarity Theme CSS** と **Clarity Favicon** が一覧にあり、*Approved* です。

![Applications → Client Extensions に表示された Clarity Theme CSS と Clarity Favicon。](screenshots/5-2-client-extensions.png)

🧪 **受け入れ基準**（レベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 5.2-1** · *ブラウザー（管理者として）:* *Applications* → *Client Extensions* に Clarity Theme CSS と Clarity Favicon が表示され、どちらもステータスが Approved です。
- **AC 5.2-2** · *ブラウザー（Guest として）:* Home がリンクしている Clarity Theme CSS のスタイルシートが、200 で CSS を返します。

### 5.3 — サイトとマスターページにブランドを適用する

🎯 **目標:** 両方のマスターページが Clarity Theme CSS を使い、サイトに Clarity のファビコンとロゴが付いています。

**スキル:** `theme-and-design`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 5.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the theme-and-design and manage-pages skills.
In client-extensions/clarity-site, bind Clarity Theme CSS (the themeCSS
client extension from client-extensions/clarity-theme) to both master pages,
and set the Clarity Favicon and the logo
context-source/assets/branding/clarity-logo-c.png on the site's public
pages. Use the site initializer where it supports a setting and the
headless APIs where it doesn't, and tell me which you used for each.
Redeploy with scripts/deploy_site.sh (the Theme CSS must already be
registered when the initializer imports the masters), then fetch the Home
page as Guest and show me the stylesheet link of Clarity Theme CSS and the
favicon link in its HTML.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Home** を開きます。Poppins のテキスト、青緑色のボタン、そしてブラウザーのタブに Clarity のファビコンがあります。
2. *Site Menu* → *Design* → *Page Templates* → *Masters* → **Primary Master Page** → *Page Design Options* パネル（ブラシのアイコン）→ *More Page Design Options*: *Theme CSS Client Extension* に **Clarity Theme CSS** と表示されています。保存せずに離れます。
3. マスターのエディターで *Header Announcement Bar* コンテナーを選び、*Styles* → *Background*: カラーピッカーに **Color Brand Primary** があります。公開せずに離れます。

![1日目の終わりの Home を訪問者が見たところ: Clarity のヘッダーとメニュー、Poppins の見出し、青緑色のピル型ボタン。グレーのボックスは画像のプレースホルダーで、レベル 7 で実際の画像にマッピングします。](screenshots/5-3-home.png)

🧪 **受け入れ基準**（レベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 5.3-1** · *ブラウザー（Guest として）:* Home が Clarity Theme CSS のスタイルシートと Clarity のファビコンをリンクしています。
- **AC 5.3-2** · *ブラウザー（Guest として）:* Home のテキストが Poppins で表示され、**Explore Products** ボタンがブリーフのセクション 5 のブランドプライマリーカラーです。
- **AC 5.3-3** · *API（管理者として）:* 両方のマスターページが Clarity Theme CSS を使っています。

📖 **なぜ重要か:** Theme CSS のクライアントエクステンションがテーマの CSS を置き換えると、Classic テーマのスタイルブックはそのページにはもう適用されません。5.1 はすばやい確認で、5.2 が Clarity の本当のブランドです。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に取り組みます。各問題に答えを 1 つ選びます。そのあと、講師がクラス全体で答えを解説します。

**問題 1.** 5.3 のあと、誰かが **Clarity Style Book** の Primary カラーを赤に変えます。Primary Master Page を使うページでは何が変わりますか。

- **A.** スタイルブックがサイトのデフォルトなので、ボタンが赤になる。
- **B.** ページが公開されるまで、ページエディターのプレビューだけが赤になる。
- **C.** マスターページのないページだけが赤になる。
- **D.** 何も変わらない。スタイルブックがスタイルを付けていた部分は、Clarity Theme CSS に置き換えられている。

**問題 2.** Clarity Theme CSS と Clarity Favicon が `clarity-site` ではなく、専用のプロジェクト `client-extensions/clarity-theme` にあるのはなぜですか。

- **A.** フロントエンドとサイトイニシャライザーのエクステンションは、プロジェクトを共有できないから。
- **B.** テーマは代わりにワークスペースの themes/ フォルダーに置く必要があるから。
- **C.** 別のプロジェクトのほうがデプロイが速く、zip も小さく保てるから。
- **D.** ファビコンに専用のプロジェクトが必要で、テーマもそれに合わせたから。

**問題 3.** 新しい環境で、`clarity-site` が `clarity-theme` より先にデプロイされました。すべてのページが Classic のデフォルトの見た目になっています。原因と対処は何ですか。

- **A.** スタイルブックが Theme CSS を上書きしている。スタイルブックを削除する。
- **B.** Liferay が CSS をキャッシュしている。再起動して新しいスタイルシートを読み込む。
- **C.** 結び付けがスキップされた。テーマをデプロイしてから、サイトをもう一度デプロイする。
- **D.** Theme CSS は metadata.json に書くものだ。そこに追加して再デプロイする。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 5.4 — ボーナス: Playwright でレベル 5 を確認する

🎯 **目標:** `tests/e2e/level-5.spec.ts`。レベル 5 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準に向けます。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとそのサインイン用ヘルパーを用意する演習です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-5` を実行すると、レベル 5 の受け入れ基準ごとに 1 つのテストが、それぞれの id の名前で実行され、すべて成功します。
2. Primary Master Page の *Page Design Options* で Theme CSS クライアントエクステンションをなしにして公開し、テストをもう一度実行します。**AC 5.3-3** が失敗します。元に戻すには `scripts/deploy_site.sh` でサイトを再デプロイし、もう一度実行します。すべて成功します。
3. `npx playwright test` は、追加したすべてのレベルで引き続き成功します。
