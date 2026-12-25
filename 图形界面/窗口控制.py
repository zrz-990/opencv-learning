#创建和关闭窗口
#cv2.namedwindow(winname[,flage])
import cv2
import numpy as np


img_path = r"D:\image_xiangmu\image\1.png"
img = np.zeros((240,320),np.uint8)
img[70:170,110:210] = 255
img1 = cv2.imread(img_path,cv2.IMREAD_COLOR)
if img1 is None:
    raise SystemExit(1)
cv2.namedWindow("img",cv2.WINDOW_NORMAL)#创建普通窗口
cv2.imshow("img",img)#在窗口中显示图像
cv2.waitKey(0)
cv2.destroyAllWindows()

#给cv2.namewindow()使用的6个常量
#cv2.namewindow("窗口名"，窗口属性)
#cv2.imshow("窗口名"，img)

#1第一个cv2.WINDOW_NORMAL用户可以调整窗口大小，无限制
cv2.namedWindow("img2",cv2.WINDOW_NORMAL)
cv2.resizeWindow("img2",600,600)#把窗口设置为600*600
cv2.imshow("img2",img1)

#cv2.WINDOW_AUTOSIZE：窗口大小由显示图像决定
cv2.namedWindow("img3",cv2.WINDOW_AUTOSIZE)
cv2.imshow("img3",img1)

#cv2.WINDOW_FULLSCREEN#图像全屏显示
cv2.namedWindow("img4",cv2.WINDOW_FULLSCREEN)
cv2.imshow("img4",img1)

#cv2.WINDOW_GUI_EXPANDED#窗口显示状态栏，工具栏
cv2.namedWindow("img5",cv2.WINDOW_GUI_EXPANDED)
cv2.imshow("img5",img1)


#cv2.WINDOW_FREERATIO尽可能的显示图片（无比例限制）
cv2.namedWindow("img6",cv2.WINDOW_FREERATIO)
cv2.imshow("img6",img1)

#cv2.WINDOW_KEEPRATIO#窗口由图像的比例决定
cv2.namedWindow("img7",cv2.WINDOW_KEEPRATIO)
cv2.imshow("img7",img1)
cv2.waitKey(0)
cv2.destroyAllWindows()
