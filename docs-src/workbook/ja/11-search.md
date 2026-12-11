<!-- source-sha: 55ffa2ad5d88 -->
# レベル 11 — 検索: 求人、ブループリント、イベント

⏱ **約 55 分**（講義とナレッジチェックを含む）· **前提:** レベル 6、7

**作るもの:** Clarity の CMS の求人を対象にした、ブループリントで調整された Open Positions の求人検索と、今後の採用イベントだけを表示する Events ページです。

<!-- walkthrough: level-11 -->

▶ **まず見る:** 11.1 から 11.3 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 4 分のウォークスルーです。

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
- **検索ウィジェット:** Search Bar、Search Results、ファセット、Search Options、Custom Filter です。訪問者がコンテンツを探して絞り込むページを作ります。1 つのページ上のウィジェットは、すべて 1 つの検索を共有します。
- **Search Blueprint:** *クエリ要素*（フィルター、ブーストなど）の集まりで、ページに手を加えずに、結果の絞り込みとスコア付けの方法を変えます。
- **検索要素:** 自分で作り、ブループリントで使うクエリ要素です。
- **Blueprints Options:** ページの検索にブループリントを適用するウィジェットです。
- **コレクションプロバイダー:** Collection Display がコレクションと同じように表示できる、項目の提供元です。ブループリントもその 1 つになれるので、Collection Display でその結果を表示できます。
- **有効期限:** CMS エントリの表示を止めるべき日付です。*期限切れ* のエントリはコレクションから外れます。11.3 の無料キーの手順では、過去のイベントにこれを使います。

🔑 **Free Tier キーを使っていますか?** Search Blueprints、検索要素、Blueprints Options ウィジェットは Liferay Enterprise Search の一部で、Free Tier には含まれません（*セットアップ* の S.2 を参照）。11.1 は書かれたとおりに動きます。11.2 と 11.3 には、下にそれぞれ **無料キーの手順** があり、無料キーにある機能（Custom Filter ウィジェットと、有効期限付きエントリのコレクション）で同じ結果にたどり着きます。どちらのキーかわからない場合は、*Global Menu* → *Applications* を見ます。**Blueprints** がなければ、無料キーの手順に従います。

### 11.1 — Open Positions の求人検索

🎯 **目標:** Open Positions を、実際に使える求人検索にします。検索バー、ボキャブラリーごとにグループ化したカテゴリーファセット、結果があり、空の検索も許可します。Careers ページからリンクします。

**要件:** R11 · **スキル:** `manage-search`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 11.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-search and manage-pages skills.
In client-extensions/clarity-site, build the Open Positions page as a job
search, laid out like this: a "Banner" container with a heading and a
Search Bar widget (minimum width 500px); then a fixed-width "Search Results
and Options" container holding a two-column grid: left, a Category Facet
showing all vocabularies, grouped by vocabulary (write a facet widget
template "Clarity Search Category" if the default display can't group);
right, Search Results. Under the grid, a Search Options widget with "Allow
Empty Searches" on. Also give the Careers page a banner with a Clarity
Button "Explore Open Positions" linking to Open Positions.

The CMS job listings must be searchable from the public site (the HR Space
is connected to it). Deploy, then search as Guest for "Developer" and list
what the results show.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Careers** を開き、**Explore Open Positions** をクリックします。Open Positions が開きます。
2. *Developer* を検索します。2 つの Web 開発者の求人が表示されます。
3. ファセットの *Location* グループで *Remote* をクリックします。結果が絞り込まれます。

![「Developer」を検索した Open Positions。左に Job Positions、Location、Region でグループ化されたファセット、右にカテゴリー付きの求人が表示されています。](screenshots/11-1-open-positions.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 11.1-1** · *ブラウザー（Guest として）:* Careers に、Open Positions への **Explore Open Positions** リンクがあります。
- **AC 11.1-2** · *ブラウザー（Guest として）:* Open Positions で *Developer* を検索すると、2 つの Web 開発者の求人が表示されます。
- **AC 11.1-3** · *ブラウザー（Guest として）:* ファセットがカテゴリーを Job Positions、Location、Region でグループ化し、*Remote* を選ぶと結果が絞り込まれます。

### 11.2 — 求人だけを残し、アソシエイトを上位にするブループリント

🎯 **目標:** **Boost Associate Job Listings** ブループリントです。Job Listing エントリだけを残し、*Associate* の職種を先頭にして、Open Positions に適用します。

**要件:** R11 · **スキル:** `manage-search`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 11.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-search and manage-pages skills.
Create a Search Blueprint "Boost Associate Job Listings" (ERC
BOOST_ASSOCIATE_JOB_LISTINGS) that 1) filters to Job Listing CMS entries
only, using the field that identifies an object entry's definition (read
the indexed fields of one job listing first to find it), and 2) boosts
results whose title matches all the keywords of "Associate". Use the
search-experiences REST API; validate the blueprint with its
preview/search endpoint before saving. Then add a Blueprints Options
widget with this blueprint to the Open Positions page in
client-extensions/clarity-site, under Search Options, and deploy. Search
"Engineer" as Guest and show the order of results before and after.
```

🔑 **無料キーの手順**（Blueprints なし）: Open Positions に、非表示の **Custom Filter** ウィジェットを 2 つ置いて同じ結果にします。1 つは絞り込み用、もう 1 つはブースト用です。
```
Using the manage-search skill, on the Open Positions page in
client-extensions/clarity-site, add two Custom Filter widgets under
Search Options, both invisible and immutable: 1) "Job Listings Only",
occur "filter", a term query that keeps only Job Listing CMS entries,
on the field that identifies an object entry's definition (read the
indexed fields of one job listing first to find it and its value);
2) "Associate First", occur "should", boost 100, a match query for
"Associate" on the English title field. Deploy, then search "Engineer"
and run an empty search as Guest, and show the order of results.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Applications* → *Blueprints* → **Boost Associate Job Listings** を開く → *Preview* で *Associate* を検索します。Associate の求人が先頭に来て、FAQ や記事は表示されません。保存せずに閉じます。*無料キー:* この手順は飛ばします。代わりに、管理者として Open Positions を編集モードで開きます。Search Options の下に 2 つの Custom Filter ウィジェットがあります（訪問者には表示されません）。
2. **Open Positions** で空の検索を実行します。求人だけが表示され、Associate のものが先頭です。

![Applications → Blueprints。Boost Associate Job Listings と、11.3 の Future Events があります。](screenshots/11-2-blueprints.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 11.2-1** · *API（管理者として）:* ブループリント *Boost Associate Job Listings* が存在します。*無料キー:* Guest として Open Positions で *Engineer* を検索すると、求人だけが表示され、*Associate Optical Engineer (Level 2)* が先頭です。
- **AC 11.2-2** · *ブラウザー（Guest として）:* Open Positions での空の検索で、求人だけが表示され、Associate のものが先頭です。

### 11.3 — 今後の採用イベントを表示する Events ページ

🎯 **目標:** **Events** ページです。その *Upcoming Events* の一覧は、コレクションプロバイダーとして使う **Future Events** ブループリントから来ます。まだ始まっていないイベントだけを、近い順に表示します。

**要件:** R11 · **スキル:** `manage-search`、`manage-cms`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 11.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-search, manage-cms and manage-pages skills.
1. Create the hiring events in context-source/content/hiring-events.json
   as Event Information entries in the Events Space, in a Contents folder
   "Hiring Events", dated relative to today as the file says, viewable by
   Guest.
2. Create a search element "Future Events" that keeps only Event
   Information entries whose start date and time is after now, and a
   blueprint "Future Events", enabled as a collection provider for Event
   Information, with that element, sorted by start date ascending. Read
   one event's indexed fields first to find the date field's name and
   type.
3. In client-extensions/clarity-site, add an Events page (/events) on the
   Primary Master Page with an "Upcoming Events" container: a heading
   "Upcoming Events" and a Collection Display of that collection
   provider, flex column, no pagination (don't set "display all items"),
   each item a Heading (H4, title)
   and a Paragraph (location). Add Events to the Footer Resources Menu
   after Careers. Deploy and check as Guest.
```

🔑 **無料キーの手順**（Blueprints なし）: 各イベントに開始日時と同じ **有効期限** を設定し、すでに始まったイベントを期限切れにして、Event Information エントリを有効期限の順に並べた動的コレクションで表示します。
```
Using the manage-cms and manage-pages skills:
1. Create the hiring events in context-source/content/hiring-events.json
   as Event Information entries in the Events Space, in a Contents folder
   "Hiring Events", dated relative to today as the file says, viewable by
   Guest. Then set the expiration date of every Event Information entry
   in the Events Space (Level 6's showcase too) to its start date and
   time. Liferay refuses an expiration date in the past, so expire the
   events that already started with the entry's expire endpoint instead.
2. In client-extensions/clarity-site, add a dynamic collection "Upcoming
   Events" of Event Information entries from the Events Space, ordered by
   expiration date ascending, and an Events page (/events) on the
   Primary Master Page with an "Upcoming Events" container: a heading
   "Upcoming Events" and a Collection Display of that collection, flex
   column, no pagination (don't set "display all items"), each item a
   Heading (H4, title) and a Paragraph (location). Add Events to the
   Footer Resources Menu after Careers. Deploy and check as Guest.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Events** を開きます。*Upcoming Events* に **Summer Job Fair**、**Campus Recruiting Event**、**Clarity Vision Showcase 2027** が近い順に表示され、過去の *Spring Job Fair* は表示されません。
2. *Global Menu* → *Applications* → *Blueprints* → **Future Events** → *Preview*: 同じ 3 つが同じ順序で表示されます。*無料キー:* 代わりに、Events スペースの *Hiring Events* フォルダーを開きます。*Spring Job Fair* は **Expired** で、ほかは承認済みで、それぞれ有効期限が付いています。

ℹ️ **注:** 無料キーの手順では、イベントは期限切れになって初めて一覧から外れます。DXP 2026.Q3 は、有効期限が過ぎても CMS エントリを自動では期限切れにしません。実際のサイトでは、編集者（またはスケジュールされたジョブ）が、各イベントの開始時にそれを期限切れにします。スペースでイベントを選び、*Expire* を選びます。ブループリントの手順ではこれは不要です。検索のたびに開始日時と現在時刻を比べるからです。

![Events ページ。Upcoming Events に Summer Job Fair、Campus Recruiting Event、Clarity Vision Showcase 2027 が場所付きで表示されています。](screenshots/11-3-events.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 11.3-1** · *ブラウザー（Guest として）:* Events に *Summer Job Fair*、*Campus Recruiting Event*、*Clarity Vision Showcase 2027* がこの順に表示され、*Spring Job Fair* は表示されません。
- **AC 11.3-2** · *API（管理者として）:* Footer Resources Menu で、Events が Careers のすぐ後にあります。

📖 **なぜ重要か:** 元の BEWL コースでは、ここで Calendar ウィジェットを使っていました。このリリースではカレンダーのイベントに REST API がないため、このコースではイベントを Liferay CMS に置きます。そこならエージェントが作成でき、ブループリントで検索できます。無料キーの手順はそのトレードオフを示しています。コレクションはエントリに保存されているものでしか並べ替えや絞り込みができないので、「今後」であることをコンテンツ自体で最新に保つ必要があります。一方、ブループリントは検索時にそれを計算します。



## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に解きます。各問題で答えを 1 つ選びます。そのあと、講師がクラス全体で答えを解説します。

**問題 1.** *Boost Associate Job Listings* ブループリントを保存しましたが、Open Positions にはまだ FAQ や記事が表示されます。何が足りませんか?

- **A.** ページ上の Blueprints Options ウィジェット。
- **B.** 求人がブループリントを反映するための再インデックス。
- **C.** 新しいブループリントを読み込むための Liferay の再起動。
- **D.** ブループリントを公開サイトのデフォルトに設定すること。

**問題 2.** 訪問者が何も入力せずに Open Positions を開きます。**Allow Empty Searches** がない場合、何が表示されますか?

- **A.** すべての求人が新しい順に。
- **B.** キーワードを入力するまで結果なし。
- **C.** キーワードを求めるエラー。
- **D.** ブーストによる Associate の求人だけ。

**問題 3.** *Summer Job Fair* の 1 週間後、誰もページを編集していないのに、それが Upcoming Events に表示されなくなりました。なぜですか?

- **A.** その検索が、現在より後に始まるイベントだけを残すから。
- **B.** 夜間のジョブが、始まったイベントを非公開にするから。
- **C.** 誰かが手動コレクションからそれを外したから。
- **D.** 終了時にイベントのカテゴリーが変わったから。

## ⭐ エクストラ

早く終わった人向けの任意の演習です。次のレベルはこれに依存しません。

### ⭐ 11.4 — ボーナス: 外部 ID で従業員を検索して見つける

🎯 **目標:** Clarity の福利厚生システムは、従業員を登録 ID で識別しています。ブループリントを使って、Ian Miller をその ID で見つけられるようにします。プロンプトは自分で書きます。

⚠️ **始める前に:** ID は User にリレーションを持つ専用のオブジェクトに保存します。Liferay はシステムエンティティの拡張に Custom Fields よりオブジェクトを推奨していますが、このリリースでは **User** に追加したオブジェクトのフィールドを検索インデックスに入れないため、ブループリントはそれでユーザーを見つけられません。カスタムオブジェクトのエントリはインデックスされます。

✅ **成功の目安:**
1. **registrationId** という Text フィールドを持ち、従業員名をタイトルにした、会社スコープの **Benefits Registration** オブジェクトがあり、**User** システムオブジェクトにリレーションを持っています。
2. Ian Miller に、registrationId が `555777` で、彼のユーザーにリレーションを持つ Benefits Registration があります。
3. **Registration ID** ブループリントが Benefits Registration エントリだけを残し、検索キーワードでそれらに一致させます。
4. エージェントがブループリントとキーワード `555777` で `POST /o/search/v1.0/search` を呼び出します。応答は Ian Miller の登録だけを返します。

### ⭐ 11.5 — ボーナス: Playwright でレベル 11 を確認する

🎯 **目標:** レベル 11 の受け入れ基準（🧪）ごとに 1 つのテストを持つ `tests/e2e/level-11.spec.ts` を、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準を指すように変えます。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとサインイン用のヘルパーを用意する演習です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-11` を実行すると、レベル 11 の受け入れ基準ごとに、その id の名前を付けた 1 つのテストが実行され、すべて成功します。
2. *Applications* → *Blueprints* → **Boost Associate Job Listings** でブースト要素をオフにして保存し、もう一度テストを実行します。**AC 11.2-2** が失敗します。元に戻すには、もう一度オンにして、もう一度実行します。すべて成功します。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功します。
