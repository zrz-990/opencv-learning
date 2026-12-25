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


