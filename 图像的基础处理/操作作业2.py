#选择一幅彩色的图像完成
#1.将图片转换为灰度图
#2.将图像的尺寸缩小为1/2
#3.在图像中间生成一个80*80的黑色正方形
#4.分别显示R G B
#5.用numpy数组创建掩码，在图像中心取出大小为80*120的图像

import cv2
import numpy as np

path_img = r"D:\image_xiangmu\image\1.png"
img = cv2.imread(path_img,cv2.IMREAD_COLOR)
if img is None:
    print("未读到",path_img)
    raise SystemExit
print("输出原图",img.shape)
cv2.imshow("img",img)
#
# #转为灰度图
# gary = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
# print("转为灰度图",gary.shape)
# cv2.imshow("gary",gary)
#
# #将尺寸缩小1/2
# h,w = gary.shape[:2]
# small = cv2.resize(gary,(int(w/2),int(h/2)))
# cv2.imshow("gary_1",small)
#
# #分别显示BGR通道图片
# b = img[:,:,0]
# cv2.imshow("b",b)
# g = img[:,:,1]
# cv2.imshow("g",g)
# r = img[:,:,2]
# cv2.imshow("r",r)


#使用numpy来创建掩体，在图像中心取出80*120的图像
w,r = img.shape[:2]#先提取原图像的高于宽
img2 = np.zeros((w,r),np.uint8)#根据高与宽创建一个黑色图片
y1,y2,x1,x2 = [59,179,40,120]#提取范围
img2[y1:y2,x1:x2] = 255#将这个范围定位白色
img3 = cv2.bitwise_and(img,img,mask = img2)#让原图与原图与，再用 mask 一筛，就得到“只保留 mask 白色区域里的原图，其余地方变黑
cv2.imshow("img3",img3)
cv2.waitKey(0)
cv2.destroyAllWindows()





