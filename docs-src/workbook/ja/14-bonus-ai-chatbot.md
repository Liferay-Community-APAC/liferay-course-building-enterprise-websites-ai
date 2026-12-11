<!-- source-sha: 2596cf0325e3 -->
# レベル 14 — Liferay AI Hub: Web サイトの AI チャットボット（ボーナス）

⏱ **約 45 分**（3日目のレベル 14 のブロックで、またはコースの後に）· **前提:** レベル 6 と 7（回答の元になるコンテンツ）、そして Clarity サイトとそのマスターページ

**作るもの:** **Liferay AI Hub** で、公開サイトのすべてのページに **Clarity Assistant** チャットボットを置きます。訪問者が質問すると、チャットボットがサイトのコンテンツを検索し、AI が見つけた内容から、出典付きの短い回答を書きます。作り方は AI Hub での作り方そのままです。検索エージェント、回答エージェント、その両方を使うチャットボットを作り、Liferay の *Click to Chat* でサイトに置きます。コースのほかの部分と同じく、設定はあなたのプロンプトからエージェントが行い、あなたは AI Hub の画面と Liferay で各ステップを確認します。

<!-- walkthrough: level-14 -->

▶ **まず見る:** 14.1〜14.5 とその確認、そして ⭐ エクストラを紹介する、ナレーション付きの 10 分のウォークスルーです。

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

🚀 **Liferay AI Hub を使う理由:** AI エージェントとチャットボットのための Liferay のクラウドサービスで、あなたの Liferay と連携するように作られています。
- **エージェントを画面上で作る**（*Agent Builder*）: 各エージェントはノード（LLM、Liferay Search、HTTP リクエスト、AI による判断、分岐）のワークフローで、プロンプトと変数を画面で設定します。
- **Liferay 自身のエージェントから始める**: 文章作成、翻訳、カテゴリー分け、タグ付け、SEO のタイトルと説明、画像生成のための、すぐに使えるエージェントがあります。1 つを複製して調整します。
- **自社のコンテンツに基づく**: Liferay Search エージェントは、あなたの Liferay から、その権限の範囲内で回答し、データソースでさらに情報を加えられます。
- **ガバナンス**: ガードレール、エージェントごとのリスク分類、モデルプロバイダーのコンプライアンス文書、アクティビティログがあります。
- **どこでも活用できる**: Click to Chat かチャットボットのコードで、どのサイトにもチャットボットを置けます。また、エージェントは Liferay CMS の AI Assistant の裏でも動きます。モデルは Liferay のクラウドで動くので、ホストするものはありません。

ℹ️ **このコースでは:** AI Hub のアカウントがまだない人も含め、誰でも試せるように、このレベルではあなたのコンピューターで動く AI Hub の **コース用モック** を使います。AI Hub の画面と設定を写したもので、そのチャットボットは AI Hub のモデルの代わりに、**このコースですでに使っている AI エージェント** で回答します。手順は本物の AI Hub でも同じです。

**用語**
- **Liferay AI Hub:** AI エージェントとチャットボットのための Liferay のクラウドサービスです。*Agent Builder* でエージェントを作り、それを *チャットボット* にまとめ、チャットボットをサイトに置きます。このレベルのコース用モックは、その画面を写しています。
- **エージェント:** チャットボットが実行する 1 つのステップで、小さなワークフロー（*Start → 1 つのノード → End*）を持ちます。**Liferay Search エージェント** はあなたの Liferay を検索し、**LLM エージェント** は言語モデルに文章を書かせます。
- **RAG（検索拡張生成）:** まず質問に答えられそうなコンテンツを検索し、次に言語モデルにそのコンテンツだけから回答させます。回答が、モデルの記憶ではなくあなたのサイトに基づくようになります。
- **Service Access Policy:** 権限を確認する前に、呼び出し元がそもそもどの API メソッドに到達できるかを決める Liferay のルールです。匿名の訪問者は、デフォルトではほとんど何も許可されていません。
- **Click to Chat:** AI Hub などのチャットプロバイダーのチャットを、サイトのすべてのページに追加する Liferay の設定です。

ℹ️ **注:** モックは `bonus/ai-hub/` にあります（インストールは不要です。必要なのは Node.js 20 以降だけで、Playwright のボーナスでも使います）。モックは、あなたのエージェントのコマンドラインを、空のフォルダーで非対話的に実行します。Claude Code ではすべてのツールがオフになるので、チャットボットは文章を書くことしかできません。ほかのエージェントは読み取り専用モードで動きます。回答には 1 つにつき 5〜30 秒かかり、ほかのプロンプトと同じく、エージェントのサブスクリプションを使います。仕組みは `bonus/ai-hub/README.md` を参照してください。

### 14.1 — AI Hub のモックを起動する

🎯 **目標:** AI Hub のモックが `http://localhost:3010` で動き、そのコンソールがエージェントの隣に開いています。

**要件:** なし（ボーナス）· **スキル:** なし。自分で行います

📋 **手順**（この演習にプロンプトはありません。Liferay と同じく、モックの起動と停止はエージェントではなく、常にあなたが行います）:
1. VS Code で **2 つ目のターミナル** を開き（*Terminal* → *New Terminal*）、ワークスペースのルートでモックを起動します。
   ```bash
   node bonus/ai-hub/server.mjs
   ```
   どの AI エージェントが回答を書くかが表示されます。たとえば `Answers from: Claude Code (claude -p)` です。モックは `claude`、`codex`、`copilot`、`gemini` をこの順に探します。選ぶには `AI_CLI=codex node bonus/ai-hub/server.mjs` で起動します（Windows PowerShell では `$env:AI_CLI="codex"; node bonus/ai-hub/server.mjs`）。
2. ブラウザーで `http://localhost:3010` を開きます。*Agent Builder*、*Chatbots*、*Configurations* のある **AI Hub** コンソールです。画面は AI Hub のものを写していて、上部に **Cancel** と **Save** がある全画面のエディターも同じです。モックにないもの（*Account Management*、エージェントの *Data Sources* と *Guardrails*、チャットボットの *Avatar* と *Suggested Questions*、ほかの言語）はグレーで表示され、モックだけにあるものには **Course mock** と付いています。開いたままにします。次の演習では、エージェントがコンソールの API で AI Hub を設定し、あなたはこの画面で各ステップを確認します。

### 14.2 — モックをつなぎ、匿名の訪問者に検索を許可する

🎯 **目標:** モックがあなたの Liferay を指し、Guest が Liferay のヘッドレス検索 API を呼べるようにします。これで、チャットボットはどの訪問者にも見えるものを検索でき、それ以上は検索できません。

**要件:** なし（ボーナス）· **スキル:** 指定なし。エージェントは `rules/guest-access.md` とモックの README を読みます

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 14.2` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
The AI Hub mock in bonus/ai-hub runs at http://localhost:3010; its API
is in bonus/ai-hub/README.md. Point its configuration at my Liferay and
run its connection test. If Liferay refuses the search as Guest, find
out why with rules/guest-access.md, and give me the exact UI steps to
allow only the headless search's getSearchPage method for Guest. When I
say it's done, run the connection test again, then fetch
/o/search/v1.0/search?search=return%20policy as Guest and show me the
titles.
```

最初のテストは **403** で失敗します。Liferay の Service Access Policy が、検索 API を Guest に閉じているからです。Service Access Policy にはヘッドレス API がないので、エージェントが手順を示し、あなたがそれを行います。手順は次のとおりのはずです。
1. *Global Menu* → *Control Panel* → *Security* → **Service Access Policy** → **New**。
2. **Name:** `CLARITY_GUEST_SEARCH`。**Enabled:** オン。**Default:** オン（ポリシーが匿名のリクエストに適用されるのは、デフォルトのポリシーの場合だけです）。**Title:** `Clarity Guest Search`。
3. **Service Class:** `com.liferay.portal.search.rest.internal.resource.v1_0.SearchResultResourceImpl`、**Method Name:** `getSearchPage`。**Save**。

そのあと、エージェントに完了したと伝えます。

✅ **確認**（見るだけで、何も変更しません）:
1. モックの **Configurations** で、*Environment URL* があなたの Liferay（`http://localhost:8080`）です。その下の **Course Mock** カードで **Test Connection** をクリックします。*Liferay answered a search as Guest: … → 200* と表示されます。
2. プライベートウィンドウで `http://localhost:8080/o/search/v1.0/search?search=return%20policy` を開きます。返品についての Clarity の FAQ エントリが最初に来ます。Chrome はこの応答を XML で表示します。ブラウザーはまず XML を求めるからです。モックは JSON を求め、同じ結果を受け取ります。

📖 **なぜ重要か:** API の呼び出しからコンテンツを守るゲートは 2 つあります。Service Access Policy は、API メソッドにそもそも到達できるかを決め、次に権限が、どの結果を返すかを決めます。このポリシーが開くのは 1 つ目のゲートだけで、それも 1 つの読み取りメソッドに対してだけです。検索は引き続き Guest として実行されるので、返るのは Guest が閲覧できるもの（公開の FAQ、商品、記事）だけで、ペルソナや管理者のコンテンツは決して返りません。公開のチャットボットがどこまで公開されるかは、そのコンテンツの権限で決まります。本物の AI Hub はクラウドサービスなので、Liferay の公開 HTTPS URL が必要で、OAuth クライアントでサインインします。モックは Liferay の隣で動くので、`localhost` で動作します。

### 14.3 — 2 つのエージェントを作る

🎯 **目標:** あなたの Liferay を検索する **Clarity Content Search** エージェントと、回答を書く **Clarity Answer Builder** エージェントです。

**要件:** なし（ボーナス）· **スキル:** 指定なし。エージェントはモックの README を読みます

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 14.3` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the AI Hub mock's API (bonus/ai-hub/README.md), create two enabled
agents, keeping AI Hub's default user messages:
1. A Liferay Search agent "Clarity Content Search", ERC
   CLARITY_CONTENT_SEARCH, description "Retrieval worker for Clarity Vision
   Solutions: products, FAQs, articles and job openings.", prompt "Use only the retrieved
   content as evidence. Do not invent or infer missing facts.", searching
   my Liferay with no Search Blueprint.
2. An LLM agent "Clarity Answer Builder", ERC CLARITY_ANSWER_BUILDER,
   description "Always runs last: writes the answer from the gathered
   information.", prompt "You are Clarity Vision Solutions' website
   assistant. Build a clear, short answer to the original request from the
   gathered information alone. Never invent facts. If the information
   doesn't cover the question, say so and suggest contacting Clarity.
   Offer more details at the end."
Then show me both agents as the API stored them.
```

✅ **確認**（モックのコンソールで。見るだけで、何も変更しません）:
1. **Agent Builder** に 2 つのエージェントが **Running** で並び、1 つには *Liferay Search agent*、もう 1 つには *LLM agent* と付いています。
2. **Clarity Content Search** を開き、**Edit Workflow** を開きます。キャンバスに **Start → Liferay Search → End** があり、右のパネルに AI Hub のノードの種類が並んでいます。**Liferay Search** ノードをクリックします。そのパネルに、プロンプト、**User Message** `{{request}}`、そして `"key": "liferay"`（あなたの Liferay、ブループリントなし）を含む **Retrieval-Augmented Generation** の設定があります。**Start** と **End** をクリックします。入ってくる変数と出ていく変数が表示されます。
3. **Clarity Answer Builder** のワークフローを開きます。**Start → LLM → End** で、その **User Message** は `{{originalRequest}}` と `{{gatheredInformation}}`、つまり検索結果を渡しています。

![モックの Agent Builder にある Clarity Content Search エージェントのワークフロー: 点線のキャンバス上の Start、Liferay Search、End ノードと、右のパネルにある Liferay Search ノードの Prompt、変数、User Message、Retrieval-Augmented Generation の設定。](screenshots/14-3-search-agent.png)

📖 **なぜ重要か:** 検索と文章作成を分けることが RAG のパターンです。検索エージェントは *チャットボットが何を知っているか* を決め、LLM エージェントは *どう話すか* を決めます。モデルが自分の記憶から答えないようにしているのは、"from the gathered information alone"（集めた情報だけから）と書いたプロンプトです。

### 14.4 — チャットボットを作って試す

🎯 **目標:** 両方のエージェントを使う **Clarity Assistant** チャットボットを作り、コンソールで試します。

**要件:** なし（ボーナス）· **スキル:** 指定なし。エージェントはモックの README を読みます

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 14.4` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the AI Hub mock's API, create an enabled chatbot "Clarity
Assistant", ERC CLARITY_ASSISTANT, with both Clarity agents assigned, the
placeholder message "Ask about eyewear, orders or careers" and the intro
message "Hi! I'm the Clarity Assistant. Ask me about our eyewear, orders
and returns, or careers at Clarity." Then ask it "What is your return
policy?" through its chat endpoint, as a site would, and show me the
answer, its sources and its run log.
```

✅ **確認**（モックのコンソールで。見るだけで、何も変更しません）:
1. **Chatbots** → **Clarity Assistant**: **Enable Chatbot** がオンで、**Assigned Agents** の下に両方のエージェントがチップで表示されています。
2. **Try It** で `What is your return policy?` と尋ね、**Run Log** を読みます。検索リクエスト、その結果、そしてエージェントの回答と、各ステップにかかった時間があります。回答は、未使用の商品なら配達から **30 日** 以内の返品を受け付けると答え、**Sources** に *What is your return policy?* があります。
3. `How many years of warranty do your frames have?` と尋ねます。Clarity のコンテンツには書かれていないので、回答は保証の情報が見つからなかったと答え、数字をでっち上げません。

![モックのチャットボット画面の Try It: Clarity の 30 日間の返品ポリシーについての回答、その出典、そして Guest としての Liferay の検索（200）と回答のステップを示す実行ログ。](screenshots/14-4-try-it.png)

⚠️ **一致しない場合:**
- *No enabled Liferay Search agent assigned:* エージェントが有効になっていないか、その ERC がチャットボットのエージェントに含まれていません。コンソールで両方を確認します。
- *Liferay refused the search as Guest (403):* 14.2 をやり直します。ポリシーが **Enabled** と **Default** の両方になっているか確認します。
- *回答が、文章ではなく結果の一覧になっている:* モックがエージェントのコマンドラインを見つけられなかったか、有効な LLM エージェントが割り当てられていません。モックを実行しているターミナルに、どちらかが表示されます。
- *exited with … または didn't answer within 120 seconds:* ターミナルでエージェントを 1 回実行して（たとえば `claude -p "hello"`）、サインインしているか確認します。

### 14.5 — Click to Chat で、すべてのページにチャットボットを置く

🎯 **目標:** 公開サイトのすべてのページに、Guest を含む誰にでもチャットのバブルを表示します。AI Hub のチャットボットを追加するのと同じ方法、つまり Liferay の **Click to Chat** とその **AI Hub** プロバイダーで、コードで設定します。

**要件:** なし（ボーナス）· **スキル:** `manage-sites`、`browser-verify`

🛠️ **AI を使わない場合:** プロンプトの代わりに `python3 no-ai/solve.py 14.5` を実行し、そのあとは以下の手順をいつもどおり行います（no-ai/README.md）。

💬 **プロンプト:**
```
Using the manage-sites skill, put the Clarity Assistant on every page of
the Clarity site with Liferay's Click to Chat and its AI Hub provider,
pointed at the AI Hub mock, all in code. bonus/ai-hub/README.md ("How
Liferay loads the chat") has the settings:
- AI Hub (the mock's Client ID, Client Secret and Service URL
  http://localhost:3010) and Click to Chat for the instance (enabled, site
  settings strategy inherit-or-override), as OSGi configuration files in
  configs/local/osgi/configs and bundles/osgi/configs;
- Click to Chat for clarity-public in the site initializer's
  site-settings.json: the AI Hub provider, account ID CLARITY_ASSISTANT,
  guest users allowed.
Deploy with scripts/deploy_site.sh, then use the browser-verify skill to
open Home as Guest, click the chat bubble and show me its first message.
```

✅ **確認**（見るだけで、何も変更しません）:
1. 管理者として、Clarity サイトで *Site Menu* → *Configuration* → *Site Settings* → **Click to Chat**: 有効で、**Chat Provider** が *AI Hub*、**Chat Provider Account ID** が `CLARITY_ASSISTANT`、**Guest Users Allowed** がオンです。すべて `site-settings.json` から来ています。
2. プライベートウィンドウで（Guest として）Clarity の Home ページを開きます。右下に丸いチャットのバブルがあります。クリックすると、*Clarity Assistant* とその紹介メッセージが表示されます。
3. `Do I have to pay for return shipping?` と尋ねます。数秒後に、回答（はい。ただし商品に欠陥がある場合や Clarity の誤りの場合は除きます）とその出典が表示されます。
4. *FAQ* など、別のページを開きます。そこにもバブルがあります。

![Clarity の Site Settings の Click to Chat: 有効で、AI Hub プロバイダー、アカウント ID は CLARITY_ASSISTANT、ゲストユーザーは許可。](screenshots/14-5-click-to-chat.png)

![Guest として見た Clarity の Home ページで、Clarity Assistant のチャットを開いたところ: 返品の送料についての回答とその出典。](screenshots/14-5-chat-on-site.png)

ℹ️ **注:** *Instance Settings* → *Platform* → **AI Hub** は、リリースフィーチャーフラグ **AI Hub (LPD-62272)** をオンにしたときだけ表示されます（*Instance Settings* → *Platform* → *Feature Flags* → *Release*）。設定ファイルはフラグなしでも動作します。その画面で値を見たい場合は、フラグをオンにします。

🧪 **受け入れ基準**（レベルの Playwright チェックがテストする内容。⭐ エクストラにあります）:

- **AC 14.2-1** · *API（Guest として）:* `GET /o/search/v1.0/search?search=return policy` が 200 を返し、その項目に *What is your return policy?* が含まれます。
- **AC 14.4-1** · *API（コンソールとして、`http://localhost:3010/api/state`）:* チャットボット `CLARITY_ASSISTANT` が有効で、割り当てられたエージェントは、有効な Liferay Search エージェントと有効な LLM エージェントです。
- **AC 14.4-2** · *API（サイトとして、`POST http://localhost:3010/api/chatbots/CLARITY_ASSISTANT/chat`）:* *What is your return policy?* に、30 日に触れた回答が返り、出典に *What is your return policy?* が含まれます。
- **AC 14.5-1** · *ブラウザー（Guest として）:* Home と FAQ ページに、`http://localhost:3010` からの Click to Chat の AI Hub スクリプト（`script#aihub-chatbot-widget-script`）が `chatbot-external-reference-code="CLARITY_ASSISTANT"` 付きであり、バブルをクリックすると紹介メッセージが表示されます。

⚠️ **一致しない場合:**
- *バブルがなく、エージェントのブラウザーでの確認ではチャットのスクリプトが見つかった:* モックが動いていません。もう一度起動します（14.1）。サイトはモックにリンクしているだけです。
- *バブルがなく、Site Settings に Click to Chat の値もない:* `site-settings.json` がデプロイされていません。それが `client-extensions/clarity-site/site-initializer/` にあるか確認し、もう一度デプロイするよう、エージェントに頼みます。
- *Site Settings に値はあるが、サインインしてもバブルがない:* インスタンスのファイルが `bundles/osgi/configs` にないか、インスタンスの Click to Chat が *Inherit or Override* になっていません（*Instance Settings* → *Content and Data* → *Click to Chat* を確認します）。
- *バブルに、チャットが利用できないと表示される:* チャットボットが無効になっているか、その ERC が *Chat Provider Account ID* と違います。

📖 **なぜ重要か:** これらは本物の AI Hub で行うのと同じ設定です。違うのは、*Service URL* と認証情報がモックではなく、あなたの AI Hub アカウントから来ることだけです。コードにしておけば、サイトのほかの部分と同じく、デプロイのたび、新しい環境のたびに戻ってきます。Click to Chat は、ページにもマスターにも手を入れずに、サイトのすべてのページに 1 つのチャットボットを置きます。サイトはインスタンスの選択を上書きできます。バブルは AI Hub にリンクしているだけなので、モックを止めても、サイトはチャットなしで動き続けます。

🚀 **次へ: 本物の Liferay AI Hub。** このレベルのすべては、AI Hub 自身の設定です。同じエージェント、同じチャットボット、同じ Click to Chat の設定で、モックの代わりに AI Hub の *Service URL* と認証情報を使います。本物の AI Hub では、Liferay のすぐに使えるエージェント、ガードレール、データソース、マネージドモデル、そして Liferay CMS の AI Assistant も使えます。あなたの Liferay で使うには、Liferay のアカウントチームにご相談ください。

## 🧠 ナレッジチェック

⏱ **約 3 分、各自で。** 各問題に答えを 1 つ選びます。答えは `bonus/ai-hub/README.md` の最後にあります。

**問題 1.** 管理者としてサインインしていても、チャットボットの検索は Guest が見られないものを何も見つけません。なぜですか。

- **A.** 検索 API は管理者のコンテンツを決して返さないから。
- **B.** モックは Guest として検索するので、権限によって結果が Guest の閲覧できるものに限られるから。
- **C.** Service Access Policy が管理者のコンテンツを隠すから。
- **D.** LLM エージェントが非公開の結果を除外するから。

**問題 2.** チャットボットが Clarity のサイトにない事実で答えないようにしているのは、どの設定ですか。

- **A.** Service Access Policy。
- **B.** 検索エージェントの Retrieval-Augmented Generation の設定、`"key": "liferay"`。
- **C.** LLM エージェントのプロンプト（集めた情報だけから答える）。
- **D.** チャットボットの紹介メッセージ。

**問題 3.** Service Access Policy を削除します。訪問者には何が見えますか。

- **A.** チャットボットは前と同じように答えるが、出典が少なくなる。
- **B.** サイトからバブルが消える。
- **C.** Liferay が訪問者にサインインを求める。
- **D.** チャットボットは検索できないので、答えられない。

## ⭐ エクストラ

早く終わったときのための任意の演習です。

### ⭐ 14.6 — ボーナス: ブループリントを使って検索する

🎯 **目標:** 11.2 の **Boost Associate Job Listings** ブループリントを使って検索する 2 つ目の検索エージェントです。これで、採用についての質問には求人情報だけが返ります。

💬 **プロンプト:**
```
Using the AI Hub mock's API, add an enabled Liferay Search agent "Clarity
Jobs Search" (ERC CLARITY_JOBS_SEARCH, description "Job openings at
Clarity.") that searches through the BOOST_ASSOCIATE_JOB_LISTINGS
blueprint (if no blueprint has that ERC, use the ERC of the "Boost
Associate Job Listings" blueprint), and assign it to CLARITY_ASSISTANT
too. Then ask the chatbot "Are you hiring warehouse staff?" and show me
the run log.
```

✅ **成功の目安:** コンソールのエージェントのワークフローパネルに `"blueprintExternalReferenceCode": "BOOST_ASSOCIATE_JOB_LISTINGS"`（またはあなたのブループリントの ERC）が表示され、同じ質問の **Try It** の実行ログに 2 回の検索があり、2 回目には `blueprintExternalReferenceCode` が付いています。

ℹ️ **注:** ブループリントは Liferay Enterprise Search の一部で、DXP Free Tier のキーには含まれていません（*セットアップ*、S.2）。*Applications* に *Blueprints* がない場合は、このボーナスを飛ばします。11.2 で無料キーの手順を選んだ場合も、検索に使うブループリントがありません。

### ⭐ 14.7 — ボーナス: Playwright でレベル 14 を確認する

🎯 **目標:** `tests/e2e/level-14.spec.ts`。レベル 14 の受け入れ基準（🧪）ごとに 1 つのテストを持ち、1.3 の Playwright スイートに追加します。プロンプトは自分で書きます。1.3 のプロンプトから始めて、このレベルの基準に向けます。AC 14.4-2 はエージェントの回答を待つので、2 分のタイムアウトを付けます。

✅ **成功の目安:**
1. モックを動かしたまま `npx playwright test level-14` を実行すると、受け入れ基準ごとに 1 つのテストが、それぞれの id の名前で実行され、すべて成功します。
2. モックを止めます。AC 14.4-1、AC 14.4-2、AC 14.5-1 が失敗し、AC 14.2-1 は成功したままです。14.9 をすでに作っている場合は、その 5 つのテストも失敗します。そのチャットはモックを通るからです。モックをもう一度起動すると、すべて成功します。

### ⭐ 14.8 — ボーナス: Click to Chat の代わりに埋め込みスニペットを使う

🎯 **目標:** Click to Chat を使わないサイトのために、同じバブルをフラグメントから表示します。モックと同じく、AI Hub がチャットボットのページの下部に表示する **Chatbot Code** を使います。

💬 **プロンプト:**
```
Using the scaffold-fragment and theme-and-design skills, add a "Clarity
Chat" fragment to the Clarity Components set in
client-extensions/clarity-site. Configuration: chatbotERC (text, default
"CLARITY_ASSISTANT") and aiHubURL (text, default "http://localhost:3010").
On the live page, its HTML is only the Chatbot Code that the AI Hub
mock shows at the bottom of the Clarity Assistant chatbot's page, with
the chatbot's ERC and the AI Hub URL taken from those two values.
In the page editor (layoutMode "edit"), render a small dashed label
"Clarity Chat: <chatbotERC>" instead of the script. Place it at the end of
both master pages, after the footer, with those two values. Deploy with
scripts/deploy_site.sh, then fetch Home as Guest and show me the
chatbot code in the HTML.
```

✅ **成功の目安:** Clarity の *Site Settings* で Click to Chat をオフにします。バブルは、今度はフラグメントから、すべてのページに表示されたままです。両方がオンでも、1 つのページに表示されるバブルは 1 つです。

### ⭐ 14.9 — ボーナス: Liferay CMS にタスクを追加するチームアシスタント

🎯 **目標:** *"Remind Christian to update the returns FAQ by Friday"* のような依頼を、Liferay CMS の **Team Tasks** スペースのタスクにする **Clarity Team Assistant** チャットボットです。AI Hub の **HTTP Request** ノードを使い、専用の OAuth クライアントで Liferay にサインインして行います。

⏱ **約 30 分。** **前提:** レベル 6（スペース、ストラクチャー、スペースのロール）と 14.1（モックが動いていること）。14.2 の検索用ポリシーは不要です。このチャットボットは検索しません。

ℹ️ **注:** これまでチャットボットは、Guest として Liferay を *読む* だけでした。*書き込む* には ID が必要です。ここでは `oAuthApplicationHeadlessServer` のクライアントエクステンションがそれで、Team Task のエントリだけを操作でき、ほかには何もできません。モックはこれでサインインします（`client_credentials`）。このチャットボットは訪問者向けではなく、Clarity のチーム向けです。モックは自分のコンソールにだけ答えるようにしているので、**Try It** で試し、公開サイトには決して置きません。`bonus/ai-hub/README.md` の *HTTP Request agents* を参照してください。

💬 **プロンプト 1（Liferay で）:**
```
Using the manage-cms, manage-roles-permissions, scaffold-client-extension
and setup-oauth skills, set up a task list for Clarity's team in CMS:
1. A Space "Team Tasks" (ERC space-team-tasks), connected to no site,
   with the Marketing and IT user groups as members and Clara Murphy as
   its administrator.
2. A structure "Team Task" (name TeamTask, ERC TEAM_TASK_STRUCTURE),
   accepted only in space-team-tasks, with a field ERC for every field:
   title (the task, required), assignee (text), dueDate (date) and
   details (long text).
   Access expectations: Space members can add, view and update tasks;
   only the Space administrator can delete; Guest gets nothing.
3. A client extension project client-extensions/clarity-ai-hub-oauth
   with only an oAuthApplicationHeadlessServer entry (ERC
   clarity-ai-hub-oauth) whose one scope is c_teamtask.everything.
   Deploy it after the structure exists.
Then prove it: get a token with that client without printing its secret,
create a task "Test the team task list" in space-team-tasks with it,
read it back, show that Guest can't list the Space's tasks, and delete
the test task twice, so it leaves the Recycle Bin too.
```

💬 **プロンプト 2（AI Hub のモックで）:**
```
Using the AI Hub mock's API (bonus/ai-hub/README.md, "HTTP Request
agents"), build a team assistant:
1. Save the clarity-ai-hub-oauth client's ID and secret from
   bundles/routes as the mock's Liferay connection, without printing
   the secret, and run its sign-in test.
2. An enabled HTTP Request agent "Clarity Task Creator" (ERC
   CLARITY_TASK_CREATOR, description "Adds a task to the Clarity team's
   task list.") that POSTs title, assignee, dueDate and details to
   /o/c/teamtasks/scopes/space-team-tasks. Its prompt: create a task only
   when the request asks for one; title is a short task in the imperative;
   assignee is the full name of the Clarity team member named (list the
   people in context-source/data/personas.csv in the prompt); dueDate is
   YYYY-MM-DD, or empty when no date is given; details holds anything else.
3. An enabled LLM agent "Clarity Task Reporter" (ERC
   CLARITY_TASK_REPORTER) whose prompt says: in one or two sentences,
   confirm what was added, for whom and by when; if nothing was added,
   say so and give an example of how to ask for a task.
4. An enabled chatbot "Clarity Team Assistant" (ERC
   CLARITY_TEAM_ASSISTANT) with both agents, the placeholder "Add a task
   for the team" and the intro "Hi! Tell me a task for the Clarity team,
   who it's for and when it's due."
Then ask it "Remind Christian to update the returns FAQ by Friday", and
show me the answer, the run log and the task as Liferay stores it.
```

✅ **成功の目安:**
1. モックの **Agent Builder** で、*Clarity Task Creator* は **HTTP Request agent** です。ワークフローは **Start → HTTP Request → End** で、ノードの **Request** に `POST`、パス、そして `{{variables}}` を含む本文が表示されます。
2. **Configurations** → **Liferay Connection**: Client ID が入力されていて、**Test Sign-In** にスコープ `c_teamtask.everything` が表示されます。
3. チャットボットの **Try It** で *Remind Christian to update the returns FAQ by Friday* と頼みます。回答がタスクを確認し、**Created in Liferay** にタスクが表示され、実行ログに本文と `POST`（200）が表示されます。トークンのリクエスト（200）が表示されるのは、モックがもう一度サインインしたときだけです。**Test Sign-In** の直後は、そのトークンを再利用します。
4. Clara Murphy として、*Global Menu* → *CMS* → **Team Tasks**: *Christian Carter* 向けの、今週金曜日が期限のタスクがあります。
5. *What's the weather like?* と尋ねます。何も作られず、回答はタスクの頼み方を説明します。

![モックの Clarity Task Creator のワークフロー: Start → HTTP Request → End と、ノードのプロンプト。](screenshots/14-9-http-request.png)

🧪 **受け入れ基準**（レベルの Playwright チェックに含まれます。モックに Team Assistant がない場合はスキップされます）:

- **AC 14.9-1** · *API（管理者として、および Guest として）:* ストラクチャー `TEAM_TASK_STRUCTURE`（`/o/c/teamtasks`）は `space-team-tasks` だけを受け入れ、`title`、`assignee`、`dueDate`、`details` を持ちます。Guest は `/o/c/teamtasks/scopes/space-team-tasks` を一覧できません。
- **AC 14.9-2** · *API（コンソールとして）:* `CLARITY_TEAM_ASSISTANT` が有効で、`/o/c/teamtasks/scopes/space-team-tasks` に `POST` する有効な HTTP Request エージェントと、有効な LLM エージェントを持ちます。Liferay Connection のシークレットが保存されていて、そのサインインテストに `c_teamtask.everything` が表示されます。
- **AC 14.9-3** · *API（コンソールとして）:* *Remind Christian to update the returns FAQ by Friday* で、*Christian Carter* 向けの、次の金曜日が期限のタスクが 1 つ作られます。（チェックはそれをまた削除します。）
- **AC 14.9-4** · *API（コンソールとして）:* *What's the weather like?* では何も作られず、回答がタスクの頼み方を説明します。
- **AC 14.9-5** · *API（Web ページとして、`Origin: http://localhost:8080`）:* チャットが `403` を返します。

⚠️ **一致しない場合:**
- *Liferay refused the OAuth client (401):* クライアントエクステンションがもう一度デプロイされ、その Client ID とシークレットが変わりました。2 つ目のプロンプトのステップ 1 をやり直します。
- *Liferay refused the entry (403)* で、ほかに何もない: トークンに `c_teamtask.everything` がありません。ストラクチャーができる前にクライアントエクステンションがデプロイされたためです。もう一度デプロイしてから、2 つ目のプロンプトのステップ 1 をやり直します。
- *Liferay refused the entry (404):* ストラクチャーが `space-team-tasks` を受け入れていないか、パスの複数形が `teamtasks` ではありません。ストラクチャーの REST パスと受け入れるスペースを読み返すよう、エージェントに頼みます。

📖 **なぜ重要か:** 読み取りと書き込みには、別の ID が必要です。検索は Guest として実行されるので、どの訪問者にも見えるものしか見えません。書き込みにはサインインが必要で、このクライアントのスコープは 1 つだけなので、Team Tasks を追加することはできても、Liferay のほかのものには何もできません。モデルは値を埋めるだけです。メソッドとパスはエージェントに固定されていて、これはモデルが守ってくれるよう願うガードレールではなく、あなたが設定するガードレールです。モックは 1 つのサービスアカウントでサインインするので、すべてのタスクはそのアカウントが作成したことになります。本物の AI Hub はチャットしている人の代わりに操作できるので、Liferay の権限と履歴に、誰が依頼したかが残ります。
