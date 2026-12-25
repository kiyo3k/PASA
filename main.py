#################  Public Address System Addon  #############################################
#
# 26-02-08 Ver 1    ハードをRaspberryPiZeroからPocoへ変更し再設計
# 26-08-08 Ver 1.1  ssd1306モジュール追加
# 26-08-17 Ver 2    433mhz受信モジュールRX430E追加（２ｃｈ化）
#                   ＰＣＢ化対応
# 26-08-23 Ver 2.1  RX430Eの出力抵抗５Vを３Vに降圧するために整流ダイオード（1N4148）を入れて
#                   Ｄ０～Ｄ７をＰＵＬＬＵＰに変更
#############################################################################################
from machine import Pin, UART, SoftI2C
from utime import sleep
from ds1302 import DS1302
import ssd1306
import errno

led = Pin('LED', Pin.OUT)

led.on()


# rtc

ds = DS1302(Pin(26),Pin(27),Pin(28))


#433mhzピン

myD0 = Pin(2, Pin.IN, Pin.PULL_DOWN)
myD1 = Pin(3, Pin.IN, Pin.PULL_DOWN)
myD2 = Pin(4, Pin.IN, Pin.PULL_DOWN)
myD3 = Pin(5, Pin.IN, Pin.PULL_DOWN)
myD4 = Pin(19, Pin.IN, Pin.PULL_DOWN)
myD5 = Pin(18, Pin.IN, Pin.PULL_DOWN)
myD6 = Pin(17, Pin.IN, Pin.PULL_DOWN)
myD7 = Pin(16, Pin.IN, Pin.PULL_DOWN)



# UART初期設定

uart = UART(0, baudrate=9600, tx = Pin(12), rx = Pin(13))


#ssd1603

i2c = SoftI2C(scl=Pin(7), sda=Pin(6), freq=100000)
#i2c = I2C(0, scl=Pin(9, Pin.OUT, Pin.PULL_UP), sda=Pin(8, Pin.OUT, Pin.PULL_UP), freq=100000)
WIDTH = 128
HEIGHT = 64

oled = ssd1306.SSD1306_I2C(WIDTH, HEIGHT, i2c, addr=0x3C)
oled.rotate(True)

oled.text("BOOT", 0, 0)

logl = ["BOOT", "", "", ""]

oled.show()

sleep(1)


def uartaWL(UBIT=0x01):
    
    try:

        sdata = bytes([0x7e, 0xFF, 0x06, 0x12, 0x00, 0x00, UBIT, 0xEF])
        uart.write(sdata)


        LogName = "CONTACT.log"

        f = open(LogName,  "a")

        f.write('%s' % (ds.date_time()))
        f.write(",")
        f.write('%s' % UBIT)
        f.write("\n")

        f.close()


        t = ds.date_time(None)

        if t is not None:

            s = "{:02d}{:02d}{:02d} {:02d}{:02d}{:02d}".format(t[0], t[1], t[2], t[4], t[5], t[6])

            dt_str = f"{s[4:]} {int(str(UBIT), 16)}ch"

            print(dt_str)

        logl.pop(0)
        logl.append(dt_str)


#        oled.poweron()

        # 画面クリア
        oled.fill(0)

        # 文字を描画
        oled.text(logl[3], 0, 0)
        oled.text(logl[2], 0, 16)
        oled.text(logl[1], 0, 32)
        oled.text(logl[0], 0, 48)

        # 画面を更新
        oled.show()

        sleep(1)

    except OSError as e:
        # タイムアウトエラー（Errno 110 / ETIMEDOUT）を特定してキャッチ
        if e.errno == errno.ETIMEDOUT:
            print("エラー: OLEDディスプレイからの応答（タイムアウト）がありません。")
            print("配線や電源、I2Cアドレスを確認してください。")
            # ここに接続失敗時の代替処理（ログ記録や、画面なしで続行など）を書く
        else:
            # タイムアウト以外のOSErrorはそのまま再発生させる
            raise e
    

    print("UBIT", UBIT)

def main():

    while True: 

        if myD0.value() == 1:

            uartaWL(0x01)

        if myD1.value() == 1:

            uartaWL(0x02)

        if myD2.value() == 1:

            uartaWL(0x03)

        if myD3.value() == 1:

            uartaWL(0x04)

        if myD4.value() == 1:

            uartaWL(0x05)

        if myD5.value() == 1:

            uartaWL(0x06)

        if myD6.value() == 1:

            uartaWL(0x07)

        if myD7.value() == 1:

            uartaWL(0x08)

if __name__ == "__main__":
    main()





