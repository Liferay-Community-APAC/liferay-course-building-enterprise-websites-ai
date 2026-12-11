<!-- source-sha: 9b7988a64411 -->
# レベル 9 — ヘッドレス API: レガシーデータのインポート

⏱ **約 55 分**（講義とナレッジチェックを含む）· **前提:** レベル 6、7、8

**作るもの:** 旧ポータルから移す Clarity のレガシーのブログ記事、記事、商品、オフィスの所在地です。エージェントが使っているのと同じ API を通して移します。その API を自分でも見てみます。

<!-- walkthrough: level-9 -->

▶ **まず見る:** 9.1 から 9.3 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 5 分のウォークスルーです。

🔄 **まず、コースの最新の更新を取得します。** コースのリポジトリーは、コース中にプロンプト、スキル、キャッチアップキットの修正で変わることがあります。VS Code のターミナルで、ワークスペースのルートで次を実行します。
```bash
git pull --ff-only
```
`Already up to date.` と出ても、更新されたファイルの一覧が出ても、最新の状態です。代わりに git が拒否した場合（自分の変更が邪魔をしている、または fast-forward できない場合）は、エージェントに次のように頼みます。
```
Get the latest course updates from origin main without losing my work. If
my uncommitted changes are in the way, stash them, pull, and reapply them.
If my branch has commits of its own, merge origin main. Show me which
files changed. If there's a conflict, stop and tell me instead of
resolving it.
```
そのあと、新しいエージェントのセッションを始めます（方法はワークブックの *Working rules* にエージェントごとに書いてあります）。これで、エージェントが更新されたスキルを読みます。

**用語**
- **ヘッドレス API:** サイト、ページ、コンテンツ、ユーザー、コマースなどを扱う Liferay の REST（と GraphQL）のエンドポイントです。これまでエージェントが行ったことは、すべてこれを通っています。
- **API Explorer:** `http://localhost:8080/o/api` のページです。すべてのヘッドレスエンドポイントの説明があり、ブラウザーで実行できます。
- **バッチエンドポイント:** JSON 配列をまるごと 1 回のリクエストで受け取り、非同期のタスクとして処理するエンドポイントです。
- **インポートタスク:** バッチリクエストが作る非同期のタスクです。ステータスが *COMPLETED* になるまでポーリングします。
- **Blog ストラクチャー:** ブログ記事のための Liferay CMS の組み込みストラクチャーで、Blogs アプリケーション（このリリースではメンテナンスモード）に代わるものです。そのエントリは、自分で作ったストラクチャーと同じようにスペースに置かれます。

### 9.1 — エージェントが使う API を探索する

🎯 **目標:** API Explorer でエンドポイントを自分で見つけ、読み、実行できるようになります。

**パート 1 — 自分でエンドポイントを実行する**

📋 **プロンプトの前に:**
1. Clarity Admin としてサインインしたまま、`http://localhost:8080/o/api` を開きます。
2. *REST Applications* メニューで **headless-admin-user/v1.0** を選び、**GET /my-user-account** を見つけて *Execute* をクリックします。

✅ **確認**（見るだけで、何も変更しません）:
1. 応答はあなた自身のユーザーです。セットアップでエージェントが行ったのと同じ呼び出しです。

![/o/api の API Explorer。エージェントが呼び出した API、Headless Admin User が表示されています。](screenshots/9-1-api-explorer.png)

**パート 2 — エージェントがバッチエンドポイントを見つける**

💬 **プロンプト:**
```
Using the liferay MCP server's discovery tools (or the OpenAPI spec at
/o/<module>/openapi.json if MCP isn't available), find the endpoints you'd
use to: (1) create an entry of Liferay CMS's built-in Blog structure, with
a cover image and a category, in the Marketing Space, (2) create Article entries in the Marketing Space in one
batch request, (3) create products in one batch request, (4) add
categories to a vocabulary in one batch request. For each, give me the
REST application, method and path, the request body's key fields, and how
I'd find the operation in the API Explorer. Don't call any of them yet.
```

✅ **確認**（見るだけで、何も変更しません）:
1. API Explorer で、エージェントが挙げた 4 つの操作を、エージェントが挙げた REST アプリケーションの下でそれぞれ見つけます。
2. それぞれのリクエストボディのスキーマを読みます。フィールドがエージェントの説明と一致しています。

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 9.1-1** · *ブラウザー（管理者として）:* `/o/api` の API Explorer に、REST アプリケーション `headless-admin-user/v1.0` と `headless-batch-engine/v1.0` が表示されます。

### 9.2 — レガシーのブログ記事と記事をインポートする

🎯 **目標:** レガシーのブログ記事が Marketing スペースの **Blog** エントリになり、Blog ページに表示されます。また、3 つのレガシー記事が API を通して Marketing スペースにインポートされます。

**要件:** R9 · **スキル:** `manage-cms`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 9.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-cms and manage-pages skills.
Import Clarity's legacy content from context-source/legacy-import/:

1. legacy-blog-post.json as an entry of the built-in CMS Blog structure
   in the Marketing Space, folder "Blog": upload its image as a file in
   the Space (Files folder "Blog Images") and use it as the cover image;
   categorize it with a "Blog Topics" vocabulary in the Marketing Space
   (Innovation, Industry, Style, Fashion; create it if it doesn't exist,
   limited to the Blog structure, Guest VIEW). The entry and its image are
   viewable by Guest.
2. legacy-articles.json as Article entries in the Marketing Space's
   "Articles" folder, in ONE batch request, categorized with the Articles
   vocabulary, linking the image file already in the Space.
3. In client-extensions/clarity-site: a dynamic collection "Blog Posts"
   (Blog entries of the Marketing Space, newest first), a Collection Display
   of it on the Blog page rendered with Clarity Cards (cover image,
   category, title, subtitle as the summary, link to the entry), and a display page template "Blog
   Post" for the Blog structure, on the Primary Master Page, marked
   default. Deploy.

For the batch, show me the request you send and poll the import task until
it completes; report its status and processed count. Then list what was
created, and fetch the Blog page and the post's display page as Guest.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *CMS* → **Marketing** → *Contents* → *Blog*: **Things I Find Interesting in Eyewear** がカバー画像付きであります。
2. 同じスペースの *Articles*: 記事が 6 件になっています。
3. プライベートウィンドウで **Blog** を開きます。記事がカードとして表示されます。クリックすると、表示ページにタイトル、画像、本文が表示されます。
4. `http://localhost:8080/o/api` で、エージェントが報告したバッチタスクに **GET** を実行します（*headless-batch-engine* → `/import-task/{importTaskId}`）。`executeStatus` が **COMPLETED** です。

![訪問者から見た Blog ページ。レガシーの記事が、カバー画像と Fashion カテゴリー付きの Clarity Card として表示されています。](screenshots/9-2-blog.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 9.2-1** · *API（管理者として）:* Marketing スペースの *Blog* フォルダーに、カバー画像と Blog Topics のカテゴリーが付いた *Things I Find Interesting in Eyewear* があります。
- **AC 9.2-2** · *API（管理者として）:* Marketing スペースの *Articles* フォルダーに、記事が 6 件以上あります。
- **AC 9.2-3** · *ブラウザー（Guest として）:* Blog に記事がカードとして表示され、そのリンクから、記事のタイトルと画像を表示する Blog Post 表示ページが開きます。

📖 **なぜ重要か:** CMS のストラクチャーには専用のバッチエンドポイントがありません。エージェントは、ストラクチャーのデリゲート名（`C_Article`）とスペースをスコープにして、汎用のバッチエンジンを使いました。

### 9.3 — レガシーの商品とオフィスの所在地をインポートする

🎯 **目標:** 8 つのレガシー商品がカタログに入り、12 の新しいオフィスの所在地が HR スペースの **Location** ボキャブラリーに入ります。どちらもバッチリクエストで行います。

**要件:** R9 · **スキル:** `commerce-catalogs`、`manage-cms`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 9.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the commerce-catalogs and manage-cms skills.
From context-source/legacy-import/:

1. legacy-products.json: create the products in the Clarity Eyewear catalog
   in ONE batch request (headless-commerce-admin-catalog), with their ERCs,
   category (Clarity Products vocabulary), SKU and price, specifications,
   and the image of the matching category from the Marketing Space's files.
2. legacy-locations.json: add the locations to the HR Space's "Location"
   vocabulary in ONE batch request.

For each batch, show the request, poll the task until it completes and
report status and counts. Then assign the new location "Morocco,
Casablanca" to the job listing "Retail Associate" as an example.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Commerce* → *Products*: 商品が 11 件あります（自分の 3 件と、レガシーの 8 件）。
2. **Eyeglasses** のカテゴリーページに商品が表示されるようになっています。
3. HR スペースのカテゴリー画面（6.3 のリンク。必要ならエージェントにもう一度聞きます）→ **Location**: カテゴリーが 26 件あります。
4. 求人 **Retail Associate** を開きます。カテゴリーに *Morocco, Casablanca* が含まれています。

![インポート後の Commerce → Products。レガシーの商品が自分の商品と並んで表示され、すべて Clarity Eyewear カタログに入っています。](screenshots/9-3-products.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 9.3-1** · *API（管理者として）:* Clarity Eyewear に、`legacy-products.json` の 8 件を含めて 11 件以上の商品があります。
- **AC 9.3-2** · *ブラウザー（Guest として）:* Eyeglasses のカテゴリーページに、商品が 1 件以上表示されます。
- **AC 9.3-3** · *API（管理者として）:* HR スペースの Location ボキャブラリーにカテゴリーが 26 件以上あり、求人 *Retail Associate* に *Morocco, Casablanca* が付いています。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に解きます。各問題で答えを 1 つ選びます。そのあと、講師がクラス全体で答えを解説します。

**問題 1.** エージェントがバッチリクエストを送ると、すぐに応答が返ります。この応答から何がわかりますか?

- **A.** すべての項目がエラーなくインポートされたこと。
- **B.** データが検証を通ったこと（まだ保存はされていない）。
- **C.** インポートを実行するタスクが作られたことだけ。
- **D.** 何もわからない。バッチリクエストは空の応答を返す。

**問題 2.** CMS の **Article** ストラクチャーには専用のバッチエンドポイントがありません。エージェントはどうやって 3 つの記事を 1 回のリクエストでインポートしましたか?

- **A.** スペースをスコープにした、汎用のバッチエンジンを通して。
- **B.** できなかったので、代わりに 3 回リクエストを送った。
- **C.** どんなコンテンツも受け付ける Blogs のバッチエンドポイントを通して。
- **D.** サイトイニシャライザーに追加してデプロイして。

**問題 3.** Clarity のレガシーのブログ記事は、Blogs アプリケーションの記事ではなく、CMS の組み込み **Blog** ストラクチャーのエントリになります。なぜですか?

- **A.** Blogs アプリケーションはカバー画像を保存できないから。
- **B.** Blog ストラクチャーのエントリのほうが Blog ページで速く読み込まれるから。
- **C.** Blogs の記事は公開サイトに表示できないから。
- **D.** このリリースでは Blogs がメンテナンスモードだから。

## ⭐ エクストラ

早く終わった人向けの任意の演習です。次のレベルはこれに依存しません。

### ⭐ 9.4 — ボーナス: Playwright でレベル 9 を確認する

🎯 **目標:** レベル 9 の受け入れ基準（🧪）ごとに 1 つのテストを持つ `tests/e2e/level-9.spec.ts` を、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準を指すように変えます。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとサインイン用のヘルパーを用意する演習です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-9` を実行すると、レベル 9 の受け入れ基準ごとに、その id の名前を付けた 1 つのテストが実行され、すべて成功します。
2. 求人 *Retail Associate* からカテゴリー *Morocco, Casablanca* を外して、もう一度テストを実行します。**AC 9.3-3** が失敗します。元に戻すには、カテゴリーを付け直して、もう一度実行します。すべて成功します。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功します。
