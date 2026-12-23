import os
import cv2
import matplotlib.pyplot as plt
import numpy as np

img_path = "D:/image_xiangmu/image/1.png"
# img = cv2.imread(img_path)
# print(type(img))
# print(img)
# print(img.shape)
# print(img.dtype)
# print(img.size)
#
# #默认原封不动的读入
# img = cv2.imread(img_path,cv2.IMREAD_UNCHANGED)
# plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
# print(img.shape)
# plt.axis('off')
# plt.show()
#
# #以灰度图单通道读入
# #img = cv2.imread(img_path,cv2.IMREAD_GRAYSCALE)#以灰度图单通道读入
# img = cv2.imread(img_path,cv2.IMREAD_REDUCED_GRAYSCALE_2)#像素减少为1/2
# plt.imshow(img,cmap='gray')
# plt.axis('off')
# plt.show()
# print(img.shape)
#
# #img = cv2.imread(img_path, cv2.IMREAD_COLOR)#将图像转换为3通道BGR图像
# img = cv2.imread(img_path,cv2.IMREAD_REDUCED_COLOR_8)
# plt.imshow(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))#opencv默认读图像为BGR
# plt.axis("off")
# print(img.shape)
# plt.show()
#
# img = cv2.imread(img_path, cv2.IMREAD_COLOR)
# plt.imshow(img)#matplolit默认读图像为RGB
# plt.axis("off")
# print(img.shape)
# plt.show()
#
# img = cv2.imread(img_path, cv2.IMREAD_ANYDEPTH)#以任何可能的颜色读取图片
# plt.imshow(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
# plt.axis("off")
# print(img.shape)
# plt.show()

#写图像
img = np.zeros((50,50),dtype=np.uint8)
cv2.imwrite("image/vc/2.png", img)
#显示图像
img = cv2.imread(img_path,cv2.IMREAD_COLOR)
cv2.imshow("img",img)
KEY = 0
while KEY != 1:
    rv = cv2.waitKeyEx(0)
cv2.destroyWindows()

