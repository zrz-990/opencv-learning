#目的掌握跟踪栏的基本方法
#创建一个跟踪栏，将其值设置为0，1，2，3根据跟踪栏的值依次显示原图像，b通道图像，g图像通道，r通道图像
import numpy as np
import cv2

img_path = r"D:\image_xiangmu\image\1.png"
img = img1 = cv2.imread(img_path,cv2.IMREAD_COLOR)
def doChange(x):
    global img
    bgr = cv2.getTrackbarPos("BGR","showbgr")#用于返回跟踪栏的当地值
    if bgr == 0:
        img = img1
    else:
        img = img1[:,:,bgr-1]
cv2.namedWindow("showbgr",cv2.WINDOW_NORMAL)
cv2.createTrackbar("BGR","showbgr",0,3,doChange)#创建跟踪栏
while(True):
    cv2.imshow("showbgr",img)
    k = cv2.waitKey(1) & 0xFF
    if k == 27:
        break
    if cv2.getWindowProperty("showbgr", cv2.WND_PROP_VISIBLE) < 1:
        break
cv2.destroyAllWindows()