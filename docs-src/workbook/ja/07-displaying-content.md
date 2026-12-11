<!-- source-sha: 7705df079594 -->
# レベル 7 — コンテンツの表示: マッピング、表示ページ、コレクション

⏱ **約 90 分**（講義とナレッジチェックを含む）· **前提:** レベル 3、4、6

**作るもの:** Clarity のページに、CMS のコンテンツのコピーではなく、コンテンツそのものを表示します。Home、FAQ、お知らせバーは Marketing スペースから読み込み、記事とリーダーシップのプロフィールには、それぞれ専用のページができます。

<!-- walkthrough: level-7 -->

▶ **まず見る:** 7.1 から 7.5 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 6 分のウォークスルーです。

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
- **マッピング:** フラグメントの編集可能な画像、テキスト、リンクを、コンテンツのフィールドに結び付けることです。コンテンツが変わると、ページも更新されます。
- **表示ページテンプレート:** ストラクチャーのすべてのアイテムに、それぞれの URL で専用のページを与える 1 つのテンプレートです。
- **手動コレクション:** 選んだアイテムだけを、選んだ順に持つリストです。
- **ダイナミックコレクション:** ルール（ストラクチャー、カテゴリーなど）に一致するものを持つリストです。
- **Collection Display:** コレクションをページに描画するフラグメントです。アイテムごとに 1 つのフラグメントを使います。

### 7.1 — Home ページの画像を Marketing のファイルにマッピングする

🎯 **目標:** Home ページの画像とマスターページのロゴが、ページ上のコピーではなく、スペースのファイルから来るようにします。

**要件:** R7 · **スキル:** `manage-pages`、`manage-cms`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 7.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using manage-pages and manage-cms, map the Home page's images in
client-extensions/clarity-site to files in the Marketing Space instead of
literal images:

- Banner image: home-banner-narrow-no-background
- Clarity Solutions Promo image: sunglasses-on-shelves
- Clarity Solutions Promo "Content Wrapper" background image:
  gradient-overlay
- Distributor Promo background image: home-promotion

Also make the Banner Content, Clarity Solutions Promo, See the Difference
and Helpful Articles containers fixed width.

In both master pages, map the "Header Branding" Image to the Branding
Space's logo-name-vector file and the "Footer Branding" Image (primary
master only) to logo-full-name-vector, each linking to the Home page and
no wider than 200px. Find each file in the Space by
its title, map by a reference that survives a rebuild (an ERC, not a
numeric id) if the format allows it, and tell me which form you used.
Deploy, then fetch Home as Guest and list the image URLs it renders.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Home** を開きます: バナーにはアイウェアの画像が、プロモーションにはグラデーションの上に棚の写真が表示されます。
2. 同じウィンドウで、ヘッダーとフッターに Clarity のロゴが表示されます。クリックすると Home に移動します。
3. 管理者として **Home** を編集モードで開き、バナーの *Image* フラグメント → その *image-square* 要素を選びます: 画像は Marketing のファイルです。*Source Selection* は、ページがファイルそのものを参照している場合（通常の結果）は **Direct**、エージェントがファイルにマッピングした場合は **Mapping** になります。どちらも正解です。公開せずに離れます。

![7.1 の後、訪問者に見える Home: ティールのお知らせバー、Clarity のロゴ、アイウェアの画像付きのバナーの見出し。](screenshots/7-1-home.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 7.1-1** · *ブラウザー（Guest として）:* Home のバナー、プロモーション、グラデーション、販売代理店の画像がすべて読み込まれ、それぞれ Marketing スペースのファイルから来ています。
- **AC 7.1-2** · *ブラウザー（Guest として）:* ヘッダーのロゴは Branding スペースの `logo-name-vector` ファイルで、Home にリンクし、幅は 200px 以下です。

### 7.2 — 記事とリーダーシップのプロフィールの表示ページテンプレート

🎯 **目標:** すべての Article とすべての Leadership Profile に専用のページがあり、それぞれ 1 つのテンプレートから描画されます。

**要件:** R3、R7 · **スキル:** `manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 7.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using manage-pages, add two display page templates to
client-extensions/clarity-site, both marked default for their structure:

- "Article", for the Article CMS structure, on the Primary Master Page:
  title, headline, image and content, mapped to the entry's fields.
- "Leadership Profile", for the Leadership Profile structure, on the
  Secondary Master Page, laid out like
  context-source/design-reference/compositions/display-composition-leadership-profile.zip:
  portrait on the left; name, job title and bio on the right.

Deploy, then fetch one article's and one profile's display page URL as
Guest and confirm they render their own fields. Give me both URLs.
```

✅ **確認**（見るだけで、何も変更しません）:
1. エージェントが示した 2 つの URL をプライベートウィンドウで開きます: それぞれ自分のコンテンツを表示します。
2. *Site Menu* → *Design* → *Page Templates* → *Display Page Templates*: **Article** と **Leadership Profile** が *Default* になっています。

![Nigel Cook の Leadership Profile 表示ページ: 左にポートレート、右に名前、役職、経歴。](screenshots/7-2-leadership.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 7.2-1** · *API（管理者として）:* 表示ページテンプレート Article と Leadership Profile が存在し、それぞれのストラクチャーのデフォルトです。
- **AC 7.2-2** · *ブラウザー（Guest として）:* Article の表示ページにはタイトルと見出しが、Leadership Profile の表示ページには名前、役職、経歴が表示されます。

⚠️ **一致しない場合:** 表示ページが Guest に *404* を返す場合は、スペースのコンテンツを Guest が閲覧できないか、スペースがサイトに接続されていない可能性があります。両方を確認するよう、エージェントに頼んでください。

📖 **なぜ重要か:** エージェントは、画像と添付ファイルを、ファイルの数値 ID でマッピングしました。この ID は Liferay のインスタンスごとに異なるため、ツリーのこの部分は自分のインスタンスに結び付いています。実際のプロジェクトでは、別の環境にデプロイする前に、名前で ID を調べて書き換えるスクリプトでこれに対処します（エクストラを参照）。

### 7.3 — Helpful Articles: Home のコレクション

🎯 **目標:** Clarity の記事の **Helpful Articles** コレクションを、各記事の表示ページにリンクする Clarity Card として Home に表示します。

**要件:** R7 · **スキル:** `manage-pages`、`scaffold-fragment`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 7.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-pages and scaffold-fragment skills.
In client-extensions/clarity-site, create a dynamic collection "Helpful
Articles" of the Article entries in the Marketing Space, newest first, at
most 3 items. On Home, put a Collection Display of it in the "Helpful
Articles" container, one column on mobile, without pagination, rendering
each item with the Clarity Card fragment: card-image → image, category →
the entry's Articles category, card-title → title, summary → headline,
card-link → the entry's display page. Deploy and check as Guest that the
three cards render with their links.
```

✅ **確認**（見るだけで、何も変更しません）:
1. **Home** に記事のカードが 3 つ表示されます。1 つをクリックすると、その表示ページが開きます。
2. *Site Menu* → *Site Builder* → *Collections* → **Helpful Articles** を開きます: ダイナミックコレクションで、アイテムタイプは *Article*、スコープは Marketing スペースです。

![Home の Helpful Articles セクション: 画像、カテゴリー、タイトル、要約を持つ 3 つの Clarity Card。](screenshots/7-3-helpful-articles.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 7.3-1** · *ブラウザー（Guest として）:* Home の Helpful Articles セクションに 3 つのカードが、最新の Article を先頭に表示され、それぞれ画像、カテゴリー、タイトル、要約を持っています。
- **AC 7.3-2** · *ブラウザー（Guest として）:* 各カードのリンクで、その Article の表示ページが開きます。

### 7.4 — ダイナミックコレクションによる FAQ ページ

🎯 **目標:** 4 つのダイナミックコレクション（FAQ カテゴリーごとに 1 つ）を FAQ ページに描画し、その下に Helpful Articles を表示します。

**要件:** R7 · **スキル:** `manage-pages`、`scaffold-fragment`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 7.4` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-pages and scaffold-fragment skills.
In client-extensions/clarity-site, create four dynamic collections named
"FAQ - <category>", one per FAQ category, each holding the FAQ entries of
the Marketing Space that have that category. On the FAQ page:

- set the left Image fragment to the Marketing file
  glasses-vertical-banner-with-text-lg;
- in each "FAQ Section", under its heading, a Collection Display of the
  matching collection, showing all items without pagination, each item
  rendered with the FAQ Question and Answer Pair fragment (main-text →
  title, answer-text → answer);
- in "Promoted Articles", the Helpful Articles collection as Clarity Cards,
  as on Home;
- "FAQ Content" and "Promoted Articles" fixed width.

Deploy and check as Guest that every question appears under its category.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **FAQ** を開きます: 4 つのセクションに、それぞれの質問があります。
2. *Returns and Exchanges* の下で **What is your return policy?** を展開します: 回答が表示されます。
3. *Site Menu* → *Site Builder* → *Collections*: 4 つの **FAQ - …** ダイナミックコレクションが一覧にあります。
4. **FAQ - Retail Partners** を開きます: そのフィルターは *Retail Partners* カテゴリーです。

![FAQ ページ: 左にバナー画像、そして質問を一覧する 4 つの FAQ セクション。](screenshots/7-4-faq.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 7.4-1** · *ブラウザー（Guest として）:* FAQ に、4 つのカテゴリーの下に合計 8 つの FAQ が表示されます。
- **AC 7.4-2** · *ブラウザー（Guest として）:* *What is your return policy?* を展開すると、その回答が表示されます。

### 7.5 — お知らせバー

🎯 **目標:** Primary Master Page のお知らせバーが、最新のお知らせを、Clarity のブランドカラーの上で、すべてのページに表示します。

**要件:** R7 · **スキル:** `manage-pages`、`theme-and-design`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 7.5` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-pages and theme-and-design skills.
In client-extensions/clarity-site, create a dynamic collection
"Announcements" of the Announcement entries in the Marketing Space. In the
Primary Master Page's "Header Announcement Bar": a Collection Display of
it showing one item, without pagination, with an "Announcement" container
per item (flex row, centered, vertical padding spacer 2) holding a
Paragraph mapped to message and a Clarity Button (borderless, primary,
small, inverted) whose text maps to linkText and whose link maps to
linkURL. Give the bar the "Color Brand Primary" background and the
paragraph the "Color Neutral 0" text color from Clarity Theme CSS. Deploy
and check every page using the primary master shows it.
```

✅ **確認**（見るだけで、何も変更しません）:
1. Sign In 以外の任意のページを開きます: ヘッダーの上のティールのバーに、*See Clarity's latest eyewear innovations!* と、Products への **Learn more** リンクが表示されます。

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 7.5-1** · *ブラウザー（Guest として）:* Home と FAQ の両方に、公開済みの最新の Announcement のメッセージとそのリンクを持つお知らせバーが表示されます（レベル 10 の後は *Spring into Style with Clarity…*）。

⚠️ **一致しない場合:** デプロイ後にバーが空の場合、または *Design* → *Masters* に Primary Master Page がない場合は、もう一度デプロイしてください。イニシャライザーが、マスターページが参照するコレクションより先にマスターページをインポートすることがあり、新しいインスタンスでは、そのマスターをまるごと飛ばすことがあります。



## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトが動いている間に取り組みます。各問題で答えを 1 つ選んでください。そのあと、インストラクターがクラスで答えを解説します。

**問題 1.** Marketing が、Marketing スペースの `gradient-overlay` ファイルを新しいバージョンに置き換えます。Home ページはどうなるでしょうか。

- **A.** 誰かがページを編集して再公開するまで、何も変わらない。
- **B.** 次のサイトのデプロイの後に、新しい画像が表示される。
- **C.** ページを編集しなくても、すぐに新しい画像が表示される。
- **D.** マッピングが古いバージョンを指しているので、画像が壊れる。

**問題 2.** Marketing スペースで新しい Article が公開されます。**Helpful Articles**（ダイナミック、新しい順、最大 3 つ）と、手動コレクション **Editor's Picks** はどうなるでしょうか。

- **A.** 両方がそれを、それぞれ先頭のアイテムとして表示する。
- **B.** Helpful Articles はそれを追加し、Editor's Picks は変わらない。
- **C.** 編集者が更新するまで、どちらも変わらない。
- **D.** Editor's Picks はそれを表示し、Helpful Articles は表示しない。

**問題 3.** 新しい UAT 環境に `clarity-site` をデプロイします。表示ページは描画されますが、ファイル ID でマッピングした画像が何も表示されません。なぜでしょうか。

- **A.** UAT のスペースがまだサイトに接続されていない。
- **B.** ツリーにあるファイル ID はローカルにしか存在しない。
- **C.** UAT では、表示ページで画像をマッピングできない。
- **D.** UAT は新しいファイルを配信する前に再起動が必要である。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 7.6 — ボーナス: 手動コレクションを手作業で作る

🎯 **目標:** 2 つの Article エントリを持つ手動コレクション **Editor's Picks** を、Blog ページに Clarity Card として表示します。コレクションは手作業で作り、Blog ページのプロンプトは自分で書きます。

**スキル:** コレクションにはなし。自分で行います

📋 **プロンプトの前に:**
1. *Site Menu* → *Site Builder* → *Collections*: 2 つの Article エントリを持つ手動コレクション **Editor's Picks** を作ります。

💬 **プロンプト:** 自分で書きます。**Editor's Picks** を Blog ページに Clarity Card として表示するよう、エージェントに頼みます。

✅ **成功の目安:**
1. Blog ページに、選んだ 2 つの記事が、選んだ順に表示されます。

📖 **なぜ重要か:** 手動コレクションは、選んだアイテムだけを、選んだ順に持ちます。このリリースでは、サイトイニシャライザーは CMS コンテンツの手動コレクションを作れず、コレクションを書き込む API もないため、これは自分で作ります。

### ⭐ ボーナス: ファイル ID を名前で調べる（7.2 の後）

🎯 **目標:** 表示ページがマッピングしているファイルの ID を名前で調べ、別の環境にデプロイする前に書き換えるスクリプト。プロンプトは自分で書きます。

✅ **成功の目安:**
1. エージェントが、スクリプトと、名前で調べた ID を見せてくれます。

📖 **なぜ重要か:** エージェントは、画像と添付ファイルをファイルの数値 ID でマッピングしました。この ID は Liferay のインスタンスごとに異なります。名前で調べれば、ツリーをどの環境にも持っていけます。

### ⭐ 7.7 — ボーナス: Playwright でレベル 7 を確認する

🎯 **目標:** `tests/e2e/level-7.spec.ts`。レベル 7 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準に向けてください。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行ってください。スイートとそのサインイン用ヘルパーを準備します。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-7` を実行すると、レベル 7 の受け入れ基準ごとに 1 つ、それぞれ ID の名前が付いたテストが動き、すべて成功します。
2. *Site Builder* → *Collections* → **Helpful Articles** で、アイテムの最大数を 2 にして、もう一度テストを実行します: **AC 7.3-1** が失敗します。元に戻すには、`scripts/deploy_site.sh` でサイトを再デプロイし、テストを再実行します: すべて成功します。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功します。
