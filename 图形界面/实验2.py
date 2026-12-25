#目的掌握跟踪栏的基本方法
#创建一个跟踪栏，将其值设置为0，1，2，3根据跟踪栏的值依次显示原图像，b通道图像，g图像通道，r通道图像
import numpy as np
import cv2

img_path = r"D:\image_xiangmu\image\1.png"
img = img1 = cv2.imread(img_path,cv2.IMREAD_COLOR)#写入原图像
def doChange(x):
    global img#使用外部
    bgr = cv2.getTrackbarPos("BGR","showbgr")#用于返回跟踪栏的当地值
    if bgr == 0:#如果bgr的值返回为0时
        img = img1#等于原图像
    else:
        img = img1[:,:,bgr-1]#否则显示通道0为原图，1为b，2为g，3为r对应三个0，1，2，BGR通道
cv2.namedWindow("showbgr",cv2.WINDOW_NORMAL)#创建窗口
cv2.createTrackbar("BGR","showbgr",0,3,doChange)#创建跟踪栏
while(True):
    cv2.imshow("showbgr",img)
    k = cv2.waitKey(1) & 0xFF
    if k == 27:#当为esc时就退出
        break
    if cv2.getWindowProperty("showbgr", cv2.WND_PROP_VISIBLE) < 1:#当窗口的数量小于1个的时候就退出
        break
cv2.destroyAllWindows()