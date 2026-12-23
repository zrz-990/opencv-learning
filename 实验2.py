#创建图像掩码
import cv2
import numpy as np

img1_path = r"D:\image_xiangmu\image\lena.png"
img1 = cv2.imread(img1_path,cv2.IMREAD_COLOR)
#先创建一个黑白掩码有一个白色的矩阵
w,r = img1.shape[:2]
mask = np.zeros((w,r),np.uint8)
y1,y2,x1,x2 = 290,350,290,430
roi = mask[y1:y2,x1:x2]=255
cv2.imshow("mask",mask)

#然后创建掩码图像
#分清两个易混点
# 1. 两个数组按位与
#cv2.bitwise_and(imgA, imgB)
# 2. 加一个掩模，只保留 mask 非 0 的像素
#cv2.bitwise_and(imgA, imgB, mask=mask)
#img1 & img1 结果还是 img1（x & x = x）；再用 mask 一筛，就得到“只保留 mask 白色区域里的原图，其余地方变黑”。
img3 = cv2.bitwise_and(img1,img1,mask=mask)#这里我不明白，他不应该是mask和img1与吗为什么是img1与img1与，现在知道了👆

cv2.imshow("img1",img1)
cv2.imshow("img3",img3)
cv2.waitKey(0)
cv2.destroyAllWindows()



