import pyxel
import time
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
pad_iro=7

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
hantei1=False
hantei2=False
syurui=0
keika=0

score_start=time.perf_counter()
item_start=time.perf_counter()

def update():
    global pad_x, ball_x, ball_y, vx, vy ,pad_w,iro,iroban,zikan,score_start,item_start,end,item_x,item_y,score,hantei1,hantei2,syurui,syurui1_end,keika,syurui1_start,pad_iro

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
        item[0]["item_y"]+=2
        if item[0]["item_y"]>H:
            zikan-=1
            item[0]["item_y"]=0
    if zikan==2:
        item[0]["item_y"]+=2
        item[1]["item_y"]+=2
        if item[0]["item_y"]>H:
            zikan-=1
            item[0]["item_y"]=item[1]["item_y"]
            item[1]["item_y"]=0
            item[0]["item_x"]=item[1]["item_x"]
            item[1]["item_x"]=0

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
    if ((pad_x <= item[0]["item_x"] and item[0]["item_x"] <= pad_x + pad_w) and
        (pad_y - 3 <= item[0]["item_y"] and item[0]["item_y"] <= pad_y)) and zikan==1:
        zikan-=1
        syurui=True
    if ((pad_x <= item[0]["item_x"] and item[0]["item_x"] <= pad_x + pad_w) and
        (pad_y - 3 <= item[0]["item_y"] and item[0]["item_y"] <= pad_y)) and zikan==2:
        zikan-=1
        syurui=True
        item[0]["item_y"]=item[1]["item_y"]
        item[0]["item_x"]=item[1]["item_x"]
        item[1]["item_x"],item[1]["item_y"]=0,0
    if ((pad_x <= item[1]["item_x"] and item[1]["item_x"] <= pad_x + pad_w) and
        (pad_y - 3 <= item[1]["item_y"] and item[1]["item_y"] <= pad_y)) and zikan==2:
        zikan-=1
        syurui=2
        item[1]["item_x"],item[1]["item_y"]=0,0

    # --- 下に落ちたらリセット ---
    if ball_y > H:
        # 初期位置にもどす
        ball_x = 80
        ball_y = 60
        vx = 1
        vy = 1
        score=0
        zikan=0
        item_start=time.perf_counter()
        score_start=time.perf_counter()
        keika=0
        pad_w=20
        

    # --- 時間測定 ---
    end=time.perf_counter()
    score=int((end-score_start)/2)
    if end-item_start>=6:
        zikan+=1
        item_start=time.perf_counter()
        item[0]["item_x"]=random.randint(0,W)
        item[0]["item_y"]=0

    # --- アイテムの種類 ---
    if syurui==True:
        if hantei1 == False:
            syurui1_start=time.perf_counter()
            hantei1=True

        pad_w=40
        pad_iro=iro
        syurui1_end=time.perf_counter()
        keika=syurui1_end-syurui1_start
        if keika>=5:
            pad_w=20
            syurui=0
            keika=0
            hantei1=False
            syurui=False
            pad_iro=7
        if syurui==2:
            if keika>=7:
                pad_w=20
                syurui=0
                keika=0
                hantei1=False
                syurui=False
                pad_iro=7

def draw():
    pyxel.cls(0)
    global score,zikan,keika

    # パドル
    pyxel.rect(pad_x, pad_y, pad_w, pad_h, pad_iro)

    # ボール
    pyxel.rect(ball_x, ball_y, 3, 3, iro)

    pyxel.text(5,5,"Score:"+str(score),7)

    #アイテム
    if zikan==1:
        pyxel.rect(item[0]["item_x"], item[0]["item_y"], 5, 5,14)
    elif zikan==2:
        pyxel.rect(item[0]["item_x"], item[0]["item_y"], 5, 5,14)
        pyxel.rect(item[1]["item_x"], item[1]["item_y"], 5, 5,14)




pyxel.init(W, H, title="PONG Game")
pyxel.run(update, draw)