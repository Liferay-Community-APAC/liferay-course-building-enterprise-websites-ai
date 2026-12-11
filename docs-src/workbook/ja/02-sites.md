<!-- source-sha: 5886c2ef2dcb -->
# レベル 2 — サイト

⏱ **約 65 分**（講義とナレッジチェックを含む）· **前提:** レベル 1

**作るもの:** 公開に向けて設定した Clarity のパブリックなエンタープライズ Web サイトと、将来のディストリビューターポータル用の空のサイト。あわせて、Marketing Coordinator ロールに権限を与え、インスタンスがパブリックサイトを指すようにします。

<!-- walkthrough: level-2 -->

▶ **まず見る:** 2.1 から 2.5 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 6 分のウォークスルーです。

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
- **サイト:** 独自のメンバーと設定を持つページの集まり。サインインしていない訪問者は、パブリックサイトのパブリックページを見られます。
- **Site Menu（サイトメニュー）:** サイトの左側のパネルで、左上のアイコンで開きます。サイトの *People*、*Site Builder*、*Design*、*Configuration* の各セクションがあります。
- **サイトメンバー:** サイトに属するユーザー。メンバーは**サイトロール**によって、訪問者より多くのことができます。
- **インスタンス:** Liferay のインストール全体。設定には、サイトに属するもの（アドレス、言語、アクセシビリティ）と、インスタンスに属するもの（`http://localhost:8080/` の行き先など）があります。
- **仮想ホスト:** `www.clarityvisionsolutions.com` のように、サイトを直接開くドメイン名。
- **権限:** リソース（アプリケーションや項目の種類）に対する操作（VIEW、ADD、UPDATE…）で、ロールに与えるもの。

### 2.1 — Clarity の 2 つのサイトを作る

🎯 **目標:** **Clarity Public Enterprise Website** と **Clarity Distributor Portal**。どちらも空のサイトで、後のどのプロンプトからも指定できるよう、固定の外部参照コードを持ちます。

**要件:** R2 · **スキル:** `manage-sites`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 2.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-sites skill.
Create Clarity's two sites as blank sites (no template, no initializer),
as described in section 3 of context-source/clarity-brief.md:

- "Clarity Public Enterprise Website", external reference code
  clarity-public, friendly URL /clarity
- "Clarity Distributor Portal", external reference code
  clarity-distributor-portal, friendly URL /distributor-portal

If a site with that external reference code already exists, leave it as it
is and tell me. Read both back and show me their id, external reference
code, name and friendly URL. Add both to solution-index.yaml under R2.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Control Panel* → *Sites*: 両方のサイトが一覧にある。
2. **Clarity Public Enterprise Website** を開く: まだページがない。

![Control Panel → Sites。Clarity Public Enterprise Website と Clarity Distributor Portal が一覧にある。](screenshots/2-1-sites.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 2.1-1** · *API（管理者として）:* サイト `clarity-public` の名前が *Clarity Public Enterprise Website* で、フレンドリー URL が `/clarity` である。
- **AC 2.1-2** · *API（管理者として）:* サイト `clarity-distributor-portal` の名前が *Clarity Distributor Portal* で、フレンドリー URL が `/distributor-portal` である。

### 2.2 — メンバーを追加し、サイトロールを割り当てる

🎯 **目標:** パブリックサイトを作る人とコンテンツを提供する人が、適切なサイトロールを持つメンバーになっている。

**要件:** R1, R2 · **スキル:** `manage-sites`、`manage-roles-permissions`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 2.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-sites and manage-roles-permissions skills, set the members
of the site clarity-public:

- Walter Douglas has the site role Site Administrator.
- Christian Carter and Harper Roberts have the site role Site Content
  Contributor.
- Ian Miller and Clara Murphy are members with no extra site role.

Don't add any other member or role, and keep my own membership (I created
the site). Read the memberships and site roles back from Liferay and show
them as a table. Then tell me how I'd add a
whole user group as a site member, and whether you can do that through
the API on this release.
```

✅ **確認**（見るだけで、何も変更しません）:
1. パブリックサイトで、*Site Menu* → *People* → *Memberships* → *Users* タブ: Walter Douglas、Christian Carter、Harper Roberts、Ian Miller、Clara Murphy が一覧にある（それと、サイトを作ったあなた）。
2. Christian Carter の横の Actions メニュー（⋮）→ *Assign Site Roles*: **Site Content Contributor** が選択されている。保存せずに閉じる。

![パブリックサイトの Memberships 画面。Clarity Admin、Christian Carter、Walter Douglas、Ian Miller、Clara Murphy、Harper Roberts が表示されている。](screenshots/2-2-memberships.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 2.2-1** · *API（管理者として）:* `clarity-public` のメンバーは Walter Douglas、Christian Carter、Harper Roberts、Ian Miller、Clara Murphy、管理者で、それ以外にはいない。
- **AC 2.2-2** · *API（管理者として）:* `clarity-public` で、Walter Douglas がサイトロール Site Administrator を持ち、Christian Carter と Harper Roberts が Site Content Contributor を持つ。

📖 **なぜ重要か:** **ユーザーグループ**をサイトメンバーとして追加すると、その部署の現在と将来のメンバー全員がサイトメンバーになります。このリリースの Liferay のヘッドレス API ではそれができないので、エージェントは代わりに画面を教えてくれました。こうした設定にはこれからも何度か出会います。どんなときに UI が適したツールかを見極めることも、エージェントと働くことの一部です。

### 2.3 — パブリックサイトを設定する

🎯 **目標:** パブリックサイトが利用者を迎える準備ができている。説明、オープンなメンバーシップ、英語とスペイン語だけ、Liferay のアクセシビリティメニュー、そして仮想ホスト。

**要件:** R2 · **スキル:** `manage-sites`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 2.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-sites skill.
Configure the site clarity-public as described in section 3 of
context-source/clarity-brief.md:

1. Description: the text in the brief.
2. Membership type: Open.
3. Languages: a custom set with only English (United States), the default,
   and Spanish (Spain).
4. Turn on the accessibility menu for this site only.
5. Virtual host for the public pages: www.clarityvisionsolutions.com.
   Keep the friendly URL /clarity.

Prefer the headless APIs; for a setting they don't cover, use the site's
group-scoped OSGi configuration; if neither exists, don't use an
unsupported API: give me the exact screen and field to set it myself.
Put settings 1–4 in a re-runnable script, scripts/site_settings.py: you'll
re-apply them after later deploys.
Tell me which mechanism you used for each setting, read each one back, and
check the accessibility menu is NOT on for the Clarity Distributor Portal.
```

📋 **プロンプトの後に:**
1. エージェントが示した画面（*Site Menu* → *Configuration* → *Site Settings* → *Site Configuration* → *Site URL* → *Pages* → *Virtual Host*）で、仮想ホストを自分で設定し、保存します。

✅ **確認**（見るだけで、何も変更しません）。すべてパブリックサイトの *Site Menu* → *Configuration* → *Site Settings* の下で:
1. *Site Configuration* → *Details*: 説明があり、*Membership Type* が **Open**。
2. *Site Configuration* → *Site URL*: フレンドリー URL が `/clarity`、仮想ホストが `www.clarityvisionsolutions.com`。
3. *Localization*: English (United States) と Spanish (Spain) だけが *In Use*。
4. *Accessibility*: アクセシビリティメニューが有効。

![パブリックサイトの Site Settings → Localization。English (United States) と Spanish (Spain) が使用中。](screenshots/2-3-localization.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 2.3-1** · *API（管理者として）:* `clarity-public` のメンバーシップタイプが Open で、ブリーフの説明を持つ。
- **AC 2.3-2** · *API（管理者として）:* `clarity-public` の言語が、English (United States)（デフォルト）と Spanish (Spain) のちょうど 2 つである。
- **AC 2.3-3** · *ブラウザー（管理者として）:* `clarity-public` のパブリックページの仮想ホストが `www.clarityvisionsolutions.com` である。
- **AC 2.3-4** · *ブラウザー（管理者として）:* `clarity-public` のサイト設定ではアクセシビリティメニューが有効で、`clarity-distributor-portal` では有効でない。

⚠️ **一致しない場合:** `www.clarityvisionsolutions.com` がブラウザーで開かない: これは想定どおりです。仮想ホストは、その名前があなたのコンピューターに解決されるとき（`hosts` ファイルのエントリ）にだけ応答します。コース中は必要ありません。引き続き `http://localhost:8080/web/clarity` を使います。

### 2.4 — Marketing Coordinator ロールに権限を与える

🎯 **目標:** **Marketing Coordinator** ロールが、そのロールを持つ人が作業するサイトでコレクションとカテゴリーを管理でき、それ以上のことはできない。前後で Christian Carter として代理ログインして、効果を確かめます。

**要件:** R1 · **スキル:** `manage-roles-permissions`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 2.4` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

📋 **プロンプトの前に:**
1. Clarity Admin として *Global Menu* → *Control Panel* → *Users and Organizations* に行き、**Christian Carter** の横の Actions メニュー（⋮）をクリックして **Impersonate User** を選びます。
2. 開いたタブで `http://localhost:8080/web/clarity` に行きます。サイトにはレベル 3 までページがないため、Christian にはサイトの Not Found ページが表示され、開ける *Site Menu* もありません。このサイトのツールはまだ何も持っていません。このタブは開いたままにします。

💬 **プロンプト:**
```
Using the manage-roles-permissions skill, grant the regular role "Marketing
Coordinator", at company scope, the permissions a marketing coordinator
needs to curate what the site shows, and nothing beyond that:

- Collections: access the Collections application in site
  administration, view it, add collections, and view and update
  collections;
- Categories: access the Categories application in site administration,
  view it, add vocabularies and categories, and view and update
  categories.

Before granting anything, read the role's current permissions and list the
resource names and action keys you'll add, and why each is needed. Don't
grant PERMISSIONS, DELETE or any administrator action, and don't touch any
other role. Afterwards, read the role's permissions back and show me the
difference.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Control Panel* → *Roles* → **Marketing Coordinator** → *Define Permissions* → *Summary*: エージェントが挙げた権限があり、それ以外はない。
2. Christian Carter として代理ログインしているタブで、2 つのアプリケーションをアドレスで開く（レベル 3 でサイトにページができるまでは、そこへ行く *Site Menu* がありません）:
   - `http://localhost:8080/group/clarity/~/control_panel/manage?p_p_id=com_liferay_asset_list_web_portlet_AssetListPortlet`: *Collections* が開き、**New** ボタンがある。
   - `http://localhost:8080/group/clarity/~/control_panel/manage?p_p_id=com_liferay_asset_categories_admin_web_portlet_AssetCategoriesAdminPortlet`: *Categories* が開き、**Add New Vocabulary** がある。

   何も保存しない。終わったらタブを閉じる（ユーザーメニューの *Be Yourself Again*）。

![Marketing Coordinator ロールの権限のサマリー。すべてのサイトとアセットライブラリーでのカテゴリーとコレクション。](screenshots/2-4-permissions.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 2.4-1** · *API（管理者として）:* Marketing Coordinator ロールが、プロンプトのコレクションとカテゴリーの権限を持ち、PERMISSIONS と DELETE の操作は持たない。
- **AC 2.4-2** · *ブラウザー（Christian Carter として）:* パブリックサイトの *Collections* アプリケーションに **New** ボタンがあり、*Categories* に **Add New Vocabulary** がある。

📖 **なぜ重要か:** **通常**ロールの権限は会社スコープで適用されます。つまり、そのロールを持つ人が作業できるすべてのサイトで有効です。**サイト**ロールの権限は割り当てられたサイトの中だけで適用されます。Site Content Contributor があるのはそのためです。レベル 6 では、Liferay CMS のスペースが独自のメンバーシップとロールをその上に加えます。Christian がコンテンツ作成の権限を得るのはそこです。

### 2.5 — インスタンスがパブリックサイトを指すようにする

🎯 **目標:** `http://localhost:8080/` で Clarity のパブリックサイトが開き、ユーザーはサインインやサインアウトの後にそこに着く。

**スキル:** `manage-sites`

💬 **プロンプト:**
```
Use the manage-sites skill.
I want the instance's Home URL, Default Landing Page and Default Logout
Page to be /web/clarity. Check whether this release has a supported API or
OSGi configuration for these fields. If it has, set them and read them
back. If it hasn't, don't use an unsupported API and don't restart
Liferay: give me the exact screen and fields to set them myself.
```

📋 **プロンプトの後に:**
1. エージェントが画面を示した場合は、そこで 3 つのフィールドを設定し、保存します。

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Control Panel* → *Instance Settings* → *Platform* → *Instance Configuration* → *General*: 3 つのフィールドが `/web/clarity` になっている。
2. プライベートウィンドウで `http://localhost:8080/` を開く: アドレスは `/` のまま。Clarity のサイトにはレベル 3 までページがないため、今は Not Found ページが表示され、`http://localhost:8080/web/clarity` と同じページになる。レベル 3 からは、`/` に Clarity の Home ページが表示される。

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 2.5-1** · *ブラウザー（Guest として）:* `/` はリダイレクトせずに応答し（アドレスは `/` のまま）、`/web/clarity` と同じもの（同じページタイトル、同じサイト）を表示する。レベル 3 でサイトにページができるまでは、それは Not Found ページ。
- **AC 2.5-2** · *ブラウザー（Christian Carter として）:* `/c/portal/login` からサインインすると `/web/clarity` に着く。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に取り組みます。各問題で答えを 1 つ選びます。そのあと、インストラクターがクラス全体で答えを解説します。

**問題 1.** 2.4 では、**通常**ロール Marketing Coordinator に、会社スコープでコレクションを管理する権限を与えます。Christian はこのロールを持っています。Christian は、今どのサイトでコレクションを管理できますか。

- **A.** Christian が Site Content Contributor であるパブリックサイトだけ。
- **B.** ロールが通常ロールなので、Christian が作業できるすべてのサイト。
- **C.** Christian がサイトロールも持っているサイトだけ。
- **D.** どのサイトでもできない。各サイトが自分の設定で権限を与えるまでは。

**問題 2.** パブリックサイトのメンバーシップタイプは **Open** です。これで何ができるようになりますか。

- **A.** サインインしていない訪問者が、サイトのプライベートページを見られる。
- **B.** インスタンスのすべてのユーザーグループがサイトのメンバーになる。
- **C.** ワークフローでレビューされる限り、Guest がコンテンツを追加できる。
- **D.** サインインしたユーザーなら誰でも、承認なしでサイトに参加できる。

**問題 3.** 2.3 では、サイトの設定を再実行できるスクリプト `scripts/site_settings.py` にまとめます。コースで後からもう一度実行する必要があるのはなぜですか。

- **A.** サイトをデプロイするたびに、言語など一部の設定がリセットされるから。
- **B.** Liferay はサーバーを再起動するたびにサイトの設定を忘れるから。
- **C.** ヘッドレス API では保存できないので、代わりにスクリプトが保持するから。
- **D.** 設定は夜間に期限切れになり、毎朝適用し直す必要があるから。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 2.6 — ボーナス: レベル 2 を Playwright で確認する

🎯 **目標:** `tests/e2e/level-2.spec.ts`。レベル 2 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準を指すようにします。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとサインイン用のヘルパーを用意するのが 1.3 です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-2` を実行すると、レベル 2 の受け入れ基準ごとに 1 つ、その ID の名前が付いたテストが実行され、すべて成功する。
2. パブリックサイトで *Site Settings* → *Site Configuration* → *Details* → *Membership Type* を **Restricted** にして、テストをもう一度実行する: **AC 2.3-1** が失敗する。元に戻すには **Open** に戻し、もう一度実行する: すべて成功する。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功する。
