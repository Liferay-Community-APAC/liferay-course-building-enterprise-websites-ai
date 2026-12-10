<!-- source-sha: f84da43582ba -->
# セットアップ — ワークスペース、Liferay DXP、MCP サーバー

⏱ **約 60 分**（講義を含む）· **前提:** 事前準備

**作るもの:** VS Code で開いたコースリポジトリ、PostgreSQL 上で動く Liferay DXP、Liferay の MCP サーバーにつながった AI エージェント、そしてこのあとのすべてのセッションが読む 2 つのコンテキストファイル。初日の朝に一度だけ行います。

<!-- walkthrough: setup-option-a -->

▶ **まず見る:** セットアップを Option A（Docker）で紹介する、ナレーション付きの 4 分のウォークスルーです。セットアップを短くする前に収録したものなので、`admin.properties` を手で作成し、MCP を別の手順で有効にしています。今はどちらも S.3 の 1 つのプロンプトで行います。

**用語**
- **ワークスペースのルート:** VS Code で開く `bewl-ai` フォルダー。ターミナルはここで開き、手順に別の指示がない限り、すべてのコマンドはここで実行します。
- **コンテキストファイル:** `solution-context.md`（Clarity が何を作っているか）と `solution-index.yaml`（何が完了し、何が残っているか）。新しいエージェントセッションは、これらからプロジェクトの状況を読み取ります。
- **要件 R1 から R13:** Clarity の要件です。`context-source/clarity-brief.md` のセクション 8 にあります。
- **Option A または B:** PostgreSQL と Liferay DXP の動かし方（S.2）。**Option A** は Docker で、両方を `docker-compose.yml` からコンテナとして動かします。**Option B** は Docker を使わず、PostgreSQL をコンピューターにインストールし、Liferay を `bundles/` の Tomcat バンドルとして動かします。どちらでも問題なく、どちらの場合も Liferay の起動と停止は自分で行います。
- **Blade:** Liferay のコマンドラインツール。エージェントはこれでクライアントエクステンションをビルドしてデプロイします。
- **MCP サーバー:** `/o/mcp` にある Liferay の Model Context Protocol サーバー。エージェントは、`curl` コマンドを手書きする代わりに、Liferay の API をツールとして呼び出せます。

ℹ️ **注:** 始める前に、[事前準備](https://liferay-community-apac.github.io/resources/bewl-ai-prerequisites/)を終えておいてください。Git、JDK 21、Blade（クライアントエクステンションをビルドします）、VS Code と AI エージェントのインストールとサインイン、そして Liferay の動かし方に応じて必要なものです。Option A なら、8 GB のメモリで動く Docker と、取得済みの Liferay DXP と PostgreSQL のイメージ。Option B なら、インストール済みの PostgreSQL 16 と、ダウンロード済みの Liferay DXP バンドルです。DXP のアクティベーションキーのファイルも手元に用意します。[Liferay DXP Free Tier](https://one.liferay.com/p/liferay-dxp-free-tier) の無料キーか、one.liferay.com で発行された開発者キーです。このコースでは、無料キーに制限が 1 つあります。Search Blueprints がありません（S.2 を参照）。これらはすべて、S.0 のプロンプトが確認します。

### S.0 — コースリポジトリを取得して VS Code で開く

🎯 **目標:** コースリポジトリがコンピューター上にあり、VS Code でフォルダーとして開かれていること。そして、エージェントがコースの指示を読んでいること、コンピューターが Liferay を起動できる状態であることを確認すること。

**スキル:** なし。プロンプトだけで完結します

💡 **お使いのコンピューターで Docker、Java、Blade をインストールまたは実行できない、あるいはメモリが 16 GB 未満ですか？** 代わりに **GitHub Codespaces** でコースを実行します。すべてがインストール済みのクラウドマシンです。手順 1 から 5 の代わりに、この章の最後にある [*GitHub Codespaces でコースを実行する*](#running-the-course-in-github-codespaces) に従い、そのあと手順 6 に戻ります。

📋 **プロンプトの前に:**
1. **コース用の短いフォルダーを選びます。** スペースを含まず、OneDrive、iCloud Drive、Dropbox で同期されるフォルダーの外にあるパスを使います。同期ツールは、ビルドが書き込むファイルをロックします。macOS と Linux では `~/courses`、Windows では `C:\courses` を使います。
2. **ターミナルを開きます**。macOS や Linux では *Terminal* アプリ、Windows では *PowerShell* です。フォルダーを作成し、その中に移動します。

   macOS と Linux:
   ```bash
   mkdir -p ~/courses
   cd ~/courses
   ```

   Windows（PowerShell）:
   ```powershell
   New-Item -ItemType Directory -Force C:\courses
   Set-Location C:\courses
   git config --global core.longpaths true
   ```
   最後の行で、Windows の Git が Liferay ワークスペースの長いパスを扱えるようになります。
3. **リポジトリを `bewl-ai` という名前のフォルダーにクローンします。** GitHub のアカウントは不要です。
   ```bash
   git clone https://github.com/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai.git bewl-ai
   ```
   1 分ほどかかり、`Resolving deltas: 100%`（または `done`）で終わります。
4. **VS Code でフォルダーを開きます。** VS Code を起動し、*File* → *Open Folder…*（macOS では *File* → *Open…*）を選び、`courses/bewl-ai` を選択して *Open*（Windows では *Select Folder*）をクリックします。中のファイルではなく、**フォルダー**を開きます。そうすることで、エージェントがコースの指示とスキルを見つけられます。

   VS Code の `code` コマンドをインストールしている場合は、`cd bewl-ai` のあと `code .` でも同じことができます。
5. **フォルダーを信頼します。** VS Code が *Do you trust the authors of the files in this folder?*（このフォルダーのファイルの作成者を信頼しますか？）と聞くので、**Yes, I trust the authors** をクリックします。Restricted Mode では、エージェントとターミナルがフォルダー内で動作できません。
6. **VS Code のターミナルを開きます**。*Terminal* → *New Terminal* です。フォルダーのルートで開きます。ワークブックではここを**ワークスペースのルート**と呼びます。これ以降、手順に別の指示がない限り、すべてのコマンドをこのターミナルで実行します。
7. **エージェントのチャットを開きます**。事前準備の確認のときと同じです。
   - *Claude Code:* Claude アイコンをクリックするか、コマンドパレット（*View* → *Command Palette…*）から *Claude Code: Open* を実行します。
   - *OpenAI Codex:* 左のバーの Codex アイコンをクリックします。
   - *GitHub Copilot:* Chat ビュー（*View* → *Chat*）を開き、モードを **Agent** に切り替え、*Auto* ではなく最新の **Claude Sonnet**（または最新の GPT）モデルを選びます。無料の Copilot プランでは、ほかのモデルはアップグレードが必要で、選択肢は *Auto*（*Copilot Fusion* と表示）だけです。そのままで構いません。セットアップはそれで動きます。残りはワークブックの *GitHub Copilot を速くする* にあります。

   求められたらサインインします。
8. 下のプロンプトを送ります。エージェントがファイルの読み取りやコマンドの実行の許可を求めたら、何をしようとしているかを読んでから許可します。既定では、エージェントはファイルを変更したりコマンドを実行したりする前に確認を求めます。このコースではその設定のままにしてください。

💬 **プロンプト:**
```
Read this workspace's instructions (.claude/CLAUDE.md, or AGENTS.md if
that's the file you read). Don't install, start, stop or change anything.

1. Answer in four short lines: what this workspace is for, the Liferay DXP
   version named in gradle.properties, the folder your skills come from, and
   the absolute path of the workspace root.
2. Check that this computer is ready to start Liferay (workbook Setup S.2):
   my operating system; Java 21 and Blade on the PATH; whether ports 8080
   and 5432 are free; an activation key (.xml) in configs/local/deploy/;
   if Docker is running, how much memory it has (Liferay needs 8 GB); if
   it isn't, whether PostgreSQL's psql is installed. If there's no key,
   list the activation key files (.xml) in my Downloads folder and offer to
   copy the one I pick.
3. Finish with a table: each check, its result, and for each one that
   failed, the fix for my operating system.
```

📋 **プロンプトの後に:** キーがまだ `configs/local/deploy/` にない場合は、コピーするファイルをエージェントに伝えるか、自分でダウンロードフォルダーから VS Code の Explorer のそのフォルダーへキーファイルをドラッグします。無料キー（`Liferay Free Activation Key.xml`）か、one.liferay.com からダウンロードした開発者キーです。どちらの入手方法も[事前準備](https://liferay-community-apac.github.io/resources/bewl-ai-prerequisites/#bw-key)にあります。このフォルダーの `.xml` ファイルはすべて git で無視されるので、コンピューターの外に出ることはありません。

✅ **確認**（見るだけで、何も変更しません）:
1. エージェントの回答: Clarity Vision Solutions の Liferay Workspace、`dxp-2026.q3.10`、そして `.claude/skills`（Claude Code）または `.agents/skills`（ほかのエージェント）が挙がっている。ワークスペースのルートは、開いた `bewl-ai` フォルダーである。
2. エージェントの表: すべての確認項目が合格しているか、不合格の項目に修正方法が付いている。S.2 の前に修正します。Option B（S.2）では Docker が動いている必要はありませんが、PostgreSQL は必要です。
3. VS Code のステータスバー（左下）: ブランチ **main** が表示されている。

⚠️ **一致しない場合:**
- エージェントがこれらのファイルを見つけられないと言う: VS Code でフォルダーではなくファイルが開かれているか、別のフォルダーが開かれています。手順 4 をやり直します。
- Docker のメモリが 8 GB 未満: S.2 の Option A の *一致しない場合* に、お使いのシステムでの設定方法があります。
- ポート 8080 または 5432 が使用中: 別の Liferay か PostgreSQL が動いています。先に停止するか、コース用にインストールした PostgreSQL 16 であれば Option B でそれを使います。
- この時点でエージェントが Liferay の起動や何かのインストールを申し出る: 断ります。それは S.2 で自分で行います。

### S.1 — コンテキストファイルを用意する

🎯 **目標:** 新しいエージェントセッションがプロジェクトの状況を読み取れる、ワークスペースのルートにある 2 つのファイル。`solution-context.md`（Clarity が何を作っているか）と `solution-index.yaml`（何が完了し、何が残っているか）です。

**スキル:** なし。プロンプトだけで完結します

💬 **プロンプト:**
```
We're building Clarity Vision Solutions' public enterprise website on Liferay
DXP during a two-day course. Seed two files at the workspace root:
solution-context.md and solution-index.yaml.

First confirm that context-source/clarity-brief.md and context-source/README.md
exist. Stop and tell me if either is missing; don't invent content.

solution-context.md: read the brief and write a short summary (one page, not
a copy): who Clarity is, the site's five goals, the personas with their
responsibilities, the two sites, and where the content lives (CMS Spaces).
Cite context-source files by path instead of copying them.

solution-index.yaml: a top-level "requirements" list with one entry per
requirement R1-R13 in section 8 of the brief, each with: id, title, level
(the number in the brief's "Built in" column), status: todo, and an empty
artifacts list.

Don't create or change anything else. Read both files back to me.
```

✅ **確認**（見るだけで、何も変更しません）:
1. VS Code の `solution-context.md`: 1、2 画面に収まり、ペルソナが挙がっている。
2. VS Code の `solution-index.yaml`: 13 個のエントリがあり、すべて `status: todo`。

🧪 **受け入れ基準**（レベル 1 の Playwright ボーナス、1.3 がこれらをテストします）:

- **AC S.1-1** · *ファイル:* `solution-context.md` と `solution-index.yaml` がワークスペースのルートにある。
- **AC S.1-2** · *ファイル:* `solution-index.yaml` に 13 個のエントリ（R1 から R13）を持つ `requirements` リストがあり、それぞれに `id`、`title`、`level`、`status` がある。

⚠️ **一致しない場合:** `solution-context.md` が 1、2 画面よりずっと長い場合は、エージェントに短くするよう頼みます。新しいセッションは毎回これを読むので、長いファイルはコースの残りのすべてのプロンプトでトークンを消費します。

### S.2 — PostgreSQL と Liferay DXP を起動する

🎯 **目標:** PostgreSQL と Liferay DXP 2026.Q3.10 がコンピューター上で動き、Liferay が `http://localhost:8080` にあること。

**スキル:** なし。自分で行います

動かし方は 2 つあります。**どちらでも問題ありません。** お使いのコンピューターに合うほうを選びます。同じ Liferay が、同じ `configs/local/portal-ext.properties` と同じ `bundles/` フォルダーを読むので、このあとのすべての演習、スクリプト、プロンプトはどちらでも同じように動きます。どちらを使っているかは、エージェントが自分で確認します（S.4）。

| | Option A: Docker | Option B: Docker なし |
| --- | --- | --- |
| PostgreSQL | コンテナ | コンピューターにインストール |
| Liferay | コンテナ | Blade が `bundles/` に展開する Tomcat バンドル |
| 起動と停止 | `docker compose up -d --wait` / `docker compose stop` | `blade server start --tail` / `blade server stop` |
| 必要なもの | Docker と、そこに割り当てる 8 GB のメモリ | PostgreSQL 16 と Liferay DXP バンドル（事前準備でダウンロード済み） |
| 選ぶ場面 | Docker がある、またはインストールできる | Docker を使えない、または使いたくない（管理されたノート PC など）、あるいは Docker が Liferay に十分なメモリを割り当てられない |

どちらの Option でも、先にアクティベーションキーが `configs/local/deploy/` にある必要があります（S.0 で確認済みです）。無料キーは `localhost` 用に発行されているので、ワークブックのとおり `http://localhost:8080` で Liferay を開きます。

⚠️ **始める前に:** Liferay の起動と停止は、エージェントではなくあなたが行います。`docker compose up`、`stop`、`restart`、`down`、`blade server start`、`stop` をエージェントに実行させないでください。Liferay を再起動するとエージェントの MCP 接続が切れ、エージェントのセッション内で起動したサーバーは、そのセッションが終わると停止します。

🔑 **無料キーを使っていますか？** DXP Free Tier には **Liferay Enterprise Search**（Search Blueprints、検索エレメント、セマンティック検索、検索チューニング）が含まれず、無料キーに追加することもできません。このコースで影響を受けるのはレベル 11 だけで、影響を受ける各演習に無料キーの手順があります。ボーナス 14.6 は飛ばします。Liferay が起動したらキーを確認するには、*Global Menu* → *Applications* を開きます。**Blueprints** がなければ、レベル 11 の無料キーの手順に従います。開発者キーなら、すべて書かれたとおりに動きます。

#### Option A: Docker

📋 **手順**（この演習にプロンプトはありません）:
1. **Docker が動いていることを確認します**（Colima: `colima start`、Rancher Desktop または Docker Desktop: アプリが開いている）。メモリは S.0 で確認した 8 GB です。
2. **PostgreSQL と Liferay を起動します。** VS Code のターミナルで、ワークスペースのルートで実行します。
   ```bash
   docker compose up -d --wait
   ```
   3 つのコンテナが作成されます。`clarity-postgres`、`clarity-liferay-init`（`bundles/` フォルダーを準備してから終了します）、`clarity-liferay` です。そのあと、Liferay が応答するまで待ちます。初回の起動ではデータベースを作成するため、数分かかります（コースの前にイメージを取得していない場合は、そのダウンロード（数 GB）の分も長くかかります）。`Container clarity-liferay Healthy` で終わります。

   その間に Liferay の起動を見守るには、2 つ目のターミナル（*Terminal* → *New Terminal*）で `docker compose logs -f liferay` を実行します。`Ctrl+C` で止まるのはログの追跡で、Liferay は止まりません。

そのあと、下の *確認* に進みます。Liferay と PostgreSQL は `docker compose stop` で停止し、`docker compose up -d --wait` で再び起動します。停止しても、コンピューターを再起動しても、データは Docker のボリュームに残ります。データが削除されるのは `docker compose down -v` を実行したときだけです。

#### Option B: Docker なし

📋 **手順:**
1. **コンピューターで PostgreSQL 16 を動かします**。ユーザー `liferay`（パスワード `liferay`）とデータベース `lportal` を、ポート 5432 で用意します。これは `configs/local/portal-ext.properties` がすでに想定している設定なので、ワークスペースは何も変わりません。お使いのシステムを選びます。

   **macOS（Homebrew）:**
   ```bash
   brew install postgresql@16
   brew services start postgresql@16
   "$(brew --prefix postgresql@16)/bin/psql" -d postgres -c "CREATE ROLE liferay LOGIN PASSWORD 'liferay';" -c "CREATE DATABASE lportal OWNER liferay;"
   ```
   Homebrew がありませんか？ [Postgres.app](https://postgresapp.com/) でも動きます。*Applications* に入れて開き、PostgreSQL 16 のサーバーを作成して起動し、最後のコマンドを `/Applications/Postgres.app/Contents/Versions/16/bin/psql` で実行します。

   **Windows、管理者権限なし**（zip を使い、インストーラーは使いません）: [EDB のバイナリのページ](https://www.enterprisedb.com/download-postgresql-binaries)から Windows x86-64 用の **PostgreSQL 16** の zip をダウンロードし、`C:\courses` に展開します。`C:\courses\pgsql` ができます。そのあと PowerShell で実行します。
   ```powershell
   C:\courses\pgsql\bin\initdb.exe -D C:\courses\pgsql-data -U postgres -A trust -E UTF8 --no-locale
   C:\courses\pgsql\bin\pg_ctl.exe -D C:\courses\pgsql-data -l C:\courses\pgsql-data\server.log start
   C:\courses\pgsql\bin\psql.exe -U postgres -d postgres -c "CREATE ROLE liferay LOGIN PASSWORD 'liferay';" -c "CREATE DATABASE lportal OWNER liferay;"
   ```
   この PostgreSQL は、あなたのコンピューターだけ（`localhost`）で待ち受け、Windows と一緒には起動しません。コンピューターを再起動するたびに、Liferay より先に `pg_ctl.exe … start` の行をもう一度実行します。管理者権限がある場合は、EDB の PostgreSQL 16 インストーラーでも構いません。`postgres` ユーザーに覚えておけるパスワードを付け、その `bin` フォルダーから、そのパスワードで `psql.exe` の行を実行します。

   **Linux（Ubuntu または Debian）:**
   ```bash
   sudo apt install postgresql
   sudo -u postgres psql -c "CREATE ROLE liferay LOGIN PASSWORD 'liferay';" -c "CREATE DATABASE lportal OWNER liferay;"
   ```
   `apt` はディストリビューションの PostgreSQL をインストールしますが、16 より古いことがあります（Ubuntu 22.04 は 14）。`psql --version` で確認し、古い場合は代わりに [PostgreSQL 公式の apt リポジトリ](https://www.postgresql.org/download/linux/ubuntu/)から `postgresql-16` をインストールします。

   `psql` の各行は `CREATE ROLE` と `CREATE DATABASE` と応答します。*already exists* と表示された場合は、以前に作成済みです。そのまま続けます。
2. **バンドルを準備します**。ワークスペースのルートで実行します。macOS と Linux では:
   ```bash
   bash scripts/setup_bundle.sh
   ```
   Windows（PowerShell）では:
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts\setup_bundle.ps1
   ```
   このスクリプトは `blade server init` を実行します。DXP 2026.Q3.10 を `bundles/` に展開し、`configs/common` と `configs/local`（`portal-ext.properties`、アクティベーションキー、OSGi の設定）をそこにコピーします。事前準備で `~/.liferay/bundles` にダウンロードしたバンドルを使います。ない場合は、先にダウンロードします（1 GB 以上）。続いて、バンドルのサンプルのデータベースと検索インデックスを削除します。残したままだと、Liferay は Clarity の管理者ではなく Liferay のサンプル管理者で起動します。`Done. Start Liferay yourself with: blade server start --tail` で終わります。

   このスクリプトは一度だけ動きます。`bundles/` にすでに Tomcat バンドルがある場合は、何も変更せずに止まるので、起動したことのある Liferay を削除することはありません。
3. **Liferay を起動します:**
   ```bash
   blade server start --tail
   ```
   初回の起動ではデータベースを作成するため、数分かかります。`Server startup in [...] milliseconds` が出るのを待ってから `Ctrl+C` を押します。止まるのはログの追跡で、Liferay は止まりません。

**お使いのコンピューターで Blade や Gradle がブロックされている場合は**、手順 2 を手作業で行います。バンドルをダウンロードして展開し、ワークスペースの設定をそこにコピーして、サンプルデータを削除します。macOS と Linux では:
```bash
curl -fLO https://releases-cdn.liferay.com/dxp/2026.q3.10/liferay-dxp-tomcat-2026.q3.10-1793707249.tar.gz
mkdir -p bundles
tar -xzf liferay-dxp-tomcat-2026.q3.10-1793707249.tar.gz -C bundles --strip-components 1
cp -R configs/common/. configs/local/. bundles/
rm -rf bundles/data bundles/osgi/state
```
Windows（PowerShell）では:
```powershell
curl.exe -fLO https://releases-cdn.liferay.com/dxp/2026.q3.10/liferay-dxp-tomcat-2026.q3.10-1793707249.zip
New-Item -ItemType Directory -Force bundles
tar -xf liferay-dxp-tomcat-2026.q3.10-1793707249.zip -C bundles --strip-components 1
robocopy configs\common bundles /E
robocopy configs\local bundles /E
Remove-Item -Recurse -Force bundles\data, bundles\osgi\state
```
ダウンロードもブロックされている場合は、講師からファイルを受け取り（USB メモリなどで）、そのファイルがある場所から残りを実行します。Liferay を一度起動したあとは、最後の行を絶対に実行しないでください。Liferay のファイルが削除されます。手順 3 の代わりに `bundles/tomcat/bin/catalina.sh run`（Windows: `bundles\tomcat\bin\catalina.bat run`）で Liferay を起動します。そのターミナルは開いたままにします。そこで `Ctrl+C` を押すと Liferay が停止します。デプロイにも Gradle は不要です。エージェントは `scripts/build_cx.py` を使います（ワークブックの *作業のルール*）。

そのあと、下の *確認* に進みます。Liferay は `blade server stop` で停止し、`blade server start --tail` で再び起動します。PostgreSQL が動いていなければ、先に起動します（Windows で zip を使った場合は、コンピューターを再起動するたびに）。

##### Option B の最後の手段: PostgreSQL の代わりに Hypersonic

PostgreSQL も動かせない場合、Liferay は元の BEWL コースと同じく、バンドルに組み込まれた小さなデータベースである **Hypersonic** を使えます。Liferay は試用以外での使用を推奨しておらず、このリリースでは、コースの一部で 2 つの問題が知られています。**CMS のストラクチャーの削除が止まることがある**（レベル 6）ことと、**同じトリガーに 2 つの通知アクションがあると Liferay がデッドロックすることがある**（レベル 12）ことです。どちらも再起動が必要です（`blade server stop` のあと `blade server start --tail`）。できれば PostgreSQL を使ってください。

Option B の手順 1 を飛ばし、手順 2 で `--hypersonic`（Windows: `-Hypersonic`）を付けます。
```bash
bash scripts/setup_bundle.sh --hypersonic
```
スクリプトが `configs/hypersonic/portal-setup-wizard.properties` も `bundles/` にコピーします。そのあと Liferay を起動します（手順 3）。*Portal Properties* の `jdbc.default.url` が `jdbc:hsqldb:` で始まるようになり、データベースは `bundles/data/hypersonic` にあります。あとで自分で `blade server init` を実行すると、このファイルが上書きされます。その場合は、Liferay を起動する前にもう一度コピーします（`cp configs/hypersonic/portal-setup-wizard.properties bundles/`）。

#### 確認（両方の Option 共通）

✅ **確認**（見るだけで、何も変更しません）:
1. `http://localhost:8080` を開く: Liferay のホームページが表示される。
2. `admin@clarityvisionsolutions.com`、パスワード `learn` でサインインします。初回のサインインでは、Liferay Enterprise Search に関する *Terms of Use*（利用規約）のお知らせが表示されます。ページの読み込みが終わってから、内容を読み、**Done** で閉じます。閉じるまでは、すべての管理画面がこれに覆われ、管理画面を読む Playwright ボーナスのテストが失敗します。
3. *Global Menu* → *Control Panel* → *Server Administration* → *Properties* → *Portal Properties*: `jdbc.default.url` に `postgresql` が含まれている（Hypersonic の場合は `jdbc:hsqldb:`）。

🧪 **受け入れ基準**（レベル 1 の Playwright ボーナス、1.3 がこれらをテストします）:

- **AC S.2-1** · *ブラウザー（Guest として）:* `http://localhost:8080/` がエラーではなく Liferay のページで応答する。
- **AC S.2-2** · *ブラウザー（管理者として）:* `configs/local/admin.properties` の認証情報で `/c/portal/login` からサインインすると成功する。

⚠️ **一致しない場合:**
- **ポート 8080 または 5432 がすでに使用されている:** 先に、もう一方のプログラムを停止します。Option A と B を同時に動かさないでください。どちらもポート 8080 を使い、どちらの PostgreSQL も 5432 を使います。
- **Option A: `docker compose up -d --wait` が `clarity-liferay is unhealthy` で終わる、Liferay が再起動を繰り返す、または終了コード 137 で停止する:** たいていは Docker のメモリが足りません。`docker compose logs liferay` の最後を読み、Docker に 8 GB を割り当ててから、もう一度 `docker compose up -d --wait` を実行します。

  **macOS で Colima:** Colima を 8 GB で再起動します。
  ```bash
  colima stop
  colima start --cpu 4 --memory 8 --vm-type vz --mount-type virtiofs
  ```

  **macOS で Docker Desktop:** *Settings*（歯車アイコン）→ *Resources* → *Advanced* で **Memory** を 8 GB 以上に設定し、**Apply & restart** をクリックします。

  **Windows（Rancher Desktop または Docker Desktop）:** どちらもコンテナを WSL 2 で動かし、その WSL 2 が上限を決めます。PowerShell で、ユーザーフォルダーの `.wslconfig` に上限を書き込み、WSL を再起動します。
  ```powershell
  Set-Content -Path "$env:USERPROFILE\.wslconfig" -Value "[wsl2]`nmemory=8GB"
  wsl --shutdown
  ```
  すでに `.wslconfig` がある場合は、代わりに VS Code で開き、`[wsl2]` の下に `memory=8GB` を設定します。そのあと Rancher Desktop または Docker Desktop を終了して、もう一度起動します。

  **Linux（Docker Engine）:** Docker はコンピューターのメモリを直接使うので、コンピューターのメモリが 8 GB 未満の場合にだけ失敗します。自分のユーザーが `sudo` なしで `docker` を実行できること（`docker ps` が動くこと）を確認します。できない場合は、`sudo usermod -aG docker $USER` を実行し、ログアウトしてログインし直します。
- **Option A、Linux のみ:** Liferay のコンテナはユーザー ID 1000 で動き、ログファイルをそのユーザーだけが読める形で書き込みます。`id -u` が `1000` を出力しない場合（ほとんどの Linux では最初のユーザーは 1000 です）、エージェントは `bundles/logs` を読めません。Option B を使ってください。それでも PostgreSQL を Docker で動かしたい場合は、Option B の手順 1 を飛ばし、代わりに `docker compose up -d postgres` を実行します。
- **Option B: ログに `localhost:5432` への `Connection refused` が出る:** PostgreSQL が動いていません。起動してから（Windows: `pg_ctl.exe … start` の行、macOS: `brew services start postgresql@16`）、`blade server stop` と `blade server start --tail` を実行します。
- **Option B: `password authentication failed for user "liferay"`:** `liferay` ユーザーのパスワードが違います。Option B の手順 1 と同じように、`psql` で `ALTER ROLE liferay PASSWORD 'liferay';` を実行します。
- **Option B: すべての API 呼び出しが 403 を返す、または Clarity の管理者としてサインインできない:** バンドルのサンプルデータが残ったまま、Liferay が一度起動していました。Liferay を停止し、`bundles/` を削除し、`lportal` データベースを削除して作り直し（`DROP DATABASE lportal;` のあと `CREATE DATABASE` の行）、手順 2 をもう一度行ってから起動します。

📖 **なぜ重要か:** どちらの Option でも、同じ Liferay が手に入ります。Option A では、Liferay のコンテナがワークスペースの `bundles/` の下にあるいくつかのフォルダーを共有します（初回の起動時に作成されます）。Option B では、Tomcat バンドルそのものが `bundles/` に*あります*。どちらの場合も、エージェントはクライアントエクステンションを `bundles/osgi/client-extensions` にデプロイし、`bundles/logs` のログを読むので、両方で同じように動きます。違うのは Liferay の起動と停止の方法だけです。

### S.3 — エージェントを Liferay につなぐ

🎯 **目標:** チャットにパスワードを入力することなく、エージェントが Clarity の管理者として Liferay にサインインでき、`http://localhost:8080/o/mcp` にある Liferay の MCP サーバーにつながっていること。これで、`curl` コマンドを手書きする代わりに、Liferay の API をツールとして呼び出せます。

**スキル:** `mcp-server`

💬 **プロンプト:**
```
Using the mcp-server skill, connect me to this workspace's running Liferay.

1. If configs/local/admin.properties doesn't exist, copy it from
   configs/local/admin.properties.example (the training admin). Confirm
   .gitignore lists admin.properties.
2. Read the admin email and password from it, never printing the password,
   and check them: GET /o/headless-admin-user/v1.0/my-user-account with Basic
   auth on Liferay's HTTP port (CLAUDE.md says how to find it). Show me the
   name and emailAddress from the response.
3. Probe the MCP server: a JSON-RPC initialize request to /o/mcp, with the
   same Basic auth. Show me the serverInfo. The workspace already turns the
   server on (configs/local/osgi/configs); if /o/mcp answers 404, follow the
   skill to turn it on, without restarting Liferay.
4. Register it as an HTTP (Streamable HTTP, not SSE) MCP server named
   "liferay" in the configuration file of the agent I'm using right now:
   .mcp.json for Claude Code, .vscode/mcp.json for GitHub Copilot,
   .codex/config.toml for Codex. Authenticate with a Basic Authorization
   header built from configs/local/admin.properties.
5. Make sure .gitignore lists that configuration file: it holds a credential.
6. Tell me exactly how to restart my session so the server loads.
```

📋 **プロンプトの後に:**
1. **エージェントのセッションを再起動します**（チャットを閉じて開き直すか、VS Code のウィンドウを再読み込みします）。エージェントが MCP の設定を読むのは、セッションの開始時だけです。
2. エージェントに求められたら、プロジェクトの `liferay` サーバーを承認します（Claude Code は `.mcp.json` のサーバーについて確認を求めます）。
3. **GitHub Copilot:** あとでチャットに *1 workspace customization needs an update to keep working* と表示されたら、**Review Migrations** をクリックし、**Migrate…**、**Migrate** の順にクリックします。Copilot の新しいエージェントランタイムは MCP サーバーを `.mcp.json` から読むため、`liferay` を `.vscode/mcp.json` からそこへ移します。サーバーはそのまま動き、`.mcp.json` も git に無視されます。

✅ **確認**（見るだけで、何も変更しません）:
1. エージェントの回答: *Clarity Admin*、`admin@clarityvisionsolutions.com`、そして `serverInfo` が表示されている。どのメッセージにもパスワードが含まれていない。
2. VS Code の `configs/local/admin.properties`: 管理者のメールアドレスとパスワードがある。あなたが入力したのではなく、エージェントがコースのテンプレートからコピーしたものです。
3. 再起動後の、エージェントの MCP サーバーの一覧（Claude Code: `/mcp` と入力、Copilot: コマンドパレットで *MCP: List Servers*、Codex: MCP の設定）: `liferay` が接続済みとして表示されている。Copilot は初回の使用時にサーバーを起動するので、*Stopped* と表示されることがあります。その場合は選択して **Start Server** をクリックします。
4. *Global Menu* → *Control Panel* → *Instance Settings* → *Platform* → *MCP Server*: **Enabled** にチェックが入っている。変更はしません。

![Instance Settings → MCP Server。Enabled にチェックが入っています。設定が保存されていないというお知らせは想定どおりです。ワークスペースはこのフォームではなく、設定ファイルで有効にしているためです。](screenshots/s-4-mcp-server.png)

🧪 **受け入れ基準**（レベル 1 の Playwright ボーナス、1.3 がこれらをテストします）:

- **AC S.3-1** · *ファイル:* `configs/local/admin.properties` があり、git に無視されている（`git check-ignore` が一致する）。
- **AC S.3-2** · *API（管理者として）:* `my-user-account` がメールアドレス `admin@clarityvisionsolutions.com` を返す。
- **AC S.3-3** · *API（管理者として）:* `/o/mcp` への JSON-RPC の `initialize` リクエストが `serverInfo` を返す。
- **AC S.3-4** · *ファイル:* エージェントの MCP 設定ファイル（`.mcp.json`、`.vscode/mcp.json`、または `.codex/config.toml`）があり、git に無視されている。

⚠️ **一致しない場合:** サーバーが接続済みと表示されているのにツールが 1 つもない場合は、セッションの開始後に Liferay が再起動されています。再接続するか、セッションを再起動します。

📖 **なぜ重要か:** Liferay DXP 2026.Q3 の MCP サーバーは、すべてのヘッドレス API（サイト、ページ、CMS、オブジェクト、コマース、ユーザーなど）をツールとして公開します。エージェントは実行時にそれらを見つけ、認証したユーザーの権限で呼び出します。2026.Q3 では、スイッチが 2 つあります。`configs/local/portal-ext.properties` のフィーチャーフラグ `LPD-63311` と、*MCP Server* のインスタンス設定です。この設定は通常の OSGi の設定で、ワークスペースが `configs/local/osgi/configs` に用意しています。どちらも Liferay の初回の起動から有効です。認証情報ファイルは、このあとのすべてのセッションがサインインに使います。エージェントはこれを Basic 認証に使い、パスワードを表示しません。

### S.4 — 環境を読み取る

🎯 **目標:** 再起動したセッションで、何かを構築する前に、このあとのすべてのプロンプトが頼る事実をエージェントが確認すること。

**スキル:** なし

💬 **プロンプト:**
```
Read .claude/CLAUDE.md (or .agents/ if that's what you use) and tell me,
without changing anything: the workspace root, the DXP version from
gradle.properties, the database Liferay is using, whether Liferay runs in
Docker or as a Tomcat bundle and on which port, how you authenticate,
whether the liferay MCP server is available to you (call it to list its
tool sets), and which sites already exist in the instance.
```

✅ **確認**（見るだけで、何も変更しません）:
1. VS Code の `gradle.properties` と `configs/local/portal-ext.properties`: エージェントの報告と一致している。
2. エージェントの回答: MCP サーバーのツールセットを、記憶からではなく、サーバーを呼び出して一覧にしている。
3. *Global Menu* → *Control Panel* → *Sites*: Liferay の既定のサイトしかない。Clarity のサイトはまだない。

ℹ️ **注:** これ以降は、直前の演習をそのまま引き継がない演習に移るときに、ワークブックの *作業のルール* にあるとおり、新しいエージェントセッションを始めます。VS Code で新しいセッションを始めるには、*Claude Code:* チャットで `/clear` と入力します。*OpenAI Codex:* Codex パネル上部の **New chat**（+）をクリックします。*GitHub Copilot:* Chat ビュー上部の **New Chat**（+）をクリックし、*Agent* モードのままであることを確認します。

### GitHub Codespaces でコースを実行する

🎯 **目標:** JDK 21、Blade、Python、Node、Docker、Chrome、エージェントの拡張機能がすでにインストールされたクラウドマシンでコースを実行し、自分のコンピューターに何もインストールしたり許可したりしなくて済むこと。

**スキル:** なし。自分で行います

**必要なもの:**
- **GitHub アカウント**（無料のもので構いません）と、ブラウザーか、**GitHub Codespaces** 拡張機能を入れた VS Code。
- `github.com`、`*.github.dev`、`*.app.github.dev` に届くネットワーク。あなたのコンピューターは画面を表示するだけで、ダウンロード、ビルド、Liferay はすべて GitHub のクラウドで動きます。
- **使用量:**
  - Codespace は 4 コアと 16 GB です。無料の個人アカウントには月 120 コア時間が含まれ、このマシンで約 30 時間になります。2 日間には十分です。
  - Codespace は、操作がないまま 30 分たつと停止します。各日の終わりには自分で停止します。[github.com/codespaces](https://github.com/codespaces) で、その Codespace の **⋯** メニューを開き、**Stop codespace** を選びます。

📋 **手順:**
1. **アクティベーションキーを Codespaces のシークレットとして保存します**（任意ですが、手順が 1 つ省けます）。
   1. [github.com/settings/codespaces](https://github.com/settings/codespaces) を開き、**New secret** をクリックします。
   2. 名前を `LIFERAY_ACTIVATION_KEY` にします。
   3. キーファイル（`.xml`）をテキストエディターで開き、内容全体を値として貼り付けます。
   4. *Repository access* で `Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai` を選びます。

   Codespace はこれを `configs/local/deploy/` に書き込みます。このフォルダーは git に無視されます。シークレットがない場合は、S.0 にあるとおり、あとでキーファイルを Explorer のそのフォルダーにドラッグします。
2. **Codespace を作成します:** [codespaces.new/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai](https://codespaces.new/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai?quickstart=1) を開き、**Create codespace** をクリックします。マシンタイプは 4 コアと 16 GB に設定済みです。

   初回の作成には約 10 分かかります。Blade と Chrome をインストールし、Liferay をダウンロードします（数 GB）。2 回目以降の起動は 1 分ほどです。
3. **できれば、自分のコンピューターの VS Code で開きます**。Codespace で、メニュー（左上の ☰）を開き、**Open in VS Code Desktop** を選びます。すると VS Code が、Liferay をあなたのコンピューターの `http://localhost:8080` に転送します。ワークブックに書かれているとおりで、`localhost` 用に発行された無料キーにも合います。

   **ブラウザーだけを使いますか？** それでも動きます。その場合、Liferay は **Ports** タブ（*Terminal* の隣）の **Liferay (8080)** の行にあるアドレス、`https://<your-codespace>-8080.app.github.dev` にあります。ワークブックでブラウザー用に `http://localhost:8080` と書かれている箇所では、代わりにこのアドレスを使います。エージェントは Codespace の中で引き続き `localhost:8080` を使います。
4. **S.0 の手順 6 から続けます。** 違いは 3 つです。
   - ワークスペースのルートは `bewl-ai` ではなく `/workspaces/liferay-course-building-enterprise-websites-ai` です。
   - Claude Code、Codex、GitHub Copilot Chat の拡張機能はインストール済みです。自分のものにサインインします。
   - ブラウザーでは、VS Code が確認なしにフォルダーを **Restricted Mode** で開くことがあります（ステータスバーの左に *Restricted Mode* と表示）。それをクリックし、S.0 の手順 5 と同じように **Trust** をクリックします。
5. **S.2 はほとんど自動で済みます。** Codespace に（シークレットから）キーがあれば、Codespace は起動するたびに PostgreSQL と Liferay（Option A）を起動します。S.3 の認証情報ファイルも用意済みです。`docker compose up -d --wait` を実行します。Liferay が応答した時点で戻ります。すでに応答していれば、すぐに戻ります。Codespace の作成後に自分でキーをドラッグした場合も、このコマンドで初めて Liferay を起動します。そのあと S.2 の *確認* を行います。

⚠️ **コースが終わるまで Codespace を残しておきます。** 作業はその中にあります。Codespace を削除すると、ワークスペースと Liferay も削除されます。停止した場合や、離席中に GitHub が停止した場合は、どちらも残ります。再起動のあとは、Codespace が Liferay を自動でまた起動します。`docker compose up -d --wait` で、応答するまで待てます。

📖 **なぜ重要か:** Codespace はほかの全員と同じ `docker-compose.yml` とワークスペースを動かすので、すべての演習、スクリプト、プロンプトがそのまま動きます。違うのはコンピューターの場所だけです。興味があれば、設定は `.devcontainer/` にあります。
