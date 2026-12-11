<!-- source-sha: b8da6b8209b2 -->
# レベル 10 — ワークフローと公開

⏱ **約 50 分**（講義とナレッジチェックを含む）· **前提:** レベル 1、6、7

**作るもの:** Clarity の記事とお知らせの承認ステップです。Christian が提出し、Clara がレビューします。承認されるまで、訪問者には何も表示されません。

<!-- walkthrough: level-10 -->

▶ **まず見る:** 10.1 から 10.3 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 5 分のウォークスルーです。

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
- **ワークフロー:** *提出* と *公開* の間に入るレビューのステップです。項目は待機し、レビュー担当者に通知が届き、レビュー担当者が承認または却下します。
- **Single Approver:** Liferay に付属するワークフローで、新しいコンテンツをレビュー担当のロールに送ります。
- **ワークフロータスク:** レビュー担当者が *My Workflow Tasks* で見つけ、自分に割り当てて、承認または却下するレビュー項目です。
- **Process Builder:** ワークフロー定義の一覧と編集を行う画面です。
- **ペルソナとして操作する:** エージェントがペルソナの認証情報で認証します。そのため Liferay はそのユーザーの権限を適用し、そのユーザーを作成者またはレビュー担当者として記録します。

ℹ️ **注:** ページの変更をまとめてリリースする Liferay の **Publications** は、このリリースでは後継のないメンテナンスモードです。そのため、このコースでは公開にワークフローを使います。

### 10.1 — Marketing の記事の承認ワークフロー

🎯 **目標:** **Article** エントリの新規作成と編集が、公開前に Content Manager の承認を必要とするようにします。

**要件:** R10 · **スキル:** `manage-object-logic`、`manage-cms`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 10.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-object-logic and manage-cms skills, make the Article CMS
structure go through the Single Approver workflow in the Marketing Space,
with the Content Manager role as the reviewer (Clara Murphy holds it).
Use the workflow definition Liferay ships; if its reviewer roles don't
include Content Manager, publish a copy named "Clarity Article Approval"
that does, instead of editing the original. Read back which workflow is
now linked to Article in the Marketing Space.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *CMS* → *Content Structures* → **Article** → *Workflow* タブ: *Workflow per Space* の下で、**Marketing** がエージェントの挙げたワークフローを使っています。
2. *Global Menu* → *Applications* → *Process Builder* → そのワークフローを開き、レビュータスクを選びます。割り当てに **Content Manager** が含まれています（一覧が *and N more* で終わっている場合は展開します）。保存せずに閉じます。

![Process Builder。Clarity Article Approval ワークフローが、Liferay の Single Approver と並んで公開されています。](screenshots/10-1-workflows.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 10.1-1** · *API（管理者として）:* Marketing スペースで、Article が、レビュータスクを Content Manager ロールに割り当てるワークフローにリンクされています。

### 10.2 — Christian が記事を提出し、Clara が承認する

🎯 **目標:** 記事が、Christian の下書きから Clara の承認を経て、公開サイトに出ます。

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 10.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

**パート 1 — Christian が提出する**

💬 **プロンプト:**
```
Authenticating as Christian Carter (christian.carter@clarityvisionsolutions.com,
training password "learn"), not as the admin, create an Article in the
Marketing Space's "Articles" folder: title "Clarity x Almanac Optics",
headline "Summer 2027 Collaboration", content "Eyewear enthusiasts rejoice!
Fan favorites Clarity and Almanac Optics have joined forces for a
collaborative collection.", image: the Space file revolutionizing_industry,
category: Industry from the Articles vocabulary. Submit it for workflow
rather than saving it as a draft. Show me its status
as Liferay returns it, and its workflow instance.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Clara Murphy** としてサインインします。ユーザーメニュー（右上のアバター）→ *My Workflow Tasks* → *Assigned to My Roles*: **Clarity x Almanac Optics** のレビュータスクがあります。操作はしません。
2. *Global Menu* → *CMS* → **Marketing** → *Articles*: エントリは **Pending** で、作成者は Christian Carter です。

**パート 2 — Clara が承認する**

💬 **プロンプト:**
```
Authenticating as Clara Murphy (clara.murphy@clarityvisionsolutions.com,
training password "learn"), assign the pending review task of "Clarity x
Almanac Optics" to herself and approve it with the comment "Approved for
the summer campaign." Then list the workflow instance's tasks, who
completed each with which transition and comment, and the entry's status.
```

✅ **確認**（見るだけで、何も変更しません）:
1. Clara として、*My Workflow Tasks* → *Assigned to Me* で *Filter* を *Completed* にします。タスクが承認済みで、コメント付きで表示されます。
2. *Global Menu* → *CMS* → **Marketing** → *Articles*: 記事は **Approved** で、公開されています。*Author* 列には、最後に承認した Clara が表示されます。作成者は Christian のままです。

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 10.2-1** · *API（管理者として）:* 記事 *Clarity x Almanac Optics* が承認済みで、作成者は Christian Carter です。
- **AC 10.2-2** · *API（管理者として）:* そのワークフローのレビュータスクを、Clara Murphy がコメント *Approved for the summer campaign.* 付きで完了しています。

📖 **なぜ重要か:** エージェントは、ペルソナの認証情報で認証することで、そのペルソナ **として** 操作できます。すると Liferay はそのユーザーの権限を適用し、そのユーザーを作成者またはレビュー担当者として記録します。こうすれば、ブラウザーのセッションを切り替えずに、ワークフローを最初から最後までテストできます。

### 10.3 — サイト全体の変更をワークフローで公開する

🎯 **目標:** すべてのページのお知らせバーが、Clara が新しいお知らせを承認したあとにだけ変わるようにします。Christian が準備し、承認まで訪問者には何も表示されず、承認されると全ページで一度に公開されます。

**要件:** R10 · **スキル:** `manage-object-logic`、`manage-cms`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 10.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

**パート 1 — お知らせにワークフローを設定する**

💬 **プロンプト:**
```
Use the manage-object-logic and manage-cms skills.
Link the "Clarity Article Approval" workflow from 10.1 to the Announcement
structure in the Marketing Space as well. Read back which workflow each of
Article and Announcement uses there.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *CMS* → *Content Structures* → **Announcement** → *Workflow* タブ: *Workflow per Space* の下で、**Marketing** が **Article** と同じワークフローを使っています。

**パート 2 — Christian がお知らせを準備する**

💬 **プロンプト:**
```
Use the manage-cms skill.
Authenticating as Christian Carter (training password "learn"), create an
Announcement in the Marketing Space's "Announcements" folder: title
"Spring Campaign", message "Spring into Style with Clarity: new frames
have arrived!", link text "Shop the collection", link URL /web/clarity/products.
Submit it for workflow. Show me its status, then fetch Home as Guest and
show me the announcement bar's text.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Home** を開きます。バーはまだ *See Clarity's latest eyewear innovations!* と表示しています。
2. Clara として、*My Workflow Tasks* → *Assigned to My Roles* に **Spring Campaign** があります。操作はしません。

**パート 3 — Clara が公開する**

💬 **プロンプト:**
```
Use the manage-object-logic and manage-cms skills.
Authenticating as Clara Murphy (training password "learn"), approve the
pending review task of the announcement "Spring Campaign" with the comment
"Go live." Then fetch Home and the FAQ page as Guest and show me the
announcement bar's text on each.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Home** を開きます。バーに *Spring into Style with Clarity: new frames have arrived!* と **Shop the collection** のリンクが表示されます。
2. 同じウィンドウで **FAQ** を開きます。同じバーが表示されます。Primary Master Page を使うすべてのページに表示されます。

![Clara の承認後、すべてのページのお知らせバーに「Spring into Style with Clarity: new frames have arrived!」と Shop the collection のリンクが表示されています。](screenshots/10-3-announcement.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 10.3-1** · *API（管理者として）:* Marketing スペースで、Announcement が Article と同じワークフローにリンクされています。
- **AC 10.3-2** · *API（管理者として）:* お知らせ *Spring Campaign* が承認済みで、作成者は Christian Carter です。
- **AC 10.3-3** · *ブラウザー（Guest として）:* Home と FAQ に、*Spring into Style with Clarity: new frames have arrived!* と、Products への **Shop the collection** リンクが表示されます。

⚠️ **一致しない場合:** バーがまだ古いテキストを表示している場合、Guest 向けにページがキャッシュされている可能性があります。1 分待ってから再読み込みします。

📖 **なぜ重要か:** お知らせバー（レベル 7.5）は、Marketing スペースの最新の Announcement エントリを表示します。Announcement ストラクチャーを同じ承認ワークフローの下に置くことで、サイト全体のメッセージがレビューなしに公開されることがなくなります。



## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に解きます。各問題で答えを 1 つ選びます。そのあと、講師がクラス全体で答えを解説します。

**問題 1.** 10.2 で、エージェントが記事を作るときに、管理者ではなく Christian として認証するのはなぜですか?

- **A.** 管理者はスペースに記事を作れないから。
- **B.** Christian 自身の権限をテストするため。
- **C.** ワークフローは管理者以外が提出したコンテンツでしか始まらないから。
- **D.** ペルソナの認証情報のほうが管理者のものより速いから。

**問題 2.** 10.1 では、Single Approver そのものを編集せず、*Clarity Article Approval* という名前のコピーを公開します。なぜですか?

- **A.** Liferay は付属のワークフローを編集させないから。
- **B.** コピーのほうが付属の定義より速く動くから。
- **C.** コピーした定義だけが、カスタムロールにタスクを割り当てられるから。
- **D.** 編集すると、それを使っている他のすべてが変わってしまうから。

**問題 3.** Christian が *Spring Campaign* を提出し、Clara はまだ承認していません。お知らせバーは訪問者に何を表示しますか?

- **A.** 新しいお知らせ。最新のエントリだから。
- **B.** 両方のお知らせ。新しいほうには保留中の印が付く。
- **C.** Clara が承認するまで、以前のお知らせ。
- **D.** レビューが保留中の間は何も表示しない。

## ⭐ エクストラ

早く終わった人向けの任意の演習です。次のレベルはこれに依存しません。

### ⭐ ボーナス: 次のお知らせを予約する（10.3 のあと）

🎯 **目標:** 表示日が未来のお知らせです。今日承認し、あとで公開されます。プロンプトは自分で書きます。

✅ **成功の目安:**
1. エージェントが未来の表示日でお知らせを作成し、同じ承認を通ります。
2. 承認後も、お知らせバーは表示日まで現在のテキストのままです。

📖 **なぜ重要か:** CMS のストラクチャーでは、未来の表示日を設定してエントリを **予約** できます。今日承認して、月曜日に公開する、といった使い方です。

### ⭐ 10.4 — ボーナス: Playwright でレベル 10 を確認する

🎯 **目標:** レベル 10 の受け入れ基準（🧪）ごとに 1 つのテストを持つ `tests/e2e/level-10.spec.ts` を、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準を指すように変えます。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとサインイン用のヘルパーを用意する演習です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-10` を実行すると、レベル 10 の受け入れ基準ごとに、その id の名前を付けた 1 つのテストが実行され、すべて成功します。
2. *CMS* → *Content Structures* → **Announcement** → *Workflow* タブで、Marketing を *No Workflow* にして公開し、もう一度テストを実行します。**AC 10.3-1** が失敗します。元に戻すには、Article と同じワークフローに戻して公開し、もう一度実行します。すべて成功します。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功します。
