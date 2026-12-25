#创造像素大小为200*320的图像，在其中绘制嵌套的矩阵，矩阵之间及最外面的矩阵与图像边缘的间距像素为10
import cv2
import numpy as np

img = np.zeros((200,320,3),dtype=np.uint8)+255
cv2.namedWindow("img",cv2.WINDOW_NORMAL)#无限制调整窗口
x = 1
while(x == 1):
    cv2.rectangle(img,())
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()