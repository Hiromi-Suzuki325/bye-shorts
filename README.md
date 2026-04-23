# Shortsよさようなら

YouTubeの主要なShorts表示を非表示にするChrome拡張機能です。

## 機能

- ホームフィードのShortsセクションを非表示
- サイドバーの「ショート」リンクを非表示
- 検索結果・おすすめ・関連動画のShortsを非表示
- チャンネルページのShortsタブを非表示
- 通知のShortsを非表示
- `/shorts/` URLに直接アクセスした場合、通常の動画ページへリダイレクト

## インストール方法

1. このリポジトリをダウンロード（zip展開 または git clone）
2. Chromeで `chrome://extensions` を開く
3. 右上の「デベロッパーモード」をオンにする
4. 「パッケージ化されていない拡張機能を読み込む」をクリック
5. このフォルダを選択する

## ファイル構成

```
bye-shorts/
├── manifest.json   # 拡張の設定
├── content.js      # Shortsリダイレクト処理
├── content.css     # Shorts非表示スタイル
├── icon16.png
├── icon48.png
└── icon128.png
```

## 動作環境

- Google Chrome（Manifest V3対応）

## ライセンス

MIT
