<!-- source-sha: b26103fbe747 -->
# レベル 1 — ユーザーと権限

⏱ **約 35 分**（講義とナレッジチェックを含む）· **前提:** セットアップ

**作るもの:** Clarity の Web サイトを作るチームのアカウント。部署ごとにグループ分けし、それぞれに仕事に必要な権限だけを与えるロールを付けます。

<!-- walkthrough: level-1 -->

▶ **まず見る:** 1.1 とその確認を紹介する、ナレーション付きの 2 分のウォークスルーです。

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
- **ペルソナ:** `context-source/data/personas.csv` にある、Clarity の 7 人のテストユーザーの 1 人。パスワードは `learn` です。
- **ユーザーグループ:** ユーザーの集まり。ここでは Clarity の部署ごとに 1 つです（例: *Marketing*）。
- **通常ロール:** インスタンス全体に適用されるロール。
- **サイトロール:** 割り当てられたサイトの中だけで適用されるロール。
- **外部参照コード（ERC）:** 自分で決める ID（ここでは `PERSONA-` に大文字のスクリーンネームを続けたもの。例: `PERSONA-CHRISTIANCARTER`）。プロンプトが同じ項目をもう一度見つけられるので、2 回実行しても安全です。
- **代理ログイン（*Impersonate*）:** 別のユーザーとして Liferay を開く管理者の操作。そのユーザーが見るものをそのまま確認できます。

ℹ️ **注:** ロールに権限が付くのは、サイトができてから、レベル 2 です。

### 1.1 — Clarity のユーザーグループ、ロール、ペルソナを作る

🎯 **目標:** 5 つのユーザーグループ、6 つのカスタムロール、7 人のペルソナ。各ペルソナは自分のユーザーグループに入り、通常ロールとポートレートを持ちます。

**要件:** R1 · **スキル:** `manage-roles-permissions`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 1.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-roles-permissions skill, set up Clarity's people from
context-source:

1. Create the user groups in data/user-groups.csv, with their descriptions.
2. Create the roles in data/roles.csv: "regular" rows as regular roles,
   "site" rows as site roles, each with its description.
3. Create the users in data/personas.csv, with an external reference code
   of the form PERSONA-<SCREENNAME>, with the screen name in capitals
   (PERSONA-CHRISTIANCARTER), the screen name, email, first and last name
   and job title from the file. Give each of them the password "learn"
   (the course's shared training password) and make sure none of them is
   asked to change it at first sign-in. Upload the portrait where the file
   lists one.
4. Add each user to the user group in their row, and assign them the
   regular role in the "regularRoles" column.

Make every step idempotent (upsert by external reference code or name), so
I can run this prompt again safely. Report a table of users with their
groups and roles as Liferay returns them, not as you intended them.
```

✅ **確認**（見るだけで、何も変更しません。Clarity Admin として）:
1. *Global Menu* → *Control Panel* → *Users and Organizations*: 7 人のペルソナが一覧にあり、有効（active）になっている。
2. **Christian Carter** を開く: ポートレートが表示され、役職は *Marketing Coordinator*、*Memberships* → *User Groups* に **Marketing** がある。
3. *Global Menu* → *Control Panel* → *User Groups*: グループが 5 つある。
4. **Marketing** を開く: Christian Carter と Clara Murphy がメンバーである。
5. *Global Menu* → *Control Panel* → *Roles*: *Regular Roles* タブに Clarity の 5 つのロール、*Site Roles* タブに **Site Content Contributor** がある。
6. **Marketing Coordinator** → *Assignees* → *Users* を開く: **Christian Carter** がいる。
7. プライベートウィンドウで `christian.carter@clarityvisionsolutions.com` / `learn` でサインインする: パスワード変更を求められずにポータルに入れる。

![Control Panel → Users and Organizations。Clarity の 7 人のペルソナが、スクリーンネーム、役職、ユーザーグループとともに一覧になっている。](screenshots/1-1-users.png)

![Control Panel → Roles: Regular Roles タブに、Liferay 自身のロールと並んで Content Manager、Distributor Representative、IT Manager、Marketing Coordinator、Web Developer がある。](screenshots/1-1-roles.png)

🧪 **受け入れ基準**（このレベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 1.1-1** · *API（管理者として）:* `context-source/data/user-groups.csv` の 5 つのユーザーグループが存在する。
- **AC 1.1-2** · *API（管理者として）:* `context-source/data/roles.csv` のロールが、それぞれの行が示す種類（通常またはサイト）で存在する。
- **AC 1.1-3** · *API（管理者として）:* 7 人のペルソナが外部参照コード `PERSONA-<SCREENNAME>`（スクリーンネームは大文字）で存在し、有効で、それぞれ `personas.csv` の役職、ユーザーグループ、通常ロールを持つ。
- **AC 1.1-4** · *ブラウザー（Christian Carter として）:* `learn` でサインインすると、パスワード変更画面ではなくポータルに入る。

📖 **なぜ重要か:** Control Panel では、ロールを**ユーザーグループ**に割り当てて、そのメンバー全員に与えることもできます。Liferay のヘッドレス API はロールをユーザーにしか割り当てられないので、ここではエージェントが 1 人ずつ割り当てます。両方の種類の割り当て先は、*Global Menu* → *Control Panel* → *Roles* → ロール → *Assignees* で確認できます。



## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に取り組みます。各問題で答えを 1 つ選びます。そのあと、インストラクターがクラス全体で答えを解説します。

**問題 1.** Clarity が 2 人目の Marketing Coordinator を採用します。Control Panel では、ロールを **Marketing** ユーザーグループに与えて、メンバー全員に持たせることができます。では、1.1 でエージェントが各ペルソナのロールをユーザーに直接割り当てたのはなぜですか。

- **A.** このリリースではユーザーグループへのロール割り当てが非推奨なので、エージェントが避けた。
- **B.** 通常ロールはユーザーにしか割り当てられず、ユーザーグループに割り当てられるのはサイトロールだけだから。
- **C.** Liferay のヘッドレス API は、ロールをユーザーにしか割り当てられず、ユーザーグループには割り当てられないから。
- **D.** プロンプトが、ユーザーグループを何にも使わないようエージェントに指示したから。

**問題 2.** 各ペルソナには `PERSONA-CHRISTIANCARTER` のような外部参照コードが付きます。1.1 のプロンプトをもう一度実行します。ERC によって何が可能になりますか。

- **A.** エージェントが、重複を追加せずに同じユーザーを更新する。
- **B.** ペルソナがメールアドレスの代わりにこのコードでサインインでき、速い。
- **C.** Liferay が各ペルソナのパスワードをこのコードから生成する。
- **D.** 各ペルソナが、コードがプレフィックスに一致するすべてのサイトに参加する。

**問題 3.** **Site Content Contributor** はサイトロールです。Christian はパブリックサイトでこのロールを持っています。その後、Christian が Clarity Distributor Portal のメンバーに追加されます。そこで、このロールは Christian に何を与えますか。

- **A.** パブリックサイトと同じ権限。ロールはどこにでも適用される。
- **B.** 同じ権限の読み取り専用版。通常のメンバーとして。
- **C.** 同じ権限。サイトに参加すると、ユーザーのサイトロールが引き継がれる。
- **D.** 何も与えない。そのサイトでも割り当てられない限り。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

<!-- walkthrough: level-1-extras -->

▶ **まず見る:** ⭐ エクストラを紹介する、ナレーション付きの 3 分のウォークスルーです。

### ⭐ 1.2 — ボーナス: Marketing チームのマネージャー

🎯 **目標:** Clara Murphy が、Administrator ロールや Site Administrator ロール**なしで**、ほかのユーザーグループにはアクセスできないまま、**Marketing** ユーザーグループのメンバーを表示し、新しいメンバーを追加できる。プロンプトは自分で書きます。

✅ **成功の目安:**
1. Clara として代理ログインすると、*Global Menu* → *Control Panel* → *User Groups* → *Marketing* を開いてメンバーを追加できる。
2. ほかのユーザーグループには *Assign Members* アクションが表示されない。

### ⭐ 1.3 — ボーナス: セットアップとレベル 1 を Playwright で確認する

🎯 **目標:** 作ったものの自動チェック。`tests/e2e/` にある Playwright のテストスイートで、セットアップとレベル 1 の受け入れ基準（🧪）ごとに 1 つのテストを持ちます。この後の各レベルの最後に、そのレベルのテストを追加していきます。

**スキル:** `browser-verify`

📋 **プロンプトの前に:**
1. Node.js 20 以降がインストールされていることを確認します: `node --version`。インストールされていない場合は、[nodejs.org](https://nodejs.org/) から LTS 版をインストールします。

💬 **プロンプト:**
```
Using the browser-verify skill as a reference for signing in and asserting,
set up a Playwright Test suite in tests/e2e/ (its own package.json with
@playwright/test; nothing at the workspace root), then write
tests/e2e/setup.spec.ts and tests/e2e/level-1.spec.ts from the acceptance
criteria (🧪) in docs-src/workbook/00-setup.md and
docs-src/workbook/01-users-permissions.md:

- One test per acceptance criterion, titled with its id ("AC 1.1-3 ..."),
  so a failure names the criterion.
- Run headless in the installed Google Chrome (channel "chrome"); if it
  isn't installed, install Playwright's Chromium instead. Use Liferay's
  HTTP port (CLAUDE.md says how to find it).
- Shared helpers in tests/e2e/support/: an API client with Basic auth read
  from configs/local/admin.properties (never printed, logged or copied);
  sign-in for a persona (password "learn") through /c/portal/login, with
  one saved session per persona in tests/e2e/.auth/; Guest as a fresh
  context with no session.
- Check what Liferay returns, not what the prompts intended: read data
  over the headless APIs, and what a visitor or persona sees in the
  browser. Where a criterion says "only", "no" or "not", assert the
  absence too.
- Tests only read, unless a criterion says the test creates something;
  then it deletes it afterwards, even if the test fails.
- Add tests/e2e/.auth/, node_modules/, test-results/ and
  playwright-report/ to .gitignore.

Run the suite and show me the result of each test. If a test fails, tell
me whether the test or my build is wrong before changing either.
```

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test` を実行すると、セットアップとレベル 1 の受け入れ基準ごとに 1 つ、その ID の名前が付いたテストが実行され、すべて成功する。
2. Control Panel で Christian Carter を **Marketing** ユーザーグループから外し、テストをもう一度実行する: **AC 1.1-3** が失敗し、ほかは成功する。Christian を戻すと、すべて成功する。
3. テストは管理者の認証情報を `configs/local/admin.properties` からだけ読む: `tests/e2e` 配下のどのファイルにも、そのコピーがない。単語で検索するのではなく、管理者がサインインする箇所を確認します。このコースでは管理者とペルソナのパスワードが同じ（`learn`）なので、単純に検索するとペルソナのサインイン箇所も見つかります。

📖 **なぜ重要か:** ✅ 確認の手順は、あなたが目で 1 回確認するものです。テストスイートは同じ基準を、デプロイのたびに、どの環境でも 1 分で確認し直し、失敗すると壊れた基準の名前を示します。エージェントが作ったものからではなく、受け入れ基準からテストを書くことで、エージェントの間違いを見つけられるのです。
