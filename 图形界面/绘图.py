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

#绘制文本
#cv2.putText(img,text#要绘制的文本,org#文本左下角的位置,fontFace#字体类型,fontScale#字体大小,color[,thickness#线条粗细[,lineType#线条类型[,bottomLeftOrigin#文本方向默认为False,为True时文本镜像]]])
import numpy as np
import cv2
img = np.zeros((512,512,3), np.uint8)+255
font = cv2.FONT_HERSHEY_SIMPLEX#正常大小
cv2.putText(img,"python",(100,256),font,4,(255,0,0),2,cv2.LINE_AA)
cv2.putText(img,"python",(100,256),font,4,(0,255,0),2,cv2.LINE_AA,True)

from PIL import ImageFont, ImageDraw,Image
footpath = r"C:/Windows/Fonts/simsun.ttc"#指定字体
font1 = ImageFont.truetype(footpath, size=30)#设置字号
img_pil = Image.fromarray(img)#转换为pil格式
draw = ImageDraw.Draw(img_pil)#创建Draw对象
draw.text((50,50),"python",font=font1,fill=(255,0,0))#绘制文本
img = cv2.cvtColor(np.array(img_pil),cv2.COLOR_RGB2BGR)#转换为数组图像

#绘制箭头
#cv2.arrowedLine(img,pt1,pt2,color[,thickness[,lineType[,shift[,tipLength#为箭头相对于箭头长度的比例默认为0.1]]]])
cv2.arrowedLine(img,(50,50),(50,150),(0,0,255),2)
cv2.arrowedLine(img,(50,50),(300,50),(0,255,0),2)
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()