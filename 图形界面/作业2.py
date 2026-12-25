#创造像素大小为200*320的图像，在其中绘制嵌套的矩阵，矩阵之间及最外面的矩阵与图像边缘的间距像素为10
import cv2
import numpy as np

#从外向内扩展
img = np.zeros((200,320,3),dtype=np.uint8)+255
cv2.namedWindow("img",cv2.WINDOW_NORMAL)#无限制调整窗口
h,w = img.shape[:2]
x1,y1 = 10,10#起始在（10，10）
x2,y2 = w-10,h-10#终点在（190，310）
while True:#循环的往内收
    if x1<x2 and y1<y2:#如果没有超出画图范围
        cv2.rectangle(img,(x1,y1),(x2,y2),(255,0,0),1,cv2.LINE_AA)#画矩阵
        x1 += 10#起始的位置加10
        y1 += 10
        x2 -= 10#结束的位置减10
        y2 -= 10
    else:
        break
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

#从内向外扩展
h,w = img.shape[:2]
x1 = w//2 -70#起始为（90，90）
y1 = h//2 -10
x2 = w//2 +70#终点为（230，110）
y2 = h//2 +10
while True:
    cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 0), 1, cv2.LINE_AA)
    x1 -= 10
    y1 -= 10
    x2 += 10
    y2 += 10
    if x1 - 10 < 10 or y1 - 10 < 10 or x2 + 10 > w - 10 or y2 + 10 > h - 10:#起始地址小于（10，10），终点大于（230，110）就停止
        break
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()