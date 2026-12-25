#cv2.createTrackbar(trackbarname#跟踪栏名称,wname#图像窗口名称,
# value#滑块的初始位置,count#跟踪栏的最大值最小值为0,onChange#调用的回掉函数,userdata#可选数据)#创建跟踪栏的格式
#cv2.getTrackkbarpos(trackbarname,wname)
import numpy as np
import cv2

img = np.zeros((120,400,3), np.uint8)
def doChange(x):
    b = cv2.getTrackbarPos("B","trackbar")#
    g = cv2.getTrackbarPos("G","trackbar")
    r = cv2.getTrackbarPos("R","trackbar")
    img[:] = [b,g,r]#更改图像
cv2.namedWindow("trackbar")
cv2.createTrackbar("B","trackbar",0,255,doChange)#创建跟踪栏
cv2.createTrackbar("G","trackbar",0,255,doChange)
cv2.createTrackbar("R","trackbar",0,255,doChange)
while(True):
    cv2.imshow("trackbar",img)
    k = cv2.waitKey(1) & 0xFF
    if k == 27:
        break
    if cv2.getWindowProperty("trackbar", cv2.WND_PROP_VISIBLE) < 1:
        break

cv2.destroyAllWindows()