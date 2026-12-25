#使用cv2.line()函数绘制一个边长为200个像素的等边三角形
import numpy as np
import cv2

img = np.zeros((512,512,3),np.uint8)+255
cv2.imshow("img",img)
#使用cv2.polyline()函数创建
pst = np.array([[100,256],[256,256],[178,356]])
cv2.polylines(img,[pst],True,(0,255,0),5)

#使用cv2.line（）函数创建
cv2.line(img,(100,100),(300,100),(0,0,255),5,cv2.LINE_AA)
cv2.line(img,(100,100),(200,150),(0,255,0),5,cv2.LINE_AA)
cv2.line(img,(200,150),(300,100),(255,0,0),5,cv2.LINE_AA)
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
