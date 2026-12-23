#1.创建一副大小为240*320的图像，图像中心是一个100*100的红色方框，周围是黑色的
#1.先创建一个大小为240*320的图像
import os

import cv2
import numpy as np

img1 = np.zeros((240,320,3),dtype=np.uint8)
cv2.imshow("img1",img1)

#在图像中心创建一个红色方框
img1[70:170,110:210] =(0,0,255)
cv2.imshow("img1",img1)
cv2.waitKey(0)
cv2.destroyAllWindows()