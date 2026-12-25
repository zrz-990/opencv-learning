import cv2

import numpy as np
img = np.zeros((512,512,3), np.uint8)
#绘制直线
# #cv2.line(img,pt1#起点,pt2#终点，color[,thickness#线条粗细[, linetype[shife]#线条类型]])
cv2.line(img,(0,0),(512,512),(0,0,255),5,cv2.LINE_AA)
cv2.line(img,(256,0),(256,512),(0,255,0),5,cv2.LINE_AA)
cv2.line(img,(512,0),(0,512),(255,0,0),5,cv2.LINE_AA)
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
#绘制矩阵
#cv2.rectangle(img,pt1#起点,pt2#终点，color[,thickness#线条粗细[, linetype[shife]#线条类型]])
cv2.rectangle(img,(200,200),(400,400),(255,0,0),5,cv2.LINE_AA)
cv2.rectangle(img,(100,100),(300,300),(0,255,0),-1,cv2.LINE_AA)#-1表示填充
#绘制圆形
#cv2.(img,center#圆心,radius#半径,color[,thickness#线条粗细[, linetype[shife]#线条类型]])
cv2.circle(img,(256,256),80,(0,0,255),-1)
cv2.circle(img,(256,256),100,(0,255,0),5)
#绘制椭圆
#cv2.ellipse(img,center,axes#(A,B)其中A为长轴B为短轴长度,
# angle#旋转角度x轴与长轴的角度,staryAngle圆弧开始的角度,endAngle#圆弧结束的角度,colo[,thickness[,lineType[,shift]]])
cv2.ellipse(img,(256,256),(100,50),0,0,360,(0,0,255),-1)
cv2.ellipse(img,(256,256),(200,100),0,0,360,(0,255,0),5)
#绘制多边形
#cv2.polylines(img,pts#多边形的顶点坐标,isClosed#为True时填充封闭多边型False时连接各点
# ,color[,thickness[,linType[,shift]]])
#先创建顶点
pts = np.array([[100,100],[412,100],[100,412],[412,412]], np.int32)
cv2.polylines(img,[pts],True,(0,0,255),2)
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

