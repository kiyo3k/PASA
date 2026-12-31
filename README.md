<h1 align="center">PublicAddressSystemAddon（館内放送外部追加機能）</h1> 

自作デバイス　館内放送外部追加機能<br>
４３３ｍｈｚ　ＲＸ４８０Ｅ　２基　８ｃｈ<br>
館内への情報共有に使用<br>
ＰＡアンプのラインインへ接続し館内へ受信したチャンネルに応じたＭＰ３を再生<br>


<a href="https://www.youtube.com/watch?v=hJfpC8kJHmI">
  <img src="./images/261230122554786.JPG" alt="デモ動画を見る（音声あり）" width="480">
</a>
<br>
▲ クリックするとYouTubeで再生されます（音声あり）

## **開発ボード**

   Raspberry pi PICO

## **ＰＣＢ基板**

   [kicadで設計](./KiCad/) 

## **使用モジュール**

  DS1302 - RTCモジュール <br>
  RX480E - ４３３ｍｈｚ受信モジュール <br>
  SSD1306 - 有機ELディスプレイモジュール <br>
  TRRS BreakOut - 3.5mm オーディオ ジャック <br>
  DFPlayerMini - mp3Player <br>

## 参考文献・使用ライブラリ (References)
[Eivs氏作成のmicropython-ssd1306-oled-1.3-driversを使用　感謝](https://github.com/Eivs/micropython-ssd1306-oled-1.3-drivers/blob/main/ssd1306.py)<br>

## 作成者 (Author)
[@kiyo3k](https://github.com)
<br>
残念ながら私の職場環境ではこれ以上のブラッシュアップはできなくなった。<br>
誰かの役になるといいな。

