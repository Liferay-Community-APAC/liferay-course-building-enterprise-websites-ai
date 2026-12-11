<!-- source-sha: b80e7d6143b0 -->
# レベル 12 — オブジェクト: Contact Us フォームとそのフォローアップ

⏱ **約 60 分**（講義とナレッジチェックを含む）· **前提:** レベル 1、3

**作るもの:** 訪問者の問い合わせを 1 件ずつ保存する Contact Us フォーム、新しい問い合わせを Distributor Representative に回すワークフロー、そして担当者がフォローアップするためのダッシュボードです。

<!-- walkthrough: level-12 -->

▶ **まず見る:** 12.1 から 12.4 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 6 分のウォークスルーです。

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
- **オブジェクト:** 自分で定義するデータ型です。Liferay がそのストレージ、REST API、基本的な管理 UI、権限を生成します。
- **ピックリスト:** オブジェクトのフィールドで使える、再利用と翻訳ができる選択肢の一覧です。
- **Form Container:** コンテンツページのセクションを、オブジェクトエントリを作成するフォームに変えます。
- **Data Set:** エントリを、絞り込みと並べ替えができる表や一覧で表示します。
- **Data Set フラグメント:** Data Set をページに配置するフラグメントです。

### 12.1 — Inquiry Types ピックリストと Contact Us オブジェクト

🎯 **目標:** 英語とスペイン語の **Inquiry Types** ピックリストと、7 つのフィールドを持つサイトスコープの **Contact Us** オブジェクトを作り、公開します。

**要件:** R12 · **スキル:** `manage-objects`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 12.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-objects skill:

1. Create the picklist "Inquiry Types" (ERC INQUIRY_TYPES) with the items
   Sales, Support, Partnership and General (keys sales, support,
   partnership, general), translated into Spanish (es_ES): Ventas,
   Soporte, Asociación, General.
2. Create and publish the object "Contact Us" (name ContactUs, ERC
   CONTACT_US), site-scoped, shown under Content & Data, with entry history
   in the audit framework, not shown as a widget, and these fields: Full
   Name (fullName, text, required), Email Address (emailAddress, text,
   required), Phone (phone, text, required), Inquiry Type (inquiryType,
   picklist Inquiry Types, required, translatable), State or Province
   (stateOrProvince, text), City (city, text), Comment (comment, long
   text, translatable).
3. Grant the Web Developer role every permission on Contact Us. Grant
   Guest ADD_OBJECT_ENTRY only (visitors submit; they never read
   submissions).

Read the object back with its fields and REST path.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Control Panel* → *Picklists* → **Inquiry Types**: 項目が 4 つあります。
2. 言語をスペイン語に切り替えます。*Ventas, Soporte, Asociación, General* と表示されます。
3. *Global Menu* → *Control Panel* → *Objects* → **Contact Us**: 公開済みで、スコープは *Site*、フィールドが 7 つあります。

![Contact Us オブジェクトのフィールド。Liferay のシステムフィールドの後にカスタムフィールドが並び、Inquiry Type はピックリストです。](screenshots/12-1-contact-us-object.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 12.1-1** · *API（管理者として）:* ピックリスト `INQUIRY_TYPES` にキー `sales`、`support`、`partnership`、`general` があり、スペイン語の名前は *Ventas*、*Soporte*、*Asociación*、*General* です。
- **AC 12.1-2** · *API（管理者として）:* オブジェクト `ContactUs`（`CONTACT_US`）が公開済みでサイトスコープであり、プロンプトの 7 つのフィールドを、その型と必須かどうかのとおりに持っています。
- **AC 12.1-3** · *API（Guest として）:* Contact Us のエントリを一覧すると、エントリが存在していても、拒否されるか何も返りません。（テストは、先に管理者として 1 件作成し、あとで削除してかまいません。）

### 12.2 — Contact Us フォーム

🎯 **目標:** Contact Us ページに、サインインしていない訪問者のための、Contact Us エントリを作成するスタイル付きのフォームを置きます。

**要件:** R12 · **スキル:** `manage-form-containers`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 12.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-form-containers skill, add a Form Container for Contact Us
to a "Contact Form" container on the Contact Us page in
client-extensions/clarity-site: padding spacer 4, body background, 15px
radius; a localization selector (small, language label hidden); the fields
in the order Full Name, Email Address, Phone, Inquiry Type, State or
Province, City, Comment, each with bottom padding spacer 3; and a submit
button. Deploy, then submit one test entry as Guest through the form's own
endpoint and show me it was created.
```

📋 **プロンプトの後に:**
1. プライベートウィンドウで **Contact Us** を開き、自分でエントリを 1 件送信します。

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで、Contact Us フォームに 7 つのフィールドと送信ボタンが表示されています。
2. 管理者として、*Site Menu* → *Content & Data* → **Contact Us**: 自分のエントリとエージェントのエントリが一覧にあります。

![訪問者から見た Contact Us フォーム。言語セレクターと 7 つのフィールドがあります。](screenshots/12-2-contact-us.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 12.2-1** · *ブラウザー（Guest として）:* Contact Us に、Full Name、Email Address、Phone、Inquiry Type、State or Province、City、Comment をこの順に持つフォームと、送信ボタンが表示されます。
- **AC 12.2-2** · *ブラウザー（Guest として）:* フォームを送信すると、入力した値で Contact Us エントリが作成されます。（テストはそのあと、管理者としてそれを削除します。）

### 12.3 — 新しい問い合わせのフォローアップワークフロー

🎯 **目標:** 新しい Contact Us エントリごとに、Distributor Representative ロールへの **Follow Up** タスクが作られ、そのロールに通知が届きます。タスクを承認すると、エントリが承認されます。

**要件:** R12 · **スキル:** `manage-object-logic`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 12.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-object-logic skill, create and publish a workflow "Contact
Us Follow Up" (with an ERC): start → a task "Follow Up" (node name
followUp, description "Ask a Distributor Representative to verify a new
Contact Us submission.") assigned to the Distributor Representative role,
with a user notification to that role: "There is a new ${entryType} request
for you to follow up with." → transition "Approve" (approve_contact_us_entry)
→ end, where the end node sets the status to approved. The start → task
transition is "Review" (review_contact_us_entry). Link it to the Contact Us
object on the site clarity-public. Read the link back.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Global Menu* → *Applications* → *Process Builder*: **Contact Us Follow Up** が公開されています。
2. それを開きます。*Follow Up* タスクが *Distributor Representative* に割り当てられています。保存せずに閉じます。
3. *Site Menu* → *Configuration* → *Workflow*: **Contact Us** がそれを使っています。

![Contact Us Follow Up ワークフロー。Start、Distributor Representative 向けの Follow Up タスク、そして Approve を経て End に進みます。](screenshots/12-3-follow-up.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 12.3-1** · *API（管理者として）:* ワークフロー *Contact Us Follow Up* が公開され、その *Follow Up* タスクが Distributor Representative ロールに割り当てられ、`clarity-public` の Contact Us にリンクされています。
- **AC 12.3-2** · *API（管理者として）:* 新しい Contact Us エントリが保留中で、Distributor Representative ロール向けの `followUp`（Follow Up）タスクがあります。（テストはあとでエントリを削除します。）

### 12.4 — Contact Us Responses ダッシュボード

🎯 **目標:** 保留中の問い合わせを表示する **Contact Us Responses** Data Set（一覧ビュー、フィルター、並べ替え、表示と削除のアクション）を、非表示の **Contact Us Responses** ページに置きます。

**要件:** R12 · **スキル:** `manage-data-sets`、`manage-pages`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 12.4` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-data-sets skill, create a data set "Contact Us Responses"
(ERC CONTACT_US_RESPONSES) on the Contact Us object's site-scoped REST
endpoint, showing only entries pending review. List view: title fullName,
description comment. Filters: a date range on dateCreated ("Create Date")
and a selection on inquiryType from the Inquiry Types picklist. Sorts:
Name (fullName, default), Create Date (dateCreated), City (city). Item
actions: View (opens the entry's admin page, built from its ERC, not a
hard-coded URL) and Delete (async DELETE with a confirmation, danger
style, success and error messages).

Access expectations: the Distributor Representative role can view and
delete Contact Us entries (company scope); Guest can still only add them.

Then add a hidden page "Contact Us Responses" (/contact-us-responses) to
client-extensions/clarity-site, viewable by the Distributor Representative
role and site members only, not Guest, holding the Data Set fragment with
this data set. Deploy.
```

📋 **プロンプトの後に:**
1. プライベートウィンドウで、Guest として **Contact Us** でエントリを 2 件送信します。
2. プライベートウィンドウで **Daniel Raymond** としてサインインします。ユーザーメニュー（右上のアバター）→ *My Workflow Tasks* → *Assigned to My Roles*: 2 つのタスクのうち 1 つを自分に割り当てて、**Approve** します。

✅ **確認**（見るだけで、何も変更しません）:
1. Daniel のまま、通知（ベル）を開きます。新しい問い合わせごとに通知が届いています。
2. `/web/clarity/contact-us-responses` を開きます。承認したエントリは消え、もう 1 つが保留中として表示されています。
3. 一覧を Name で並べ替え、Inquiry Type で絞り込みます。一覧がそれに従って変わります。

ℹ️ **注:** *View* はエントリの管理ページを開きますが、Distributor Representative ロールはそこを開けません。Daniel には *You do not have the roles required to access this portlet* と表示されます。プロンプトが求めているのはエントリを表示できることだけです。このロールに Contact Us の管理画面も与えるかどうかは、あなたが判断します。

![Daniel Raymond として見た Contact Us Responses。Priya Sharma からの保留中の問い合わせが 1 件あり、フィルター、並べ替え、行のアクションがあります。](screenshots/12-4-responses.png)

🧪 **受け入れ基準**（⭐ エクストラにある、このレベルの Playwright チェックがテストする内容）:

- **AC 12.4-1** · *API（管理者として）:* Data Set `CONTACT_US_RESPONSES` が存在し、Name、Create Date、City の並べ替えと、日付と Inquiry Type のフィルターを持っています。
- **AC 12.4-2** · *ブラウザー（Guest として）:* `/web/clarity/contact-us-responses` は表示できません。
- **AC 12.4-3** · *ブラウザー（Daniel Raymond として）:* `/web/clarity/contact-us-responses` に保留中のエントリが表示され、*Follow Up* タスクで承認されたエントリは一覧から外れます。（テストは自分のエントリを作成し、削除します。）

📖 **なぜ重要か:** Daniel としてタスクを承認するのは、実際のプロジェクトでワークフローを受け入れるときのやり方です。Data Set はレビュー保留中のエントリだけを表示するので、承認された問い合わせはダッシュボードから外れます。



## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に解きます。各問題で答えを 1 つ選びます。そのあと、講師がクラス全体で答えを解説します。

**問題 1.** Guest は Contact Us で **ADD_OBJECT_ENTRY** を持っていますが、VIEW は持っていません。VIEW も付与しないのはなぜですか?

- **A.** Guest はオブジェクトの VIEW をまったく持てないから。
- **B.** VIEW があるとフォームが送信できなくなるから。
- **C.** 誰でもすべての送信内容を読めてしまうから。
- **D.** VIEW はサイトメンバーにしか付与できないから。

**問題 2.** 誰かが Contact Us で Guest の ADD_OBJECT_ENTRY を外しました。訪問者には Contact Us ページで何が表示されますか?

- **A.** フォーム。送信するとエラーになる。
- **B.** 送信する前にサインインを求める案内。
- **C.** フィールドが読み取り専用になったフォーム。
- **D.** フォームはまったく表示されず、どこにもエラーは出ない。

**問題 3.** Daniel が 1 件の問い合わせの Follow Up タスクを承認します。それは Contact Us Responses から消えます。エントリはどうなりましたか?

- **A.** タスクが承認されたときに削除された。
- **B.** 承認された。一覧は保留中のものを表示する。
- **C.** 代理店ポータルのサイトに移動した。
- **D.** 承認した Daniel から見えなくなった。

## ⭐ エクストラ

早く終わった人向けの任意の演習です。次のレベルはこれに依存しません。

### ⭐ 12.5 — ボーナス: 2 ステップのフォーム

🎯 **目標:** Stepper を使って、Contact Us フォームを 2 ステップにします。連絡先の詳細、次に問い合わせ内容です。プロンプトは自分で書きます。

✅ **成功の目安:**
1. フォームに 2 つのステップがあります。連絡先の詳細、次に問い合わせ内容で、7 つのフィールドは 12.2 の順序のままです（ステップ 1 は Inquiry Type で終わるので、AC 12.2-1 は引き続き成功します）。
2. ステップ 1 には *Next*、ステップ 2 には *Previous* と *Submit* があります。
3. 訪問者が両方のステップを完了すると、エントリが 1 件作成されます。エントリを下書きとして保存する必要はありません。*Submit* でエントリが直接保存されます。

### ⭐ 12.6 — ボーナス: Playwright でレベル 12 を確認する

🎯 **目標:** レベル 12 の受け入れ基準（🧪）ごとに 1 つのテストを持つ `tests/e2e/level-12.spec.ts` を、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準を指すように変えます。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとサインイン用のヘルパーを用意する演習です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-12` を実行すると、レベル 12 の受け入れ基準ごとに、その id の名前を付けた 1 つのテストが実行され、すべて成功します。
2. Contact Us で Guest の *Add Object Entry* 権限を外し、もう一度テストを実行します。**AC 12.2-1** と **AC 12.2-2** が失敗します。フォームはエラーもなく訪問者から消えました。このチェックがあるのはそのためです。元に戻すには、権限をもう一度付与して、もう一度実行します。すべて成功します。
3. `npx playwright test` が、追加したすべてのレベルで引き続き成功します。
