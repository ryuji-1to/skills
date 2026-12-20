# Skills

イラストやプロダクトの機能紹介ビジュアルを制作するための、再利用可能な Codex スキル集です。

Reusable Codex skills for creating original illustrations, product feature visuals, and editable SVG graphics.

## スキル一覧

| スキル | 用途 |
| --- | --- |
| [monochrome-doodle-illustration](skills/monochrome-doodle-illustration/SKILL.md) | モノクロの手描き風イラストを制作する |
| [product-feature-visuals](skills/product-feature-visuals/SKILL.md) | 機能・サービス・仕組み・メリットを説明する幅広いビジュアルを制作する |
| [native-ui-feature-illustration](skills/native-ui-feature-illustration/SKILL.md) | 精密なUI断片を使った、自然な質感の機能紹介イラストをSVGで制作する |

## 作例

### Native UI Feature Illustration

SVGのネイティブ図形とタイポグラフィで操作前後を表現します。元のSVGは編集可能です。

<img src="skills/native-ui-feature-illustration/assets/migration-example.png" alt="データ移行の機能紹介" width="480" />
<img src="examples/native-ui-feature-illustration/receipt-to-expense.png" alt="レシートから経費を登録する機能紹介" width="480" />

- [SVG作画ガイド（日本語）](skills/native-ui-feature-illustration/references/svg-drawing-guide.md)
- [データ移行のSVG](skills/native-ui-feature-illustration/assets/migration-example.svg)
- [レシートのHTML実例](examples/native-ui-feature-illustration/receipt-to-expense.html)

### Product Feature Visuals

UIを用いた操作説明から、物や人、抽象的なサービスのメリットまで、テーマに合わせた説明画像を制作します。

<img src="examples/product-feature-visuals/voice-to-notes.png" alt="音声の文字起こし" width="320" />
<img src="examples/product-feature-visuals/organized-information.png" alt="情報を一か所に整理" width="320" />
<img src="examples/product-feature-visuals/refill-service.png" alt="詰め替えサービス" width="320" />
<img src="examples/product-feature-visuals/remote-collaboration.png" alt="文書の共同編集" width="320" />

### Monochrome Doodle Illustration

黒い線と部分的なベタ塗り、余白を活かす手描き風のイラストを制作します。

<img src="examples/monochrome-doodle-illustration/dog-stretch.png" alt="伸びをする犬" width="320" />
<img src="examples/monochrome-doodle-illustration/plant-care.png" alt="植物に水をやる人" width="320" />

## インストール

リポジトリを取得して、使いたいスキルのディレクトリをCodexのスキルフォルダへコピーします。

```sh
git clone https://github.com/ryuji-1to/skills.git
cd skills
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/native-ui-feature-illustration "${CODEX_HOME:-$HOME/.codex}/skills/"
```

3つすべて使いたい場合は、同様に `skills/` 内の各ディレクトリをコピーしてください。すでに同名スキルがある場合は、既存の内容と照合して必要に応じて更新します。

## 使い方

Codexでスキル名と作りたい内容を指定します。

```text
$native-ui-feature-illustration を使って、データ移行が簡単にできることを紹介するSVGを作って。
```

```text
$product-feature-visuals を使って、サービスの機能を説明するイラストを3点作って。
```

```text
$monochrome-doodle-illustration を使って、コーヒーを飲むペンギンのイラストを描いて。
```

`native-ui-feature-illustration` には、ローカルのSVGやHTMLを指定したサイズのPNGに書き出すスクリプトも含まれています。実行にはPython 3とChromeまたはChromiumが必要です。

```sh
python3 skills/native-ui-feature-illustration/scripts/render_png.py \
  skills/native-ui-feature-illustration/assets/migration-example.svg migration.png
```
