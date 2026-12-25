#响应鼠标回应鼠标
#def mouseCallback(event#调用时传递给函数的鼠标事件对象,x,y#x和y为触发鼠标事件时，鼠标指针在窗口中的坐标,flags#鼠标拖动或键盘摁键操作，参数可设置,param#为传递给回调函数的其他数据):
#def setMouseCallback(wname#窗口名称,mouseCallback#鼠标回调函数名称):
import numpy as np
import cv2

img = np.zeros((200,320,3),np.uint8)+255

def draw(event,x,y,flage,param):
    if event == cv2.EVENT_LBUTTONDOWN:#单击左建
        cv2.circle(img,(x,y),10,(255,0,0),-1)#画一个园
    elif event == cv2.EVENT_RBUTTONDBLCLK:#双击右建
        # cv2.EVENT_LBUTTONOWN#为摁下鼠标左键
        cv2.rectangle(img,(x,y),(x+20,y+20),(0,0,255),-1)
cv2.namedWindow("img")#为图像窗口命名
cv2.setMouseCallback("img",draw)#用于绑定鼠标回调函数
while(True):
    cv2.imshow("img",img)
    k = cv2.waitKey(1) & 0xFF
    if k == 27:
        break
cv2.destroyAllWindows()


