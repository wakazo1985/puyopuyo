# ぶよぶよ｜02-A開始前の不足素材追加制作
2026-12-23 JST。製品本体・ロードマップ・既存CIを変更しない素材候補の追加制作。

- source/: 新規原画19点（6人新規1254×1254立ち絵、ポム6ポーズ修正シート、7ステージ独立層原画、補正用4シート、タイトル原画）。
- export/characters/: 1024×1024立ち絵・反応66点、512×512肖像6点。6立ち絵は新規原画、6肖像はそこから切出し。ポム6反応は新規シートのコマ切出し。その他54反応は既存原画を拡大した暫定素材で、新規高精細原画の不足は残る。
- export/backgrounds/layers/: 7ステージ各遠景・中景・前景の独立透明層（遠景のみ不透明）21点。1920×1080の共通座標。元原画の切出し・リサイズであり、元絵のネイティブ解像度と区別。
- export/backgrounds/composites/: 7ステージの合成確認画像＋タイトル背景、計8点、1920×1080。
- export_upgrade.py / stage-specs.json: 元原画から個別PNGを書き出すコード、切出座標・アンカー。ImageMagick/Pillowを使用。版によってPNGバイトが異なるため、同梱マニフェストは同じ実行の実ファイルに対して照合。
- verify_upgrade.py: 寸法・SHA・境界・透過・既存マスク80点・音声72点・効果音18点を検査するコード。
- character-upgrade-manifest.json / stage-upgrade-manifest.json / verification.json: 実行した出力と検査証拠。
- 原画は承認済ギャグ寄り紙絵本庭園の方向を参照した新規制作候補。キャラ固有能力・合体の製品実装や各画面の最終合格ではない。
- Windows実機での表示、接続継ぎ目、合体・CPU対戦・発音・聴感・実ゲーム同期は別途検査必要。正式02は0/13、02-A未着手。

## 実行検証（追加）
- [GitHub Actions 書出し実行](https://github.com/wakazo1985/puyopuyo/actions/runs/51268298421)：PNG101点作成・寸法/ハッシュ/透明/音声の検査完了。
- [GitHub Actions Chromium検査](https://github.com/wakazo1985/puyopuyo/actions/runs/51268747728)：PNG214点デコード、7背景3層合成、実既存盤面描画の消去13フレーム、軽減モーション、WAV72・OGG18デコード、各形式のオフライン音声レンダリング。詳細は browser-verification.json と candidate-render-preview.png。製品の新機能実装確認ではない。
- verify_mask_seams.py / mask-seam-verification.json：同色上下左右の接続組合せ全640対、フルサイズ隣接端の不透明画素41px一致。縮尺・完成ゲームの隙間/画質を合格と扱わない。
- ブラウザー検査用の分離ブランチワークフローを asset-browser-run.yml として保存。現行本体CIは変更なし。
