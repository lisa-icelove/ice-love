import pyxel
import time

# 画面サイズ
W = 160
H = 120

# プレイヤー（パドル）の位置と大きさ
pad_x = 70
pad_y = 110
pad_w = 20
pad_h = 4
pad_s=2

# ボールの位置と速さ
ball_x = 80
ball_y = 60
vx = 1
vy = 1

zikan=0
game=False

# #　プレイヤーの強化アイテム
# type="speed"
# ss=10
# sx=0
# sy=10
# type="size"
# ts=10
# tx=0
# ty=10
# ball=False
# kekka=100

def update():
    global pad_x, ball_x, ball_y, vx, vy ,pad_w,zikan,game#ball,kekka,ss,sx,sy,ts,tx,ty,pad_s,

    # --- パドルの操作 ---
    if pyxel.btn(pyxel.KEY_LEFT):
        pad_x -= pad_s
    if pyxel.btn(pyxel.KEY_RIGHT):
        pad_x += pad_s

    # --- ボールの移動 ---
    ball_x += vx
    ball_y += vy

    # --- 壁との反射 ---
    if ball_x < 0 or ball_x > W - 3:
        vx = -vx
    if ball_y < 0:
        vy = -vy

    # --- パドルとの当たり判定 ---    
    if ((pad_x <= ball_x and ball_x <= pad_x + pad_w) and
        (pad_y - 3 <= ball_y and ball_y <= pad_y)):
        vy+=0.1
        vx+=0.1
        vy = -vy
        # ball=True

    # --- 下に落ちたらリセット ---
    if ball_y > H:
        # 初期位置にもどす
        ball_x = 80
        ball_y = 60
        vx = 1
        vy = 1
        zikan=0
        game=True

    # # ---アイテムの出現---
    # if ball==True:
    #     kekka=random.randint(0,1)
    #     if kekka==0:
    #         sx=random.randint(0,160)
    #     if kekka==1:
    #         tx=random.randint(0,160)
    #     # else:
    #     #     kekka=100

    # # ---アイテムの落下---
    # if kekka==0:
    #     sy+=ss
    # if kekka==1:
    #     ty+=ts

    # #　---アイテムの当たり判定＆効果---
    # if kekka==0:
    #     if ((pad_x <= sx and sx <= pad_x + pad_w) and(pad_y - 3 <= sy and sy <= pad_y)):
    #         pad_s +=1
    #         kekka=100
    # if kekka==1:
    #     if ((pad_x <= tx and tx <= pad_x + pad_w) and(pad_y - 3 <= ty and ty <= pad_y)):
    #         pad_w +=1
    #         kekka=100
    # if sy<H or ty<H:
    #     kekka=100

def draw():
    pyxel.cls(0)
    global zikan

    # パドル
    pyxel.rect(pad_x, pad_y, pad_w, pad_h, 7)

    # ボール
    pyxel.rect(ball_x, ball_y, 3, 3, 10)

    #スコア
    start=time.perf_counter()

    while True:
        zikan=int(time.perf_counter()-start)
        pyxel.text(5,5,str(zikan),7)
        if game==True:
            break


    # #アイテム
    # if kekka==0:
    #     pyxel.rect(sx,sy,5,5,6)
    # elif kekka==1:
    #     pyxel.rect(tx,ty,5,5,8)

    # #デバック
    # pyxel.text(5,5,str(kekka),6)
    # pyxel.text(5,10,str(ball),6)




pyxel.init(W, H, title="PONG Sample")
pyxel.run(update, draw)