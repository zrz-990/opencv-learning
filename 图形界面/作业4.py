#绘制一个像素大小为100*240的圆角i矩阵，圆角像素半径为20
import cv2
import numpy as np

#做一个512*512的白色画布
img = np.zeros((512,512,3),dtype=np.uint8)+255
cv2.namedWindow('img',cv2.WINDOW_NORMAL)

# 尺寸：宽 240，高 100，圆角半径 20
w, h, r = 240, 100, 20

# 居中放置
x0 = (512 - w) // 2
y0 = (512 - h) // 2
x1 = x0 + w
y1 = y0 + h
color = (0,0,0)
thickness = 1
##绘制椭圆
cv2.ellipse(img, (x0 + r, y0 + r), (r, r), 0, 180, 270,(0,0,0), 1, cv2.LINE_AA)   # 左上
cv2.ellipse(img, (x1 - r, y0 + r), (r, r), 0, 270, 360,(0,0,0), 1, cv2.LINE_AA)   # 右上
cv2.ellipse(img, (x1 - r, y1 - r), (r, r), 0, 0, 90,(0,0,0), 1, cv2.LINE_AA)   # 右下
cv2.ellipse(img, (x0 + r, y1 - r), (r, r), 0, 90, 180,(0,0,0), 1, cv2.LINE_AA)   # 左下
cv2.line(img, (x0 + r, y0), (x1 - r, y0), color, thickness)  # 上边
cv2.line(img, (x1, y0 + r), (x1, y1 - r), color, thickness)  # 右边
cv2.line(img, (x1 - r, y1), (x0 + r, y1), color, thickness)  # 下边
cv2.line(img, (x0, y1 - r), (x0, y0 + r), color, thickness)  # 左边
cv2.imshow('img',img)
cv2.waitKey(0)
cv2.destroyAllWindows()

