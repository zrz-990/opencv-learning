#加法运算
import numpy as np
import cv2

img_path_1 = "D:/image_xiangmu/image/1.png"
img_path_2 = "D:/image_xiangmu/image/3.png"
img1 = cv2.imread(img_path_1,cv2.IMREAD_REDUCED_COLOR_2)
img2 = cv2.imread(img_path_2,cv2.IMREAD_REDUCED_COLOR_2)
# #两个数组形状一致（或能广播成一致）；才能加
# # 这里高度和宽度都不同，#所以报 operands could not be broadcast together。
#
#
# #应该先一致
h,w = img1.shape[:2]
img2 = cv2.resize(img2,(w,h))
# #numpy加法当超出255时会回绕（250+10=4）
# img3 = img1+img2
# #opencv加法时会饱和（250+10=255）
# img4 = cv2.add(img1,img3)
# cv2.imshow("img1",img1)
# cv2.imshow("img2",img2)
# cv2.imshow("img3",img3)
# cv2.imshow("img4",img4)
# cv2.waitKeyEx(0)

#加权加法运算

# img3 = cv2.addWeighted(img1,0.8,img2,0.2,0)
# cv2.imshow("img1",img1)
# cv2.imshow("img2",img2)
# cv2.imshow("img3",img3)
# cv2.waitKey(0)

#位运算
img3 = cv2.bitwise_and(img1,img2,mask=None)#与运算
img4 = cv2.bitwise_or(img1,img2,mask=None)#或运算
img5 = cv2.bitwise_not(img1)#按位取反
img6 = cv2.bitwise_xor(img1,img2)#按位异或

cv2.imshow("img1",img1)#
cv2.imshow("img2",img2)
cv2.imshow("and",img3)
cv2.imshow("or",img4)
cv2.imshow("not",img5)
cv2.imshow("xor",img6)
cv2.waitKey(0)