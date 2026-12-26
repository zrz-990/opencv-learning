#创建一幅图像摁住左键移动绘制图形，双击鼠标左键清除绘制的图形
import cv2
import numpy as np

img1 = np.zeros((512,512,3), np.uint8)+255#创建白色画布

x_last,y_last = -1,-1#初始是鼠标的位置在画外
drawing = False#用来表明左键是否正在被摁住

def mouseCallback(event, x, y, flags, param):
    global x_last,y_last,drawing
    if event == cv2.EVENT_LBUTTONDOWN:#摁下左键
        drawing = True
        x_last, y_last = x, y#记录上一次x，y的坐标用于画线
        cv2.circle(img1, (x, y), 5, (0,0,255), 0)#画一个园
    elif event == cv2.EVENT_MOUSEMOVE:#鼠标移动
        if drawing and (flags & cv2.EVENT_FLAG_LBUTTON):#如果画笔存在并且一直摁着左键
            cv2.line(img1, (x_last, y_last), (x,y), (0,0,255), 2)
            x_last, y_last = x, y
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
    elif event == cv2.EVENT_LBUTTONDBLCLK:
        img1[:] = 255
        drawing = False
        x_last,y_last = -1,-1

cv2.namedWindow('image',cv2.WINDOW_NORMAL)
cv2.setMouseCallback('image',mouseCallback)
cv2.imshow('image',img1)
while True:
    cv2.imshow('image',img1)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break
    if cv2.getWindowProperty( 'image', cv2.WND_PROP_VISIBLE ) < 1:
        break
cv2.waitKey(0)
cv2.destroyAllWindows()

