# ぶよぶよ｜不足素材の補完（2026-12-23 JST）
作業位置：02-A開始前のユーザー指定による補完。現行02合格0/13、製品・CI・ロードマップ・採用機能は変更しない。

## 実素材
| 分類 | 保存した個別実ファイル | 収録場所 |
| --- | ---: | --- |
| 6キャラクター（立ち絵＋肖像＋10反応/人） | 72 PNG | characters/*-parts.zip |
| 7ステージ＋タイトル背景 | 8 PNG | backgrounds/a-parts.zip, b-parts.zip |
| 5色の単体・質量2/3合体核・接続パーツ | 20 PNG | pieces/parts.zip |
| 5色×16方向マスク | 80 PNG | pieces/masks-color-1〜5.zip |
| ロゴ・4ボタン地・2盤面枠・NEXT等 | 13 PNG | ui/logo.png, ui/parts.zip |
| 12イベント＋6固有能力の効果音 | 18 OGG | audio/effects.zip |
| 6人×12声 | 72 WAV | audio/voices/、voice-verification.json |

合計：193個別PNG＋18個別OGG＋72個別WAV＝283実素材。原画10シートと独立ロゴも保持。ZIP内の画像・効果音は個別ファイルであり、ゲーム内に一枚絵として貼る方式ではない。キャラ・背景・UIは承認済みギャグ寄り画面を参照した新規生成候補。元の画面イメージの完全な複製や最終承認を意味しない。

## 参照元・制作コード
- 承認デザイン：../visual-preview-comedy-20261222/character.png、play.png、title-buyobuyo-four-menu.png
- 既存正式素材ID：../../01/assets/CURRENT_ASSET_CATALOG_20261218.json
- 現行タイトル4項目：ゲーム開始・設定・遊び方・終了。クイック開始を復活させない。
- source-provenance.json: 制作方法・参照画面のGit SHA。
- extract_characters.py / extract_visual_parts.py: 原画切出しと接続マスク合成コード。ImageMagick 7＋Python 3。再抽出はPNGのメタデータによりバイトSHAが異なる場合がある。納品ZIP実ファイルのSHAを正とする。
- characters/parts-manifest.json / visual-parts-manifest.json: 素材ID・元原画・切出座標・個別SHA256。
- audio/effect-manifest.json: Kenney既存収集原本18種類を割当済イベント名で独立コピー（新規音源収集と混同しない）。ライセンス同梱。全件FFmpegデコード済。
- audio/generate_nemo.py / voice-lines.json: 既存72台詞＋既存6話者IDを保つ。公式エンジンとローカルAPIを利用。https://github.com/VOICEVOX/voicevox_nemo_engine/releases ／ https://voicevox.hiroshiba.jp/nemo/term/ 。クレジット「VOICEVOX Nemo」。現環境の localhost:50021 接続拒否、GitHub配布元への直接接続タイムアウト、ライブラリ・Dockerなし。実音声WAV 0件。別エンジンへの切替なし。
- verify_assets.py: ZIP実体のSHA照合・PNGデコード・マスク辺判定・OGGヘッダ確認。Pillowが必要。verification.jsonは今回の実行結果。

## 未完了（合格としない）
- 公式立ち絵1024×1024、肖像512×512に対し、多くの個別PNGは約362×362で解像度不足。ポムの6画像に不透明部分の切断境界接触を検出。原画・切出候補は保持するが、最終用再制作/目視修正が必要。
- 7背景は836×470/471の静止合成原画。1920×1080の正式版および各3独立層（計21層）未制作。
- マスク80/80方向一致は画像の上下左右端のアルファ検査のみ。隣接時の継ぎ目、核の視認性、盤面への組込検査は未実施。UI枠の寸法/可読性も実プレイ試験未実施。
- 音声72点は2026-12-23に公式Nemoで取得。発音・聴感・同期・実機再生は未検査。新規SE生成は設定要求が拒否され音源生成なし、既存CC0素材を使用候補にした。聴感・ミックス・発音・同期未検査。
- 製品実装・物理Win11/コントローラ試験は今回0。02-A未着手、0/13。将来の正式素材の合格数に流用しない。

**追補：** [音声実制作・72ファイルの確認結果](audio/NEMO_PRODUCTION.md)。過去のエンジン未取得/0WAV記述は前回時点の失敗履歴であり、現行判定は実取得72/72。


**追補（新規原画・高解像度書出し・3層背景）：** [新規素材、実PNG101点、マニフェスト、検査・制作コード](upgrade-20261223/README.md)。音声72点の実取得に続いて、新規原画19点、1024/512pxの個別キャラクター72点、1920×1080の独立背景21層と合成背景8点を保存済。ポム6点の原画境界修正を確認。旧反応54点は拡大のみ、ネイティブ高精細再制作は残る。旧不足記録は履歴。正式02の0/13は維持。
