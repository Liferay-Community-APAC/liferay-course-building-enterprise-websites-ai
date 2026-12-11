<!-- source-sha: 8328b71f8df4 -->
# レベル 8 — Commerce: カタログ、商品、商品ページ

⏱ **約 60 分**（講義とナレッジチェックを含む）· **前提:** レベル 4 と 6

**作るもの:** Commerce のカタログに入った Clarity の商品を、公開サイトにカテゴリーごとに表示し、商品ごとに専用のページを用意します。Clarity のサイトは商品を紹介しますが、注文は受け付けません。訪問者はカテゴリーごとに商品を見て、営業に問い合わせます。

<!-- walkthrough: level-8 -->

▶ **まず見る:** 8.1 から 8.5 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 5 分のウォークスルーです。

🔄 **まず、コースの最新の更新を取得します。** コースのリポジトリーは、プロンプト、スキル、キャッチアップキットの修正により、コース中に変わることがあります。VS Code のターミナルで、ワークスペースのルートで次を実行します。
```bash
git pull --ff-only
```
`Already up to date.` と出ても、更新されたファイルの一覧が出ても、最新の状態です。git が拒否した場合（自分の変更が邪魔になっている、または fast-forward できない場合）は、エージェントに次のように頼みます。
```
Get the latest course updates from origin main without losing my work. If
my uncommitted changes are in the way, stash them, pull, and reapply them.
If my branch has commits of its own, merge origin main. Show me which
files changed. If there's a conflict, stop and tell me instead of
resolving it.
```
そのあと、新しいエージェントのセッションを始めて（方法はワークブックの *Working rules* にエージェントごとに書かれています）、更新されたスキルを読ませます。

**用語**
- **カタログ:** Liferay Commerce が商品を整理する入れ物です。
- **仕様（Specification）:** 説明付きの商品の属性（Frame Material、Frame Color など）で、*仕様グループ* にまとめられます。
- **チャネル:** Liferay Commerce が商品を販売する経路です。サイトは、チャネルにリンクされて初めて商品を表示します。
- **ファセット:** カテゴリーや仕様などの値で、訪問者が結果の一覧を絞り込めるウィジェットです。
- **ウィジェットテンプレート:** ウィジェットがアイテムを表示する方法を変える、自分で追加するテンプレートです。

### 8.1 — Clarity Eyewear カタログとその仕様

🎯 **目標:** **Clarity Eyewear** カタログ、**Frame Description** 仕様グループ、そして 3 つの仕様（Frame Material、Frame Color、Frame Size）。

**要件:** R8 · **スキル:** `commerce-catalogs`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 8.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the commerce-catalogs skill, create the "Clarity Eyewear" catalog
(currency USD, language en_US, with an ERC), a specification group "Frame
Description" (key frame-description, priority 10), and three
specifications in it: Frame Material (key frame-material, used in faceted
navigation), Frame Color (key frame-color, used in faceted navigation) and
Frame Size (key frame-size), each with a short description. Upsert by key or
ERC. Read them back.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Commerce* → *Catalogs*: **Clarity Eyewear** が一覧にあります。
2. *Global Menu* → *Commerce* → *Specifications* → *Specification Labels*: 3 つのラベルがあり、デフォルトのグループは *Frame Description* です。
3. 同じ画面で、Frame Material と Frame Color が *Use in Faceted Navigation* になっています。

![Commerce → Specifications: Frame Description グループの 3 つのラベル。Frame Material と Frame Color はファセットナビゲーションに使われます。](screenshots/8-1-specifications.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 8.1-1** · *API（管理者として）:* カタログ Clarity Eyewear が、通貨 USD、言語 en_US で存在します。
- **AC 8.1-2** · *API（管理者として）:* 仕様 `frame-material`、`frame-color`、`frame-size` がグループ `frame-description` にあり、Frame Material と Frame Color だけがファセットナビゲーションに使われます。

### 8.2 — 商品を作る

🎯 **目標:** `context-source/data/products.csv` にある 3 つの商品を、カテゴリー、仕様、画像、AI が書いた説明付きで作ります。

**要件:** R8 · **スキル:** `commerce-catalogs`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 8.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the commerce-catalogs skill, create the products in
context-source/data/products.csv in the Clarity Eyewear catalog as simple
products, each with an ERC, its category from the "Clarity Products"
vocabulary (create that vocabulary with Eyeglasses, Sunglasses, Contacts
and Lenses at the instance's global scope if it doesn't exist), its tags,
the specification values in the file, its image (priority 10, titled like
the product), a short description from the file, and a full description of
about 120 words that you write in a friendly tone. Publish them. Read them
back with their categories, specifications and image count.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Commerce* → *Products*: 3 つの商品があります。*Eyeglasses* にはまだ何もありません。いくつかはレベル 9 でインポートします。
2. **Classic Aviator Sunglasses** を開きます: *Details* に説明と **Sunglasses** カテゴリーが表示されます。
3. *Specifications* に Metal、Gold、54-20 があります。
4. *Media* に画像があります。

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 8.2-1** · *API（管理者として）:* `context-source/data/products.csv` の 3 つの商品が Clarity Eyewear で公開され、それぞれカテゴリー、仕様の値、1 つ以上の画像を持っています。
- **AC 8.2-2** · *API（管理者として）:* Classic Aviator Sunglasses は、仕様の値 Metal、Gold、54-20 を持っています。

📖 **なぜ重要か:** Liferay の AI Creator は、商品エディターの中で説明を書きます。ここでは、エージェントが書きました。インストラクターが両方を見せます。

### 8.3 — 公開サイトのチャネル

🎯 **目標:** 公開サイトにリンクされた **Clarity Public** チャネル（サイトタイプ B2B）。

**スキル:** `commerce-catalogs`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 8.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the commerce-catalogs skill, create a channel "Clarity Public" (type
site, currency USD) linked to the site clarity-public, with the Commerce
site type B2B. Read it back, with the linked site.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Commerce* → *Channels* → **Clarity Public**: *Type* タブに **Clarity Public Enterprise Website** が表示されます。
2. *General* タブに *Commerce Site Type* **B2B** が表示されます。

![Clarity Public チャネルの General タブ。Commerce サイトタイプは B2B です。](screenshots/8-3-channel.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 8.3-1** · *API（管理者として）:* チャネル Clarity Public（USD）が `clarity-public` にリンクされています。*ブラウザー（管理者として）:* その *General* タブに Commerce サイトタイプ B2B が表示されます（これを返す API はありません）。

### 8.4 — Products ページのカテゴリーカード

🎯 **目標:** Products ページに、4 つの商品カテゴリーを、ウィジェットテンプレートを使ってカードとして表示します。

**要件:** R8 · **スキル:** `manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 8.4` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-pages skill.
In client-extensions/clarity-site, on the Products page, add a fixed-width
"Commerce Categories" container with the Commerce Categories Navigation
widget configured on the Clarity Products vocabulary (no root category),
displayed with a new widget template "Clarity Category Cards" (a
Commerce Categories Navigation template): a bento grid of cards in the
order Eyeglasses, Sunglasses, Contacts, Lenses, with widths 8/4/4/8, each
card with its category image (the Marketing files eyeglasses, sunglasses,
contacts and lenses), name, description and an "Explore" button to the
category's page. Look the images up by name with a script before deploying
rather than hard-coding ids, and make sure Guest can see the vocabulary
and its categories. Use the site initializer's ddm-templates for the
widget template. Deploy and check the page as Guest.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Products** を開きます: ベントーレイアウトで 4 つのカテゴリーカードが表示されます。
2. *Site Menu* → *Design* → *Templates* → *Widget Templates*: **Clarity Category Cards** が一覧にあります。

![Products ページ: Eyeglasses、Sunglasses、Contacts、Lenses が、Explore ボタン付きの画像カードとしてベントーレイアウトで並んでいます。](screenshots/8-4-products.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 8.4-1** · *ブラウザー（Guest として）:* Products に、Eyeglasses、Sunglasses、Contacts、Lenses の 4 つのカテゴリーカードがこの順で表示され、それぞれ読み込まれた画像と **Explore** リンクを持っています。
- **AC 8.4-2** · *ブラウザー（管理者として）:* *Design* → *Templates* → *Widget Templates* に Clarity Category Cards があります。

### 8.5 — Product List ページと商品の表示ページ

🎯 **目標:** **Explore** をクリックすると、そのカテゴリーの商品がカードとして一覧され、各商品には **Product Details** 表示ページテンプレートから作られたページがあります。

**要件:** R8 · **スキル:** `manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 8.5` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-pages skill.
In client-extensions/clarity-site:

1. On the Product List page: a Category Content widget under a banner,
   a Search Bar (searching everything), Search Options (empty searches
   allowed), a Category Facet and a Specification Facet in the left
   column, and a Commerce Search Results widget in the right column using a
   new widget template "Clarity Search Results Cards" (product image, name,
   category names and the frame-material specification as a badge).
   Make Product List the channel's default category display page.
2. A display page template "Product Details" for products, on the Primary
   Master Page, marked default: product name, SKU and description mapped to
   the product, a Clarity Button "Contact Sales" linking to /contact-us, a
   "Specifications" section listing each specification's name and value,
   and an "Attachments" section.

Deploy, then check as Guest: open a category from Products, then a product.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Products** を開き、**Sunglasses** の *Explore* をクリックします: カテゴリーのページにファセット（Category、Frame Color、Frame Material）が表示されます。
2. 同じページで、**Classic Aviator Sunglasses** がカードとして表示されます。
3. それをクリックします: そのページに、名前、SKU、説明、3 つの仕様、**Contact Sales** ボタンが表示されます。

![Sunglasses カテゴリーのページ: 左にファセット、右に Classic Aviator Sunglasses のカード。](screenshots/8-5-category.png)

![Classic Aviator Sunglasses の商品ページ: 名前、SKU、説明、Contact Sales ボタン、仕様。](screenshots/8-5-product.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 8.5-1** · *ブラウザー（Guest として）:* Sunglasses の **Explore** で、Category、Frame Color、Frame Material のファセットと Classic Aviator Sunglasses のカードを持つカテゴリーのページが開きます。
- **AC 8.5-2** · *ブラウザー（Guest として）:* Classic Aviator Sunglasses のページに、名前、SKU、説明、3 つの仕様、そして Contact Us への **Contact Sales** リンクが表示されます。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトが動いている間に取り組みます。各問題で答えを 1 つ選んでください。そのあと、インストラクターがクラスで答えを解説します。

**問題 1.** 2 つ目のサイトを作り、ページに Commerce Search Results ウィジェットを追加します。カタログには 11 の商品がありますが、何も表示されません。最も可能性の高い原因は何でしょうか。

- **A.** 商品が新しいサイトで公開されていない。
- **B.** Guest が Clarity Eyewear カタログを見られない。
- **C.** ウィジェットにまだウィジェットテンプレートがない。
- **D.** 新しいサイトがチャネルにリンクされていない。

**問題 2.** 訪問者はサングラスをフレームのサイズで絞り込みたいのですが、Specification Facet には Frame Color と Frame Material しか表示されません。なぜでしょうか。

- **A.** Frame Size がファセットナビゲーションに使われていない。
- **B.** ファセットは最大 2 つの仕様しか表示しない。
- **C.** 商品に Frame Size の値がない。
- **D.** Frame Size が Frame Description グループにない。

**問題 3.** Marketing は、Products ページのカテゴリーカードに **New** バッジを付けたいと考えています。その変更はどこに入れるでしょうか。

- **A.** 各商品の新しいフィールド。
- **B.** Clarity Products ボキャブラリーのカテゴリー。
- **C.** Clarity Category Cards ウィジェットテンプレート。
- **D.** Clarity Theme CSS の ::before ルール。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 8.6 — ボーナス: Playwright でレベル 8 を確認する

🎯 **目標:** `tests/e2e/level-8.spec.ts`。レベル 8 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準に向けてください。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行ってください。スイートとそのサインイン用ヘルパーを準備します。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-8` を実行すると、レベル 8 の受け入れ基準ごとに 1 つ、それぞれ ID の名前が付いたテストが動き、すべて成功します。
2. *Commerce* → *Specifications* で、Frame Color の *Use in Faceted Navigation* のチェックを外し、もう一度テストを実行します: **AC 8.1-2** が失敗します。元に戻すには、もう一度チェックを入れ、テストを再実行します: すべて成功します。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功します。
