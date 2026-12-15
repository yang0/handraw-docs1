import cv2 as cv
import numpy as np

W, H, N = 720, 660, 180
rng = np.random.default_rng(27)
palette = ['17368a','1958af','357dc1','102963','ac2123','ed462f','d69c39','f4cf66','388380']
colors = [tuple(bytes.fromhex(c)[::-1]) for c in palette]

def paper():
    img = np.full((H, W, 3), (9, 7, 8), np.uint8)
    for _ in range(10500):
        x, y = rng.uniform([0, 0], [W, H])
        a = rng.uniform(0, 2*np.pi)
        u = np.array([np.cos(a), np.sin(a)]) * rng.uniform(4, 10)
        v = np.array([-np.sin(a), np.cos(a)]) * rng.uniform(1, 3)
        p = (np.array([x,y]) + [-u-v, u-.6*v, .8*u+v, -.7*u+.8*v]).astype(np.int32)
        cv.fillConvexPoly(img, p, colors[rng.choice(9, p=[.20,.18,.10,.14,.11,.08,.08,.07,.04])], cv.LINE_AA)
    return img

bg, fur = paper(), paper()
out = cv.VideoWriter('hidden-dog.mp4', cv.VideoWriter_fourcc(*'mp4v'), 30, (W,H))
if not out.isOpened(): raise RuntimeError('当前 OpenCV 无可用 MP4 编码器')
try:
    for i in range(N):
        t = 2*np.pi*i/N
        gait = 5*t
        dx, dy = int(20*np.sin(t)), int(4*np.cos(2*gait))
        mask = np.zeros((H,W), np.uint8)
        def pt(x,y): return (round(x+dx), round(y+dy))
        def poly(points): cv.fillPoly(mask,[np.array([pt(x,y) for x,y in points],np.int32)],255)
        cv.ellipse(mask,pt(345,323),(101,42),-4,0,360,255,-1)
        poly([(392,315),(420,259),(437,239),(463,243),(473,257),(502,263),(497,279),(466,286),(438,339)])
        poly([(423,255),(426,228),(446,245)])
        wag = 10*np.sin(gait)
        poly([(262,304),(228,295),(196,271+wag),(179,250+wag),(185,275+wag),(217,310),(259,328)])
        for hip,phase in [(277,0),(296,np.pi),(397,np.pi),(413,0)]:
            s = np.sin(gait+phase); lift = max(0,np.cos(gait+phase))
            knee = hip+14*s-(12 if hip<330 else 0)
            foot = hip+34*s
            poly([(hip-9,339),(hip+10,339),(knee+7,379),(foot+4,414-15*lift),(foot+13,419-15*lift),(foot-5,419-15*lift),(knee-7,382)])
        # 两层各自平移一整张纹理，末帧到首帧也保持相同速度。
        frame = np.roll(bg, -round(W*i/N), axis=1)
        moving = np.roll(fur, round(W*i/N), axis=1)
        cv.copyTo(moving,mask,frame)
        out.write(frame)
finally:
    out.release()
