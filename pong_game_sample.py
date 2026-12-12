import pyxel
import random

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
iro=8
colors=[8,9,10,11,3,5,12,2]
x=0
count=0
# zikan=0
# game=False

def update():
    global pad_x, ball_x, ball_y, vx, vy ,pad_w,count,iro,x#,zikan,game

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
    iro=colors[x]
    if x>=7:
        x=0
    else:
        x+=1

    # --- パドルとの当たり判定 ---    
    if ((pad_x <= ball_x and ball_x <= pad_x + pad_w) and
        (pad_y - 3 <= ball_y and ball_y <= pad_y)):
        vy+=0.1
        vx+=0.1
        vy = -vy
        count+=1

    # --- 下に落ちたらリセット ---
    if ball_y > H:
        # 初期位置にもどす
        ball_x = 80
        ball_y = 60
        vx = 1
        vy = 1
        # zikan=0
        # game=True

def draw():
    pyxel.cls(0)
    global count#,zikan

    # パドル
    pyxel.rect(pad_x, pad_y, pad_w, pad_h, 7)

    # ボール
    pyxel.rect(ball_x, ball_y, 3, 3, iro)

    #スコア
    # start=time.perf_counter()

    # while True:
    #     zikan=int(time.perf_counter()-start)
    #     pyxel.text(5,5,str(zikan),7)
    #     if game==True:
    #         break
    pyxel.text(5,5,"Score:"+str(count),7)

    # #デバック
    # pyxel.text(5,5,str(kekka),6)
    # pyxel.text(5,10,str(ball),6)




pyxel.init(W, H, title="PONG Sample")
pyxel.run(update, draw)