<!-- source-sha: 93f61739705b -->
# レベル 4 — フラグメントとページコンポジション

⏱ **約 50 分**（講義とナレッジチェックを含む）· **前提:** レベル 3

**作るもの:** **Clarity Components** フラグメントセットにまとめた Clarity 独自のフラグメント。それをマスターページのヘッダーに置き、Home ページと FAQ ページを Clarity の以前のサイトのようにレイアウトします。

<!-- walkthrough: level-4 -->

▶ **まず見る:** 4.1 から 4.3 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 5 分のウォークスルーです。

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
- **フラグメント:** コンテンツページの部品。編集可能な領域を持つ HTML、CSS、JavaScript です。
- **エディタブル:** 作成者が変更したり、コンテンツにマッピングしたりできるフラグメントの領域。エディタブル ID（例: `card-title`）で識別します。
- **フラグメント設定:** 作成者がページエディターで設定するオプション（テキスト、セレクト、チェックボックス、色、URL…）を定義する JSON ファイル。
- **フラグメントセット:** 名前の付いたフラグメントのグループ。Clarity は独自のフラグメントを **Clarity Components** にまとめます。
- **コンポジション:** 作成者が再利用する、保存されたフラグメントの配置。サイトイニシャライザーでは、ページの配置はその `page-definition.json` にあります。
- **編集モード:** ページエディター。ページ右上の鉛筆アイコンで開きます。

### 4.1 — Clarity Components のフラグメントを作る

🎯 **目標:** *Clarity Components* セットの 5 つのカスタムフラグメント: **Search Button**、**Login and User Menu**、**Clarity Button**、**Clarity Card**、**FAQ Question and Answer Pair**。

**要件:** R4 · **スキル:** `scaffold-fragment`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 4.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the scaffold-fragment skill, add a "Clarity Components" fragment set
to client-extensions/clarity-site with these fragments. Use
context-source/design-reference/clarity-components/ as the visual reference
(same markup ideas, editable ids and configuration), but write clean code
that works on this release, uses CSS variables rather than hard-coded
colors, and needs no theme other than Classic:

1. Search Button: a Clay icon link. Configuration: iconName (text, default
   "search"), iconSize (select: 1rem, 1.5rem, 2rem, 2.5rem, 3rem; default
   1rem), link (url), hideLabel (checkbox, default true) and buttonLabel
   (text, default "Search", shown only when hideLabel is false).
2. Login and User Menu: a "Sign In" button for guests, Liferay's user
   personal bar for signed-in users.
3. Clarity Button: an editable link styled as a button, with type (solid,
   outline, borderless), style (primary, secondary), size (small, regular,
   large) and inverted (checkbox) options.
4. Clarity Card: editable image "card-image", text "category", text
   "card-title", rich text "summary" and link "card-link" (editable ids
   exactly as written, so they can be mapped later).
5. FAQ Question and Answer Pair: an accessible disclosure with editable
   text "main-text" (the question) and rich text "answer-text".

Deploy with scripts/deploy_site.sh, and check in the log that
addFragmentEntries ran and none of the fragments failed to compile.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Site Menu* → *Design* → *Fragments*: **Clarity Components** セットに 5 つのフラグメントがある。
2. **Search Button** → *Configuration* タブをクリックする: プロンプトの 5 つのオプションがある。
3. 同じフラグメントの *Code* タブのプレビュー: 検索アイコン。公開せずに閉じる。

![Design → Fragments: Clarity Components セットに Search Button、Login and User Menu、Clarity Button、Clarity Card、FAQ Question and Answer Pair がある。](screenshots/4-1-fragments.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 4.1-1** · *ブラウザー（管理者として）:* *Design* → *Fragments* → **Clarity Components** に Search Button、Login and User Menu、Clarity Button、Clarity Card、FAQ Question and Answer Pair があり、すべて承認済みで、下書きのものはない。
- **AC 4.1-2** · *ブラウザー（管理者として）:* Clarity Components セットの *Export* アクション（セット一覧の ⋮ メニュー）でダウンロードした ZIP で、Search Button の設定に `iconName`、`iconSize`、`link`、`hideLabel`、`buttonLabel` があり、プロンプトのデフォルト値を持つ。
- **AC 4.1-3** · *ブラウザー（管理者として）:* 同じエクスポートで、Clarity Card の HTML にエディタブル `card-image`、`category`、`card-title`、`summary`、`card-link` がある。

### 4.2 — カスタムフラグメントをマスターページに置く

🎯 **目標:** 両方のマスターページのヘッダーに、検索ボタンとログイン／ユーザーメニュー。検索ボタンは Search ページにリンクします。

**スキル:** `scaffold-fragment`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 4.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the scaffold-fragment and manage-pages skills.
In client-extensions/clarity-site, add the Search Button and Login and User
Menu fragments to the "Header User Actions" container of both master pages,
in that order. Configure the Search Button's link to the Search page
(/search-results). Deploy with scripts/deploy_site.sh (fragments before
pages: follow the deploy order the site-initializer rules describe), and
confirm on a rendered page as Guest that both appear.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで `http://localhost:8080/web/clarity/home` を開く: ヘッダーに検索アイコンと **Sign In** ボタンがある。
2. 検索アイコンをクリックする: Search ページに移動する。
3. プライベートウィンドウで、いずれかのペルソナとしてサインインする: **Sign In** ボタンが、ユーザーのアバターメニューに置き換わる。

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 4.2-1** · *ブラウザー（Guest として）:* Home のヘッダーに検索アイコンのリンクと **Sign In** ボタンがある。
- **AC 4.2-2** · *ブラウザー（Guest として）:* 検索アイコンのリンクが `/web/clarity/search-results` を指す。
- **AC 4.2-3** · *ブラウザー（Christian Carter として）:* Home のヘッダーに **Sign In** ボタンがなく、Christian のユーザーメニューがある。

### 4.3 — Home ページと FAQ ページのワイヤーフレームを作る

🎯 **目標:** Clarity の以前のサイトのようにレイアウトした Home ページと FAQ ページ。レベル 7 でコンテンツを入れる準備ができています。

**要件:** R4 · **スキル:** `manage-pages`、`scaffold-fragment`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 4.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using manage-pages, lay out two pages in client-extensions/clarity-site,
using the compositions in context-source/design-reference/compositions/
(page-composition-home.zip and page-composition-faq.zip) as the layout
reference. Unzip them to a temporary folder outside the workspace to read
them; don't import the zips.

Home: a "Banner" container holding a fixed-width "Banner Content"
container with a two-column grid (left: heading "Elevate Your Brand with
Premium Eyewear", a paragraph and a Clarity Button "Explore Products" to
/web/clarity/products; right: an Image fragment), a "Clarity Solutions
Promo" container with a "Content Wrapper" (heading, paragraph, Image), a
"See the Difference" section with three short value statements, a
"Helpful Articles" container (a heading only for now; Level 7 adds the
collection) and a "Distributor Promo" container (heading "Become a
Clarity Distributor", a paragraph and a Clarity Button to
/web/clarity/contact-us).

FAQ: a two-column grid with an Image fragment on the left and an "FAQ
Content" container on the right holding four "FAQ Section" containers, one
per FAQ category in context-source/content/faqs.json, each with a heading
(the category name) and nothing else yet; then a "Promoted Articles"
container with a heading.

Use Clarity Button and built-in fragments only, name every container as
written, and deploy with scripts/deploy_site.sh.
```

✅ **確認**（見るだけで、何も変更しません）:
1. **Home** を編集モード（右上の鉛筆アイコン）で開き → *Browser* パネル: コンテナーにプロンプトの名前が付いている。公開せずに離れる。
2. **FAQ** を編集モードで開き → *Browser* パネル: コンテナーにプロンプトの名前が付いている。公開せずに離れる。

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 4.3-1** · *ブラウザー（Guest として）:* Home に見出し *Elevate Your Brand with Premium Eyewear* と、Products ページへの **Explore Products** リンクがある。
- **AC 4.3-2** · *ブラウザー（Guest として）:* Home に見出し *Become a Clarity Distributor* と、Contact Us ページへのリンクがある。
- **AC 4.3-3** · *ブラウザー（Guest として）:* FAQ に 4 つのセクションがあり、`context-source/content/faqs.json` の 4 つの FAQ カテゴリーが見出しになっている。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に取り組みます。各問題で答えを 1 つ選びます。そのあと、インストラクターがクラス全体で答えを解説します。

**問題 1.** レベル 7 で Clarity Card の `card-title` エディタブルを記事のタイトルにマッピングした後、チームメイトがフラグメントの HTML でそのエディタブル ID を `title` に変えます。Home のカードはどうなりますか。

- **A.** 何も変わらない。マッピングは HTML 内の位置でエディタブルを追う。
- **B.** フラグメントがコンパイルできなくなるので、デプロイが失敗する。
- **C.** Liferay が名前の変更に気づき、マッピングを新しい ID に移す。
- **D.** タイトルのマッピングが外れ、デフォルトのテキストが表示される。

**問題 2.** レベル 7 では、作成者がカードのタイトルを CMS のフィールドにマッピングできる必要があります。そのために、フラグメントは何を用意しなければなりませんか。

- **A.** 作成者がフィールドを指定する、テキストの設定オプション。
- **B.** `card-title` のような ID を持つエディタブル。
- **C.** API からタイトルを取得する JavaScript 関数。
- **D.** カードをストラクチャーに結び付けるコンポジション。

**問題 3.** Clarity Button の CSS を変更し、フラグメントだけをデプロイします。Home はすでにこのボタンを使っています。Home には何が表示されますか。

- **A.** 新しいスタイル。ページはライブラリーからフラグメントのコードをその場で読む。
- **B.** 新しいスタイル。各訪問者のブラウザーのキャッシュが切れた後に。
- **C.** 古いスタイル。ページ自体がもう一度インポートされるまで。
- **D.** 新しいスタイル。ただし Liferay を再起動した後だけ。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 4.4 — ボーナス: 設定できるサインイン URL

🎯 **目標:** 作成者が、**Login and User Menu** フラグメントのサインインボタンの移動先 URL を、ハードコードではなくフラグメント設定で指定できる。プロンプトは自分で書きます。

✅ **成功の目安:**
1. ページエディターでフラグメントを選ぶと、URL のオプションが表示される。
2. そのオプションを変えると、*Sign In* の移動先が変わる。

### ⭐ 4.5 — ボーナス: レベル 4 を Playwright で確認する

🎯 **目標:** `tests/e2e/level-4.spec.ts`。レベル 4 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準を指すようにします。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとサインイン用のヘルパーを用意するのが 1.3 です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-4` を実行すると、レベル 4 の受け入れ基準ごとに 1 つ、その ID の名前が付いたテストが実行され、すべて成功する。
2. Primary Master Page で Search Button のリンクを `/home` に変えて公開し、テストをもう一度実行する: **AC 4.2-2** が失敗する。元に戻すには、`scripts/deploy_site.sh` でサイトを再デプロイし、もう一度実行する: すべて成功する。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功する。
