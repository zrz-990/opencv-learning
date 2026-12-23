#为人物打码
import cv2

img_path = f"D:\image_xiangmu\image\lena.png"
src1 = cv2.imread(img_path,cv2.IMREAD_COLOR)
# cv2.imshow("lena",src1)
# src1[290:350,290:430] = 0#前一个比例是上下#第二个比例是左右#起始行:结束行
# cv2.imshow("dama",src1)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#真正打马赛克是指吧这块区域先缩小再放大回去

y1,y2,x1,x2 = 290,350,290,430

roi = src1[y1:y2,x1:x2]#从src1中裁剪出来这个区域
#把roi区域缩小到（12，6）#cv2.INTER_AREA区域插值
small = cv2.resize(roi,(12,6),interpolation = cv2.INTER_AREA)
#把small区域再放大回去但是是差值
#最近邻插值，放大后每个像素会变成一个小方块，因此形成马赛克效果
mosaic = cv2.resize(small,(x2-x1,y2-y1),interpolation = cv2.INTER_NEAREST)
src1[y1:y2,x1:x2,:] = mosaic#写回原来的地方

cv2.imshow("mosaic",src1)
cv2.waitKey(0)
cv2.destroyAllWindows()