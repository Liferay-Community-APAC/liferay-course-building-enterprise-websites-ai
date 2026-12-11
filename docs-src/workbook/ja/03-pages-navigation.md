<!-- source-sha: f01c621f30f2 -->
# レベル 3 — ページ、マスターページ、ナビゲーション

⏱ **約 70 分**（講義とナレッジチェックを含む）· **前提:** レベル 2

**作るもの:** Clarity のページ階層、すべてのページを囲む 2 つのマスターページ、4 つのナビゲーションメニュー。すべて、エージェントがデプロイするサイトイニシャライザーの中に作ります。

<!-- walkthrough: level-3 -->

▶ **まず見る:** 3.1 から 3.3 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 5 分のウォークスルーです。

🔄 **まず、コースの最新の更新を取得します。** コースのリポジトリーは、コース中にプロンプト、スキル、キャッチアップキットの修正で変わることがあります。VS Code のターミナルで、ワークスペースのルートで次を実行します。
```bash
git pull --ff-only
```
`Already up to date.` と出ても、更新されたファイルの一覧が出ても、最新の状態です。Git に拒否された場合（自分の変更が邪魔になっている、または fast-forward できない）は、エージェントに次のように頼みます。
```
Get the latest course updates from origin main without losing my work. If
my uncommitted changes are in the way, stash them, pull, and reapply them.
If my branch has commits of its own, merge origin main. Show me which
files changed. If there's a conflict, stop and tell me instead of
resolving it.
```
そのあと、新しいエージェントのセッションを始めて（方法はワークブックの *Working rules* にエージェントごとに書いてあります）、更新されたスキルを読ませます。

**用語**
- **サイトイニシャライザー:** クライアントエクステンション（Liferay 自体を変えずに Liferay にデプロイするコード）。ここでは `client-extensions/clarity-site/` にあり、JSON ファイルのフォルダーツリー（ページ、マスターページ、メニュー、フラグメント、スタイルブック）を持ちます。デプロイするたびに、Liferay がそれをサイトに適用します。
- **コンテンツページ:** フラグメントで組み立てるページ。
- **フラグメント:** コンテナー、グリッド、画像、メニューなど、コンテンツページの部品。
- **マスターページ:** すべてのページが共有する部分（ヘッダー、フッター）で、ドロップゾーンを囲みます。Clarity では、コンテンツページに **Primary Master Page** を、サインインページとユーティリティページに軽めの **Secondary Master Page** を使います。
- **ドロップゾーン:** マスターページの中で、各ページ自身のコンテンツが入る領域。マスターページは、作成者がそこに置けるフラグメントを制限できます。
- **Classic テーマ:** Liferay がデフォルトで使うテーマ。Clarity のマスターページは、このテーマ自身のヘッダーとフッターをオフにします。
- **ナビゲーションメニュー:** ページや URL へのリンクの一覧。Menu Display フラグメントでページに表示します。

ℹ️ **注:** ここからは、サイトの構造はコードの中にあります。エージェントがサイトイニシャライザーのツリーを編集してデプロイし、あなたは Liferay 自身のエディターで結果を確認します。サイトはバージョン管理され、どの環境でも作り直せます。エージェントがページエディターをクリックして回る必要はありません。

### 3.1 — サイトイニシャライザーとページ階層のひな形を作る

🎯 **目標:** 既存のサイト `clarity-public` に結び付いた `clarity-site` サイトイニシャライザー。Clarity のページ階層を空のコンテンツページとして作ります。

**要件:** R3 · **スキル:** `scaffold-client-extension`、`manage-pages`、`deploy-and-verify`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 3.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the scaffold-client-extension, manage-pages and deploy-and-verify
skills, create a site initializer client extension in
client-extensions/clarity-site whose siteExternalReferenceCode is
clarity-public (the site created in Level 2: the initializer must update
that site, not create a new one).

In it, create the page hierarchy from section 4 of
context-source/clarity-brief.md as empty, public content pages, in this
order: Home (/home), Products (/products) with its child Product List
(/product-list), About Us (/about-us), Blog (/blog), FAQ (/faq), Careers
(/careers) with its child Open Positions (/open-positions), Contact Us
(/contact-us) and Search (/search-results — /search is reserved). Leave out
Product Detail, Events and Contact Us Responses: later levels add them.

Keep the site's Open membership from Level 2 in the initializer
(site-configuration.json). Each deploy of this initializer resets the
site's languages, so also write scripts/deploy_site.sh: a clean deploy of
client-extensions/clarity-site, a wait for its "Initialized" log line, then
scripts/site_settings.py from 2.3. Use it for every deploy of clarity-site
from now on.

Deploy it with that script, confirm in the log that the initializer ran
for clarity-public, read the page tree back from Liferay, and confirm the
site still has Open membership and only English and Spanish. Update
solution-index.yaml (R3).
```

✅ **確認**（見るだけで、何も変更しません）:
1. パブリックサイトで、*Site Menu* → *Configuration* → *Site Settings* → *Localization*: 引き続き英語とスペイン語だけ。
2. *Site Menu* → *Site Builder* → *Pages*: ページがプロンプトの順に並び、**Product List** が **Products** の下に、**Open Positions** が **Careers** の下にある。
3. `http://localhost:8080/web/clarity/home` を開く: Liferay のデフォルトのヘッダーが付いた空のページ。

![Site Builder → Pages: Home、Products と Product List、About Us、Blog、FAQ、Careers と Open Positions、Contact Us、Search。](screenshots/3-1-pages.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 3.1-1** · *API（管理者として）:* `clarity-public` に、パブリックなコンテンツページ Home、Products（その下に Product List）、About Us、Blog、FAQ、Careers（その下に Open Positions）、Contact Us、Search がこの順にあり、プロンプトのフレンドリー URL を持つ。
- **AC 3.1-2** · *API（管理者として）:* `clarity-public` のメンバーシップタイプが引き続き Open で、言語は英語とスペイン語だけ。
- **AC 3.1-3** · *ブラウザー（Guest として）:* `/web/clarity/home` がページを返す。

### 3.2 — Primary と Secondary のマスターページを作る

🎯 **目標:** ブリーフのセクション 4 のとおりにワイヤーフレームを組んだ 2 つのマスターページ。ページに適用し、Primary では使えるフラグメントを制限します。

**要件:** R3 · **スキル:** `theme-and-design`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 3.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the theme-and-design and manage-pages skills, add two master pages to
client-extensions/clarity-site, wireframed with Liferay's built-in Container,
Grid, Image, Paragraph and Menu Display fragments (no custom fragments yet;
Level 4 adds them):

Primary Master Page:
- A "Page Header" container holding:
  - a "Header Announcement Bar" container (empty for now; Level 7 fills it),
  - a "Header Navigation Bar" container, fixed width, with vertical padding
    spacer 3 and horizontal padding spacer 6, holding a three-column grid
    (middle column wider, vertically centered) whose columns contain:
    "Header Branding" (flex row, start: an Image fragment),
    "Header Navigation" (flex row, centered: a Menu Display fragment),
    "Header User Actions" (flex row, end: empty for now).
- The drop zone. On it, disallow the built-in "Footers" and "Navigation
  Bars" fragment sets.
- A "Page Footer" container with "Footer Branding" (an Image fragment),
  "Footer Navigation" (three Menu Display fragments side by side) and a
  "Footer Copyright" paragraph "© Clarity Vision Solutions".

Secondary Master Page: the same, without the Header Announcement Bar,
Footer Branding and Footer Navigation containers.

Name each container exactly as above (the names show in the page editor's
Browser panel). The Header Branding and Footer Branding Image fragments are
Clarity's logo (Level 7 maps it): keep them no wider than 200px.
Turn off the Classic theme's own header and footer on both masters. Apply
the Primary Master Page to every page from 3.1. Deploy with
scripts/deploy_site.sh, and confirm from the log and from the pages' data
that both masters exist and each page uses the primary one.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Site Menu* → *Design* → *Page Templates* → *Masters*: **Primary Master Page** と **Secondary Master Page** が一覧にある。
2. Primary を開く（名前をクリック）。*Browser* パネル（左のツリーアイコン）に、*Page Header* → *Header Announcement Bar* と *Header Navigation Bar* → グリッド → *Header Branding*、*Header Navigation*、*Header User Actions*、続いてドロップゾーンと *Page Footer* が表示される。
3. 同じエディターでドロップゾーンを選び、*Configure Allowed Fragments* をクリックする: **Footers** と **Navigation Bars** のチェックが外れている。公開せずにエディターを離れる。
4. **Home** ページを開く: ヘッダーとフッターのワイヤーフレームが、空の本文を囲んでいる。

![Design → Page Templates → Masters: Primary Master Page と Secondary Master Page。](screenshots/3-2-masters.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 3.2-1** · *API（管理者として）:* マスターページ Primary Master Page と Secondary Master Page が存在し、3.1 のすべてのページが Primary Master Page を使っている。
- **AC 3.2-2** · *API（管理者として）:* Primary Master Page のドロップゾーンが、Footers と Navigation Bars のフラグメントセットを許可していない。
- **AC 3.2-3** · *ブラウザー（Guest として）:* Home にフッターのテキスト *© Clarity Vision Solutions* が表示され、Classic テーマ自身のヘッダーとフッターはどちらも表示されない。

### 3.3 — ナビゲーションメニューを作り、つなぐ

🎯 **目標:** ブリーフのセクション 4 の 4 つのメニュー。ヘッダーとフッターの Menu Display フラグメントがそれらを指します。

**要件:** R3 · **スキル:** `manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 3.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-pages skill, add the four navigation menus from section 4
of context-source/clarity-brief.md to client-extensions/clarity-site, each
with its own external reference code. The Footer Legal Menu items are URL
items to https://www.clarityvisionsolutions.com/privacy and /terms, opening
in a new tab.

Then point the Menu Display fragments of both master pages at them: the
header one at Header Page Menu (on both masters), and the three footer ones
at Footer Resources Menu, Footer Company Menu and Footer Legal Menu, in that
order. Deploy with scripts/deploy_site.sh, then count each menu's items
over the API and compare with the brief.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Site Menu* → *Site Builder* → *Navigation Menus*: メニューが 4 つある。
2. **Header Page Menu** を開く: Products、About Us、Blog、FAQ、Careers、Contact Us がこの順にある。
3. **Home** ページを開く: ヘッダーにこの 6 つのリンクが、フッターに 3 つのフッターメニューが表示される。
4. ヘッダーの **FAQ** をクリックする: FAQ ページに移動する。

![Site Builder → Navigation Menus: Header Page Menu、Footer Resources Menu、Footer Company Menu、Footer Legal Menu。](screenshots/3-3-menus.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 3.3-1** · *API（管理者として）:* 4 つのメニュー Header Page Menu、Footer Resources Menu、Footer Company Menu、Footer Legal Menu が存在し、それぞれブリーフの項目を持つ（レベル 11 で、後から Footer Resources Menu に Events が追加されます）。
- **AC 3.3-2** · *ブラウザー（Guest として）:* Home のヘッダーに、Products、About Us、Blog、FAQ、Careers、Contact Us のリンクがこの順にある。
- **AC 3.3-3** · *ブラウザー（Guest として）:* ヘッダーの **FAQ** をクリックすると `/web/clarity/faq` が開く。
- **AC 3.3-4** · *ブラウザー（Guest として）:* フッターの法務リンクが `https://www.clarityvisionsolutions.com/privacy` と `/terms` を指し、新しいタブで開く。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に取り組みます。各問題で答えを 1 つ選びます。そのあと、インストラクターがクラス全体で答えを解説します。

**問題 1.** サイトイニシャライザーで、FAQ ページのフレンドリー URL を `/faq` から `/help` に変えて、再デプロイします。サイトでは何が起きますか。

- **A.** 既存の FAQ ページがコンテンツを保ったまま、URL /help になる。
- **B.** 新しい /help ページが追加され、/faq ページはそのまま残る。
- **C.** その名前のページがすでにあるので、デプロイが失敗する。
- **D.** /faq ページが削除されて /help に作り直され、コンテンツが失われる。

**問題 2.** Christian が Home ページを編集すると、フラグメントパネルに組み込みの **Footers** フラグメントが見つかりません。なぜですか。

- **A.** Christian のロールでは、組み込みのフラグメントを使えないから。
- **B.** Classic テーマのフッターがオフの間は、テーマがフッターのフラグメントを隠すから。
- **C.** マスターページのドロップゾーンが Footers セットを許可していないから。
- **D.** このリリースではフッターのフラグメントが非推奨だから。

**問題 3.** 3.2 では、両方のマスターページで Classic テーマ自身のヘッダーとフッターをオフにします。オフにしなかったら、訪問者には何が見えますか。

- **A.** ヘッダーとフッターが 2 つずつ。テーマのものとマスターのもの。
- **B.** テーマのヘッダーとフッターだけ。テーマがマスターより優先される。
- **C.** ヘッダーがまったくない。2 つが打ち消し合う。
- **D.** 同じページ。この設定はページエディターだけを変える。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 3.4 — ボーナス: Sign In ユーティリティページ

🎯 **目標:** **Secondary Master Page** を使い、Liferay の Sign In ウィジェットを置いた **Sign In** ユーティリティページ。サイトのデフォルトのサインインページに設定します。プロンプトは自分で書きます。

✅ **成功の目安:**
1. プライベートウィンドウで `http://localhost:8080/web/clarity/sign-in` を開く: Clarity の軽めのヘッダーとフッターが、サインインフォームを囲んでいる。ヘッダーの **Sign In** ボタンは、レベル 4 で追加します。

### ⭐ 3.5 — ボーナス: レベル 3 を Playwright で確認する

🎯 **目標:** `tests/e2e/level-3.spec.ts`。レベル 3 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準を指すようにします。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとサインイン用のヘルパーを用意するのが 1.3 です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-3` を実行すると、レベル 3 の受け入れ基準ごとに 1 つ、その ID の名前が付いたテストが実行され、すべて成功する。
2. *Site Builder* → *Navigation Menus* → **Header Page Menu** で FAQ を Careers の下に移動し、テストをもう一度実行する: **AC 3.3-2** が失敗する。元に戻すには、`scripts/deploy_site.sh` でサイトを再デプロイし（メニューがコードのとおりに戻ります）、もう一度実行する: すべて成功する。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功する。
