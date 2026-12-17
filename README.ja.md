<p align="right">
<a href="README.md">简体中文</a> | <a href="README.en.md">English</a> | <strong>日本語</strong> | <a href="README.ko.md">한국어</a>
</p>

# hoi4-haizaoyi-skills · 海藻怡の HOI4 Mod 開発スキル集

`SKILL.md` スキル機構を備えた AI コーディングアシスタント（豆包、Claude Code など）向けの『Hearts of Iron IV』Mod 開発スキルパックです。**海藻怡（Haizaoyi）** が整理・保守しています。
3 つのスキルはそれぞれ独立しており、単体でも、コレクション全体としてインストールしても使えます。

## スキル一覧

| スキルディレクトリ | 用途 | 規模 |
|---|---|---|
| [`hoi4-haizaoyi-formulas/`](./hoi4-haizaoyi-formulas/) | 中国語クイックリファレンス：Defines 定数と計算式、Modifier / Effect / Trigger の中国語の意味、装備と大隊編制コード、AI 戦略、陣営システム、On_Actions フック、傀儡国自治レベル、国境戦争テンプレート、さらに部品フィールドマップ `field-maps` と制作チュートリアル `cookbook` | 112 ファイル / 約 3.3 MB |
| [`hoi4-haizaoy-localisation/`](./hoi4-haizaoy-localisation/) | オリジナル中国語ローカライズ key ↔ テキスト相互検索（国策 / イベント / 民族精神 / テクノロジー / 建物 / 指揮官 / 特性 / 陣営 / 決議）。オリジナル `.gui` 空テンプレート 453 個のファイル名とディレクトリ構造リスト付き | 456 ファイル / 約 21 MB |
| [`hoi4-haizaoyi-doc/`](./hoi4-haizaoyi-doc/) | HOI4DOC 公式スクリプト構文ライブラリ（2774 エントリの英語原文 + 対応スコープ / ターゲット / そのまま使えるコード例）。Python 標準ライブラリのみのクエリスクリプト付き。コードを書く前にスコープを確認し、Invalid Scope / Malformed token を回避 | 14 ファイル / 約 2.3 MB |

> 注：`hoi4-haizaoy-localisation` のディレクトリ名にある `haizaoy` は歴史的なスペルミスで `i` が 1 つ足りません。スキル内の `name` フィールドはディレクトリと一致させています。将来のバージョンで `hoi4-haizaoyi-localisation` に統一する可能性があります。

## インストール

### 方法 1：コレクション全体をクローン

```bash
git clone https://github.com/COOOER/hoi4-haizaoyi-skills.git
```

必要なサブディレクトリを AI アシスタントのユーザースキルディレクトリへコピー（またはシンボリックリンク）します。豆包の例：

```bash
mkdir -p ~/.doubao/agent_mode/workspace/.user_skills
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-formulas      ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoy-localisation  ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-doc           ~/.doubao/agent_mode/workspace/.user_skills/
```

### 方法 2：単一スキルだけインストール

```bash
git clone --depth 1 https://github.com/COOOER/hoi4-haizaoyi-skills.git /tmp/haizaoyi-skills
cp -r /tmp/haizaoyi-skills/hoi4-haizaoyi-doc ~/.doubao/agent_mode/workspace/.user_skills/
```

インストール後、新しいセッションを開始するとスキルが認識されます。各スキルの詳しい使い方、クエリコマンド、メンテナンス手順は各ディレクトリの `SKILL.md` を参照してください。

## ディレクトリ構成

```text
hoi4-haizaoyi-skills/
├── README.md                      # このファイル（中国語、デフォルト）
├── README.en.md                   # 英語 README
├── README.ja.md                   # 日本語 README
├── README.ko.md                   # 韓国語 README
├── NOTICE.md                      # サードパーティ出典と著作権声明（使用前に必読）
├── LICENSE                        # MIT License（スクリプト / コード）
├── LICENSE-CC-BY-SA-4.0.txt       # CC BY-SA 4.0 法的テキスト（オリジナルデータ / ドキュメント）
├── hoi4-haizaoyi-formulas/        # 中国語クイックリファレンススキル
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
├── hoi4-haizaoy-localisation/     # ローカライズ検索スキル
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
└── hoi4-haizaoyi-doc/             # HOI4DOC 構文テンプレートスキル
    ├── SKILL.md
    ├── scripts/
    ├── references/
    └── NOTICE.md
```

## ライセンス

- **スクリプトとコード**（各スキルの `scripts/` 配下の Python など）：[MIT License](./LICENSE)
- **海藻怡が独自に整理したデータ、チュートリアル、ドキュメント**（`SKILL.md`、クイックリファレンス表、テンプレート、チュートリアルなど）：[CC BY-SA 4.0](./LICENSE-CC-BY-SA-4.0.txt)、署名「海藻怡」、派生作品は同一条件で共有する必要があります。
- **サードパーティ出典コンテンツ**（hoi4doc.dev から取得したデータ、hagane.works / 钢之工坊 のチュートリアルと転記表、Paradox ゲームファイルの抜粋、知乎や他作者の記事など）：**本リポジトリのライセンスでは許諾されません**。著作権は元の権利者に帰属します。詳細は [NOTICE.md](./NOTICE.md) を参照してください。

## 免責事項

『Hearts of Iron IV』および関連する名称、ロゴ、ゲームテキスト、スクリプト、素材の著作権と商標はすべて **Paradox Interactive** に帰属します。本リポジトリはコミュニティ製の Mod 開発参考資料であり、**非公式作品です。Paradox Interactive との提携、推奨、関連はありません**。

## 作者とフィードバック

海藻怡（Haizaoyi） · QQ：1297517540 · GitHub：[@COOOER](https://github.com/COOOER)

項目の追加、訂正、バージョン更新の Issue / PR を歓迎します。
