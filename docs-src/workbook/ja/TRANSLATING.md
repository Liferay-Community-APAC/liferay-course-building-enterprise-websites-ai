# Translating the workbook into Japanese

`docs-src/workbook/ja/<file>.md` is the Japanese version of `docs-src/workbook/<file>.md`. `scripts/build_docs.py` builds it into `docs/workbook/ja/`. This file isn't published.

## What to keep in English

- **Code blocks and prompts.** Keep every fenced block (```) byte for byte, including the prompts. The agent gets the same instructions in every language, and the walkthroughs show the same prompts.
- **Inline code, file paths, commands, URLs, ERCs, keys and IDs** (`PERSONA-CHRISTIANCARTER`, `configs/local/admin.properties`).
- **Liferay UI labels**, written in *italics* or **bold** as in the English text: *Global Menu* → *Control Panel* → *Users and Organizations*, **Save**, **Publish**. The course instance runs in English, so learners look for the English label. You may add a short Japanese gloss in parentheses the first time a label appears on a page, when the meaning isn't obvious.
- **Names**: Clarity, Clarity Vision Solutions, the personas (Christian Carter), product names (Liferay DXP, Liferay CMS, AI Hub, Claude Code, GitHub Copilot, VS Code, Playwright, Docker), site names, role and user group names (Marketing Coordinator, Site Content Contributor, Marketing).
- **Acceptance criteria ids** (AC 1.1-3), requirement ids (R1), exercise numbers (1.1, ⭐1.3).

## Structure must match exactly

The build gives each Japanese heading the anchor of the English heading in the same position, so links and the walkthroughs land on the right step in both languages. So:

- Translate every heading, and add or remove none. Same `#` levels, same order.
- Keep every list, table, image, quiz option and blank-line layout. Translate image alt text.
- Keep links' targets; translate their text. Links to `../walkthroughs/…` stay as they are.
- The first line of the file is `<!-- source-sha: … -->` (the English file's hash, written by the build's `--stamp` option). Leave it, and update the translation when the build says the English changed.

## The fixed labels

Use these exactly (the build styles paragraphs by them):

| English | Japanese |
| --- | --- |
| `# Level 1 — Users and permissions` | `# レベル 1 — ユーザーと権限` (keep `レベル N — `) |
| `# Setup` heading of 00-setup | `# セットアップ — …` |
| ⏱ **About 35 minutes**, with the talk and the knowledge check · **Builds on:** Setup | ⏱ **約 35 分**（講義とナレッジチェックを含む）· **前提:** セットアップ |
| **What you'll build:** | **作るもの:** |
| 🔄 **First, get the latest course updates.** | 🔄 **まず、コースの最新の更新を取得します。** |
| **Key terms** | **用語** |
| 🎯 **Goal:** | 🎯 **目標:** |
| **Requirement:** R1 · **Skills:** | **要件:** R1 · **スキル:** |
| 💬 **Prompt:** | 💬 **プロンプト:** |
| 📋 **Before the prompt:** / **After the prompt:** / **Steps:** | 📋 **プロンプトの前に:** / **プロンプトの後に:** / **手順:** |
| ✅ **Verify** | ✅ **確認** |
| ✅ **Success looks like:** | ✅ **成功の目安:** |
| ⚠️ **If it doesn't match:** | ⚠️ **一致しない場合:** |
| 🧪 **Acceptance criteria** | 🧪 **受け入れ基準** |
| *API, as the admin:* / *Browser, as Christian Carter:* | *API（管理者として）:* / *ブラウザー（Christian Carter として）:* |
| 📖 **Why it matters:** | 📖 **なぜ重要か:** |
| ℹ️ **Note:** | ℹ️ **注:** |
| 🧹 **Clean up** | 🧹 **後片付け** |
| ## 🧠 Knowledge check | ## 🧠 ナレッジチェック |
| ⏱ **About 3 minutes, on your own** | ⏱ **約 3 分、各自で** |
| **Question 1.** | **問題 1.** |
| - **A.** … | - **A.** …（選択肢の記号は A–D のまま） |
| ## ⭐ Extras | ## ⭐ エクストラ |
| ### ⭐ 1.2 — Bonus: … | ### ⭐ 1.2 — ボーナス: … |
| **Part 2 — Clara approves** | **パート 2 — Clara が承認する** |
| Ask next: | 次に聞く: |
| Day 1 / Day 2 / Day 3 | 1日目 / 2日目 / 3日目 |

## The walkthrough line

The English `▶ **Watch first:** [Level 1: …](../walkthroughs/level-1.html) ([日本語](…)), a 2-minute narrated walkthrough of …` becomes, in Japanese, the marker below on its own line, followed by one sentence saying what it shows. The build replaces the marker with the Japanese walkthrough player, embedded in the page:

```
<!-- walkthrough: level-1 -->

▶ **まず見る:** 1.1 とその確認を紹介する、ナレーション付きの 2 分のウォークスルーです。
```

Where the English line also names a second walkthrough (Level 1's ⭐ extras), put a second marker, `<!-- walkthrough: level-1-extras -->`, right after the `## ⭐ エクストラ` heading's first paragraph.

## Terms

Use the terms of the Japanese walkthroughs (`docs-src/walkthroughs/*/ja.json`):

| English | Japanese |
| --- | --- |
| agent | エージェント |
| prompt | プロンプト |
| skill | スキル |
| persona | ペルソナ |
| user group / role / site role / regular role | ユーザーグループ / ロール / サイトロール / 通常ロール |
| permission | 権限 |
| site / page / content page | サイト / ページ / コンテンツページ |
| master page / page template / display page template | マスターページ / ページテンプレート / 表示ページテンプレート |
| fragment / style book / navigation menu | フラグメント / スタイルブック / ナビゲーションメニュー |
| client extension / site initializer | クライアントエクステンション / サイトイニシャライザー |
| collection / mapping | コレクション / マッピング |
| object / object entry / field / picklist | オブジェクト / オブジェクトエントリ / フィールド / ピックリスト |
| Space (CMS) / structure / entry | スペース / ストラクチャー / エントリ |
| workflow / approve / reject | ワークフロー / 承認 / 却下 |
| catalog / product / SKU / price list | カタログ / 商品 / SKU / 価格表 |
| blueprint / facet / search page | ブループリント / ファセット / 検索ページ |
| headless API | ヘッドレス API |
| personalization | パーソナライゼーション |
| acceptance criterion | 受け入れ基準 |
| verify / check | 確認する |
| knowledge check | ナレッジチェック |
| catch-up kit | キャッチアップキット |
| activation key | アクティベーションキー |
| workspace / workspace root | ワークスペース / ワークスペースのルート |
| sign in / sign out | サインイン / サインアウト |
| impersonate | 代理ログイン（*Impersonate User*） |
| Guest (the role, a visitor) | Guest（未ログインの訪問者） |

## Style

Plain, polite です・ます form, short sentences, addressed to the learner, as in the walkthrough captions. Half-width space between Japanese and Latin words or numbers (`5 つの`, `Clarity の`). Full-width punctuation 、。（） in Japanese sentences. Don't add or drop content: the Japanese page says what the English page says.
