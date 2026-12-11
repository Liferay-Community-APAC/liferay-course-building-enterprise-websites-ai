<!-- source-sha: 457baf3b49c1 -->
# レベル 6 — Liferay CMS のコンテンツ

⏱ **約 70 分**（講義とナレッジチェックを含む）· **前提:** レベル 2 と 5

**作るもの:** Liferay CMS にある Clarity のコンテンツです。公開サイトに接続した 5 つのスペース、コンテンツの種類ごとにモデル化するストラクチャー、それを分類するボキャブラリー、そして Clarity の実際のエントリとファイルです。

<!-- walkthrough: level-6 -->

▶ **まず見る:** 6.1 から 6.4 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 6 分のウォークスルーです。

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
- **スペース（Space）:** Liferay CMS がコンテンツを保管する場所です。コンテンツを表示するサイトからは独立しています。各スペースには、独自のメンバー、フォルダー、ストラクチャー、カテゴリーがあります。
- **接続サイト（Connected site）:** スペースが接続しているサイトです。スペースのコンテンツは、接続されて初めてそのサイトに表示されます。
- **Connected Site Member:** 接続サイトのメンバーに、スペースの読み取り権限を与えるスペースロールです。
- **コンテンツストラクチャー:** *FAQ* や *Job Listing* のような、コンテンツの種類のフィールドです。公開すると、そのコンテンツ用の REST と GraphQL の API も生成されます。
- **ファイルストラクチャー:** *Event Image* のように、追加のフィールドを持つファイルです。
- **ボキャブラリー:** コンテンツの分類に使う、名前の付いたカテゴリーの集まりです（例: *FAQ*）。
- **Guest:** サインインしていない訪問者のロールです。

ℹ️ **注:** 以前のリリースでは、Clarity は *Classic* の Web コンテンツとアセットライブラリーを使っていました。このコースでは全体を通して新しい CMS を使います。スペースがアセットライブラリーに、コンテンツストラクチャーが Web コンテンツストラクチャーに代わります。

### 6.1 — スペースとそのメンバーを作る

🎯 **目標:** 5 つのスペース（Marketing、Branding、HR、Events、Products）。それぞれ公開サイトに接続し、適切な人をメンバーにします。

**要件:** R6 · **スキル:** `manage-cms`、`manage-roles-permissions`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 6.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-cms and manage-roles-permissions skills, create the five
Spaces listed in section 6 of context-source/clarity-brief.md, each with an
external reference code of the form space-<name in lowercase> and a short
description. Connect each one to the site clarity-public (searchable).

Members:
- Marketing: the Marketing user group as members; Clara Murphy as the
  Space's administrator.
- Branding and Products: the IT user group as members; Walter Douglas as
  administrator.
- HR: the Human Resources user group as members; Harper Roberts as
  administrator.
- Events: Clara Murphy as administrator; Christian Carter as a member.

Use the Space roles Liferay provides on this release; list them first and
tell me which you chose for "administrator" and "member". Read each Space's
connected sites and members back, then tell me what a member of the site
clarity-public who isn't a member of a Space can do in it.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *CMS*: 5 つのスペースが一覧にあります。
2. **Marketing** スペースを開き、その設定（歯車アイコン）→ *Members*: Marketing ユーザーグループと、管理者ロールの Clara Murphy がいます。
3. 同じ設定の *Connected Sites*: Clarity Public Enterprise Website があります。
4. **Christian Carter** に代理ログイン（*Impersonate User*）し（2.4 と同様）、*Global Menu* → *CMS* を開きます: Christian には、公開サイトのメンバーとして、そのサイトに接続されたすべてのスペースが見えます。
5. Christian のまま **HR** を開きます: 閲覧はできますが、**New** ボタンはありません。
6. Christian のまま **Marketing** を開きます: Christian は Marketing グループのメンバーとして、コンテンツを追加できます。何も追加しないでください。終わったらタブを閉じます。

![Liferay CMS → All Spaces: Marketing、Branding、HR、Events、Products。](screenshots/6-1-spaces.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 6.1-1** · *API（管理者として）:* スペース `space-marketing`、`space-branding`、`space-hr`、`space-events`、`space-products` が存在し、それぞれ `clarity-public` に接続されています。
- **AC 6.1-2** · *API（管理者として）:* 各スペースのメンバーと管理者が、プロンプトのとおりです（例: Marketing には Marketing ユーザーグループがいて、Clara Murphy がその管理者です）。
- **AC 6.1-3** · *ブラウザー（Christian Carter として）:* *CMS* に 5 つのスペースが表示され、HR の *View All Content* ページには **New** ボタンがありません。

📖 **なぜ重要か:** スペースをサイトに接続すると、サイトのメンバーにそのスペースの読み取り権限が与えられます（*Connected Site Member* スペースロール）。作成には、スペースのメンバーシップとスペースロールが必要です。サイトのメンバーに読ませてはいけないコンテンツがスペースにある場合は、このことを覚えておいてください。そのスペースはそのサイトに接続しないでください。

### 6.2 — Clarity のコンテンツストラクチャーをモデル化する

🎯 **目標:** 7 つのストラクチャー。**Article**、**FAQ**、**Announcement**、**Leadership Profile**、**Job Listing**、**Event Information**（コンテンツ）と **Event Image**（ファイル）で、それぞれ使うスペースに限定します。

**要件:** R6 · **スキル:** `manage-cms`、`manage-objects`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 6.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-cms skill, create these CMS structures, each accepted only
in the Space named, with an ERC of the form <NAME_IN_UPPER_SNAKE>_STRUCTURE,
a field ERC for every field, a field named "title" as the display title,
and categorization enabled. Model the fields on the matching file in
context-source/content/:

- Article (Marketing): title, headline (text), content (rich text),
  image (an attachment that links a file from the Space's Files).
- FAQ (Marketing): title (the question), answer (rich text).
- Announcement (Marketing): title, message (text, required), linkText
  (text, required), linkURL (text).
- Leadership Profile (Marketing): title (the person's name), jobTitle,
  bio (rich text), portrait (attachment linking a Space file).
- Job Listing (HR): title, roleOverview, keyResponsibilities,
  qualificationsAndSkills (all rich text).
- Event Information (Events): title, subtitleDescription (rich text),
  location (long text), startDateTime and endDateTime (date and time),
  ctaLink (text).
- Event Image (Events): a file structure with title (optional), the file
  (jpeg, jpg, png), and descriptionContext (long text).

Access expectations: members of a Space can add, view and update entries
of the structures that Space accepts, and add files to its Files folders;
only Space administrators can delete. Set this through the Space's roles,
not through regular roles.

Publish them, then read each one back and show its fields and its REST
path. Prove the access as Christian Carter (training password "learn") by
creating and deleting a throwaway FAQ in the Marketing Space: the create
must succeed and the delete must be refused.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *CMS* → *Structures*（左パネルの *Admin* セクションの下）: 7 つのストラクチャーが一覧にあります。
2. **Event Information** を開きます: フィールドとその型がプロンプトのとおりで、*Spaces* には **Events** だけがあります。保存せずに閉じます。

![Liferay CMS → Content Structures: Article、FAQ、Announcement、Leadership Profile、Job Listing、Event Information、Event Image の一覧。](screenshots/6-2-structures.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 6.2-1** · *API（管理者として）:* 外部参照コード `ARTICLE_STRUCTURE`、`FAQ_STRUCTURE`、`ANNOUNCEMENT_STRUCTURE`、`LEADERSHIP_PROFILE_STRUCTURE`、`JOB_LISTING_STRUCTURE`、`EVENT_INFORMATION_STRUCTURE`、`EVENT_IMAGE_STRUCTURE` の 7 つのストラクチャーが存在し、それぞれ自分のスペースでのみ受け付けられます。
- **AC 6.2-2** · *API（管理者として）:* Event Information には、日付と時刻のフィールドとして `startDateTime` と `endDateTime` があります。
- **AC 6.2-3** · *API（Christian Carter として）:* Marketing スペースでの FAQ の作成は成功し、その削除は拒否されます。（そのあと、テストが管理者としてそれを削除します。）

### 6.3 — ボキャブラリーを作る

🎯 **目標:** FAQ、Articles、職種のボキャブラリーとそのカテゴリーを、それを使うスペースに作ります。

**要件:** R6 · **スキル:** `manage-cms`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 6.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-cms skill, create these vocabularies, each with an ERC,
upserted so the prompt can run again:

- In the Marketing Space: "FAQ" (categories: the four FAQ categories in
  context-source/content/faqs.json) and "Articles" (Innovation, Industry,
  Style), both limited to the structures that use them.
- In the HR Space: "Region", "Location" and "Job Positions", with the
  categories in context-source/data/job-taxonomy.csv.

Access expectations: the vocabularies and categories are shown to site
visitors (in facets and on cards), so Guest has VIEW on them, nothing more.

Read the vocabularies and category counts back, and give me the link to
each Space's categories screen: the CMS doesn't list a Space's
vocabularies, but its group has Liferay's categories admin, at
/group/asset-library-<the Space's id>/~/control_panel/manage?p_p_id=com_liferay_asset_categories_admin_web_portlet_AssetCategoriesAdminPortlet
```

✅ **確認**（見るだけで、何も変更しません）:
1. エージェントが示した **HR** スペースのカテゴリー画面のリンクを開きます（管理者としてサインインした状態で）: **Location** に 14 のカテゴリーがあります。
2. **Marketing** スペースのリンクを開き、**FAQ** をクリックします: 4 つのカテゴリーがあります。

ℹ️ **注:** このリリースでは、*Global Menu* → *CMS* → *Categorization* には、すべてのスペースで共有されるボキャブラリーだけが表示され、スペース独自のボキャブラリーは CMS に表示されません。それを見るのは、上のカテゴリー画面です。リンクはレベル 9 のために取っておいてください。

![Marketing スペースのカテゴリー画面: FAQ、Articles、Blog Topics のボキャブラリーと、FAQ の 4 つのカテゴリー。](screenshots/6-3-faq-categories.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 6.3-1** · *API（管理者として）:* Marketing スペースに、4 つの FAQ カテゴリーを持つボキャブラリー FAQ と、Innovation、Industry、Style を持つ Articles があります。
- **AC 6.3-2** · *API（管理者として）:* HR スペースに、ボキャブラリー Region、Location（14 以上のカテゴリー）、Job Positions があります。

### 6.4 — Clarity のコンテンツとファイルを読み込む

🎯 **目標:** すべてのスペースに、Clarity の実際のコンテンツが、分類され、フォルダーに入り、画像付きで入っています。

**要件:** R6 · **スキル:** `manage-cms`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 6.4` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-cms skill, load Clarity's content into the Spaces from
context-source (paths in context-source/README.md). Upload each image once
as a file in the Space that uses it, in a folder named after its kind, and
link it from the entries:

- Marketing: the articles (folder "Articles", categorized with the
  Articles vocabulary), the FAQs (folder "FAQ", each categorized with its
  FAQ category), the announcement (folder "Announcements"), the
  leadership profiles (folder "Leadership") and the marketing images
  (Files, folder "Marketing Images").
- HR: the job listings (folder "Job Listings"), each categorized with its
  region, location and job position.
- Events: the event image as an Event Image in a Files folder "Venues
  Gallery", and the event in a Contents folder "Events", both from
  context-source/content/events.json. Put the leadership portraits in a
  Marketing Files folder "Leadership".
- Branding: every file in context-source/assets/branding/ (Files).
- Products: every file in context-source/assets/products/ (Files).

Access expectations: these entries and files are for the public website,
so published entries and their linked files in Marketing, HR, Events,
Branding and Products must be viewable by Guest (VIEW, and DOWNLOAD_FILE
for files), including entries and files created later: set it in each
Space's default permissions too. Nothing else for Guest: no add, update or
delete.

Write a small, re-runnable script in scripts/ (Python or Node) instead of
issuing hundreds of calls by hand, upserting by ERC. Run it, and show me a
count of entries and files per Space and folder. Then prove Guest access
by fetching one FAQ and one file with no credentials.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *CMS* → **Marketing** → *Contents* → *FAQ*: 8 つの FAQ があります。
2. **What is your return policy?** を開きます: 回答があり、サイドパネルの *Categorization* で **Returns and Exchanges** が割り当てられています。保存せずに閉じます。
3. どれか 1 つの FAQ の Actions メニュー → *Permissions*: **Guest** には *View* だけがあります。保存せずに閉じます。
4. *Global Menu* → *CMS* → **HR** → *Contents* → *Job Listings*: 10 件の求人があります。
5. *Global Menu* → *CMS* → **Events** → *Files* → *Venues Gallery*: イベントの画像にプレビューが表示されます。

![Liferay CMS → Contents: Clarity の記事、FAQ、お知らせ、リーダーシップのプロフィール、求人の一覧。](screenshots/6-4-contents.png)

🧪 **受け入れ基準**（⭐ エクストラにあるこのレベルの Playwright チェックがテストする内容）:

- **AC 6.4-1** · *API（管理者として）:* Marketing スペースの *FAQ* フォルダーに 8 つの FAQ があり、それぞれ FAQ カテゴリーを 1 つ持っています。*What is your return policy?* には *Returns and Exchanges* があります。
- **AC 6.4-2** · *API（管理者として）:* HR スペースの *Job Listings* フォルダーに 10 件の求人があり、それぞれ地域、勤務地、職種を持っています。
- **AC 6.4-3** · *API（Guest として）*（認証情報なし）: Marketing スペースの FAQ 1 つとファイル 1 つを読み取れます。
- **AC 6.4-4** · *API（管理者として）:* Events スペースの *Venues Gallery* フォルダーにイベントの画像があり、*Events* フォルダーにイベントがあります。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトが動いている間に取り組みます。各問題で答えを 1 つ選んでください。そのあと、インストラクターがクラスで答えを解説します。

**問題 1.** Christian は公開サイトのメンバーですが、HR スペースのメンバーではありません。HR スペースで、Christian はコンテンツを閲覧できますが、**New** ボタンは表示されません。なぜでしょうか。

- **A.** Christian の Marketing Coordinator ロールが HR スペースをブロックしている。
- **B.** HR をサイトに接続すると、サイトのメンバーに読み取り権限が与えられる。
- **C.** インスタンスのすべてのユーザーが、すべてのスペースを読み取れる。
- **D.** HR のコンテンツは公開済みで、公開済みのコンテンツは読み取り専用である。

**問題 2.** 6.2 で、Christian は Marketing スペースに使い捨ての FAQ を作り、それを削除しようとしますが、削除は拒否されます。なぜでしょうか。

- **A.** スペースロールが、メンバーに追加と更新は許可するが、削除は許可しない。
- **B.** 公開済みのコンテンツは、管理者でも誰も削除できない。
- **C.** Christian の通常ロールに削除の権限が含まれていない。
- **D.** エントリは UI でしか削除できず、API では削除できない。

**問題 3.** 6.4 では、各スペースの **デフォルト権限** にも Guest の VIEW を設定します。それがないと何が問題になるでしょうか。

- **A.** 何も問題ない。公開サイトでは Guest はもともとすべてを見られる。
- **B.** 訪問者にはエントリは見えるが、その画像が見えない。
- **C.** サインインしたサイトのメンバーにもコンテンツが見えない。
- **D.** あとで作られたエントリが訪問者から見えない。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 6.5 — ボーナス: イベントを画像と関連付ける

🎯 **目標:** **Event Information** に、**Event Image** を指し、複数の画像を選べる関連コンテンツのフィールドがあり、再度公開されていて、ショーケースのイベントがその画像と関連付けられています。プロンプトは自分で書きます。

✅ **成功の目安:**
1. イベントを編集すると、Event Image のファイルだけを一覧するピッカーが表示されます。
2. 複数の画像を選べます。

### ⭐ 6.6 — ボーナス: Playwright でレベル 6 を確認する

🎯 **目標:** `tests/e2e/level-6.spec.ts`。レベル 6 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準に向けてください。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行ってください。スイートとそのサインイン用ヘルパーを準備します。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-6` を実行すると、レベル 6 の受け入れ基準ごとに 1 つ、それぞれ ID の名前が付いたテストが動き、すべて成功します。
2. HR スペースの設定 → *Connected Sites* で公開サイトの接続を解除し、もう一度テストを実行します: **AC 6.1-1** が失敗します。元に戻すには、もう一度 searchable で接続し、テストを再実行します: すべて成功します。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功します。
