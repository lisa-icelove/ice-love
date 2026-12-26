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

# --- ゲーミングボール ---
iro=8
colors=[8,9,10,11,3,5,12,2]
iroban=0

score=0

# --- 時間経過でアイテム ---
zikan=0
item_x=80
item_y=0
item=[{"item_x":80,"item_y":0},{"item_x":80,"item_y":0}]

score_start=time.perf_counter()
item_start=time.perf_counter()

def update():
    global pad_x, ball_x, ball_y, vx, vy ,pad_w,iro,iroban,zikan,score_start,item_start,end,item_x,item_y,score

    # --- パドルの操作 ---
    if pyxel.btn(pyxel.KEY_LEFT):
        pad_x -= pad_s
    if pyxel.btn(pyxel.KEY_RIGHT):
        pad_x += pad_s

    # --- ボールの移動 ---
    ball_x += vx
    ball_y += vy

    # --- アイテムの移動 ---
    if zikan==1:
        item[0]["item_y"]+=1
        if item[0]["item_y"]>H:
            zikan-=1
            item[0]["item_y"]=0
    if zikan==2:
        item[0]["item_y"]+=1
        item[1]["item_y"]+=1
        if item[0]["item_y"]>H:
            zikan-=1
            item[0]["item_y"]=item[1]["item_y"]
            item[1]["item_y"]=0

    # --- 壁との反射 ---
    if ball_x < 0 or ball_x > W - 3:
        vx = -vx
    if ball_y < 0:
        vy = -vy

    # --- ゲーミングボール ---
    iro=colors[iroban]
    if iroban>=7:
        iroban=0
    else:
        iroban+=1

    # --- パドルとの当たり判定 ---    
    if ((pad_x <= ball_x and ball_x <= pad_x + pad_w) and
        (pad_y - 3 <= ball_y and ball_y <= pad_y)):
        vy+=0.1
        vx+=0.1
        vy = -vy

    # --- アイテムとの当たり判定 ---

    # --- 下に落ちたらリセット ---
    if ball_y > H:
        # 初期位置にもどす
        ball_x = 80
        ball_y = 60
        vx = 1
        vy = 1

    # --- 時間測定 ---
    end=time.perf_counter()
    score=int(end-score_start/5)
    if end-item_start>=3:
        zikan+=1
        item_start=time.perf_counter()


def draw():
    pyxel.cls(0)
    global score,zikan

    # パドル
    pyxel.rect(pad_x, pad_y, pad_w, pad_h, 7)

    # ボール
    pyxel.rect(ball_x, ball_y, 3, 3, iro)

    pyxel.text(5,5,"Score:"+str(score),7)

    #アイテム
    if zikan==1:
        pyxel.rect(item[0]["item_x"], item[0]["item_y"], 5, 5,15)
    elif zikan==2:
        pyxel.rect(item[0]["item_x"], item[0]["item_y"], 5, 5,15)
        pyxel.rect(item[1]["item_x"], item[1]["item_y"], 5, 5,15)

    # #デバック
    # pyxel.text(5,5,str(kekka),6)
    # pyxel.text(5,10,str(ball),6)
    pyxel.text(5,100,str(end-score_start),6)




pyxel.init(W, H, title="PONG Sample")
pyxel.run(update, draw)