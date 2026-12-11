<!-- source-sha: 01452356c4ea -->
# レベル 13 — パーソナライゼーション: ディストリビューター向けの Home ページ

⏱ **約 35 分**（講義とナレッジチェックを含む）· **前提:** レベル 1 と 4

**作るもの:** 再利用できる **Clarity Audience Container** フラグメントと、サインインしたディストリビューターに、ディストリビューターになるよう勧める代わりに「おかえりなさい」と迎える Home ページです。非推奨ではない機能だけを使い、**訪問者が誰か** によってページを変えます。

<!-- walkthrough: level-13 -->

▶ **まず見る:** 13.1 と 13.2 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 4 分のウォークスルーです。

🔄 **まず、コースの最新の更新を取得します。** コースのリポジトリーは、プロンプト、スキル、キャッチアップキットの修正のため、コース中に変わることがあります。VS Code のターミナルで、ワークスペースのルートで実行します。
```bash
git pull --ff-only
```
`Already up to date.` と出ても、更新されたファイルの一覧が出ても、最新の状態です。代わりに git が拒否した場合（自分の変更がじゃまになっている、または fast-forward できない場合）は、エージェントに頼みます。
```
Get the latest course updates from origin main without losing my work. If
my uncommitted changes are in the way, stash them, pull, and reapply them.
If my branch has commits of its own, merge origin main. Show me which
files changed. If there's a conflict, stop and tell me instead of
resolving it.
```
そのあと、新しいエージェントのセッションを始めて（方法はワークブックの *Working rules* に、エージェントごとに書かれています）、更新されたスキルを読ませます。

**用語**
- **Audience Container:** ここで作るフラグメントです。サインインしたユーザーのユーザーグループを読み、中に置かれたものを表示するかどうかを決めます。
- **FreeMarker:** フラグメントの HTML で使えるテンプレート言語です。ページがブラウザーに届く前に、サーバーで実行されます。
- **フラグメント設定:** フラグメントがページエディターの *Configuration* タブに出す設定です。ここでは *userGroup* と *mode* です。
- **DXP セグメントとエクスペリエンス:** 訪問者のグループごとにページを変えて見せる、Liferay の従来の方法です。2026.Q1 以降では非推奨です。
- **Liferay Data Platform:** DXP セグメントの後、セグメンテーションの移行先です。インスタンスに接続した Data Platform のワークスペースが必要です。

ℹ️ **注:** このレベルでは、非推奨なので DXP セグメントを使いません。Liferay Data Platform のセグメンテーションは、講師がスライドで紹介します。

### 13.1 — Clarity Audience Container フラグメント

🎯 **目標:** ドロップゾーンを持つフラグメントです。選んだユーザーグループのメンバーにだけ、またはそれ以外の人にだけ、中身を表示します。

**要件:** R13 · **スキル:** `scaffold-fragment`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 13.1` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the scaffold-fragment skill, add a "Clarity Audience Container"
fragment to the Clarity Components set in client-extensions/clarity-site:
a drop zone whose content renders only when the configured audience
matches. Configuration: userGroup (text: a user group name, e.g.
"Distributors") and mode (select: "members" = show only to signed-in
members of that user group, "others" = show to everyone else, Guest
included). Decide in FreeMarker on the server, not with JavaScript, so
hidden content never reaches the browser. In the page editor, always show
the content, with a small label saying who it's for. Deploy, then check the
fragment compiled.
```

✅ **確認**（見るだけで、何も変更しません）:
1. *Site Menu* → *Design* → *Fragments* → **Clarity Components**: **Clarity Audience Container** が一覧にあります。
2. それを開きます。*Configuration* タブに *userGroup* と *mode* があります。公開せずに閉じます。

![Design → Fragments → Clarity Components で Audience を検索したところ: Clarity Audience Container フラグメント。](screenshots/13-1-audience-container.png)

🧪 **受け入れ基準**（レベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 13.1-1** · *ブラウザー（管理者として）:* *Design* → *Fragments* → **Clarity Components** に Clarity Audience Container があります。*API（管理者として）:* Home のページ定義が、`userGroup` と `mode` を設定してそれを配置しています。

### 13.2 — ディストリビューター向けの Home

🎯 **目標:** サインインしたディストリビューターには *Welcome Back! Elevate Your Inventory with Premium Eyewear.* と表示され、ディストリビューターの勧誘は表示されません。それ以外の人には、いつもの Home が表示されます。

**要件:** R13 · **スキル:** `manage-pages`、`scaffold-fragment`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 13.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Use the manage-pages and scaffold-fragment skills.
In client-extensions/clarity-site, on the Home page:
- wrap the Banner in a Clarity Audience Container (userGroup
  "Distributors", mode "others"), and add a copy of the Banner in a second
  Audience Container (userGroup "Distributors", mode "members") whose
  heading reads "Welcome Back! Elevate Your Inventory with Premium
  Eyewear.";
- wrap the Distributor Promo container in an Audience Container
  (userGroup "Distributors", mode "others").
Deploy, then fetch Home as Guest and as Terrence Wheatley (training
password "learn", a member of Distributors) in a real browser session, and
show me the banner heading and whether the Distributor Promo is present
for each.
```

✅ **確認**（見るだけで、何も変更しません）:
1. プライベートウィンドウで **Terrence Wheatley** としてサインインします。Home に *Welcome Back!…* と表示されます。
2. 同じページに、*Become a Clarity Distributor* セクションはありません。
3. サインアウトします。勧誘を含むデフォルトの Home に戻ります。
4. 管理者として **Home** を編集モードで開きます。両方のバナーが、それぞれ対象のラベル付きで表示されます。公開せずに離れます。

![ディストリビューターの Terrence Wheatley として見た Home: バナーには "Welcome Back! Elevate Your Inventory with Premium Eyewear." とあり、Sign In ボタンの代わりに Terrence のアバターが表示されています。](screenshots/13-2-terrence-home.png)

🧪 **受け入れ基準**（レベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 13.2-1** · *ブラウザー（Guest として）:* Home にバナー *Elevate Your Brand with Premium Eyewear* と *Become a Clarity Distributor* セクションがあり、ページの HTML に *Welcome Back!* は含まれません。
- **AC 13.2-2** · *ブラウザー（Terrence Wheatley として）:* Home に *Welcome Back! Elevate Your Inventory with Premium Eyewear.* があり、ページの HTML に *Become a Clarity Distributor* は含まれません。
- **AC 13.2-3** · *ブラウザー（Christian Carter として）*（ディストリビューターではありません）: Home にデフォルトのバナーと *Become a Clarity Distributor* セクションがあります。

📖 **なぜ重要か:** この方法は、サインインしたユーザーとユーザーグループに使えます。匿名の訪問者（行動、場所、キャンペーンによるもの）には Liferay Data Platform のセグメントが必要で、その種のパーソナライゼーションにはそれがサポートされた方法です。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で**、最後のプロンプトの実行中に取り組みます。各問題に答えを 1 つ選びます。そのあと、講師がクラス全体で答えを解説します。

**問題 1.** Clarity Audience Container が、JavaScript でコンテンツを隠すのではなく、サーバーの FreeMarker で判断するのはなぜですか。

- **A.** JavaScript はユーザーのユーザーグループを読めないから。
- **B.** FreeMarker のほうが、訪問者にとってページの読み込みが速いから。
- **C.** 隠したコンテンツがブラウザーに届かないから。
- **D.** フラグメントはドロップゾーンの中で JavaScript を実行できないから。

**問題 2.** マーケティングが、春のキャンペーンから来た匿名の訪問者に、別の Home バナーを見せたいと考えています。Clarity には何が必要ですか。

- **A.** Liferay Data Platform のセグメント。
- **B.** mode が "others" の、もう 1 つの Audience Container。
- **C.** Home ページでの DXP セグメントとエクスペリエンス。
- **D.** キャンペーンの訪問者用の 2 つ目のサイト。

**問題 3.** ページエディターで、管理者には Home の両方のバナーが、それぞれラベル付きで見えます。これはバグですか。

- **A.** はい。エディターは管理者の対象だけを表示するべきだ。
- **B.** いいえ。両方を編集できるように、エディターは両方を表示する。
- **C.** はい。バナーの 1 つがコンパイルに失敗したので、両方が表示されている。
- **D.** いいえ。管理者には公開サイトでもすべての対象が見える。

## ⭐ エクストラ

早く終わったときのための任意の演習です。次のレベルはこれに依存しません。

### ⭐ 13.3 — ボーナス: Playwright でレベル 13 を確認する

🎯 **目標:** `tests/e2e/level-13.spec.ts`。レベル 13 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準に向けます。

📋 **プロンプトの前に:**
1. 1.3 を飛ばした場合は、先にそれを行います。スイートとそのサインイン用ヘルパーを用意する演習です。

✅ **成功の目安:**
1. `tests/e2e` で `npx playwright test level-13` を実行すると、レベル 13 の受け入れ基準ごとに 1 つのテストが、それぞれの id の名前で実行され、すべて成功します。
2. Christian Carter を Distributors ユーザーグループに追加し、テストをもう一度実行します。**AC 13.2-3** が失敗します。元に戻すには Christian をもう一度外し、再実行します。すべて成功します。
3. `npx playwright test` は、追加したすべてのレベルで引き続き成功します。AC 4.1-1 のテストが Clarity Components にちょうど 5 つのフラグメントがあることを期待している場合、それは今は失敗します。13.1 で 6 つ目が追加されたからです。間違っているのはビルドではなくテストです。AC 4.1-1 が求めているのはその 5 つが表示されていることなので、数えるのではなく、それらがあることを確認するよう、エージェントに頼みます。
