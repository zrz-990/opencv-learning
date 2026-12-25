#实验目的：掌握在窗口中响应鼠标事件和绘制图形的基本方法
#创建一个图像，在图像中单击鼠标左键时绘制鼠标指针所在的电荷坐标，单击鼠标右键时使用前面单击鼠标左键所取的点绘制多边形
import cv2
import numpy as np

img = np.zeros((512,512,3),np.uint8)
font = cv2.FONT_HERSHEY_PLAIN
xys = []
def draw(event,x,y,flag,param):
    global xys#如果不加global的话就会被当成内部函数
    if event == cv2.EVENT_LBUTTONDOWN:
        xy = "(%d,%d)" %(x,y)#显示（x，y）的在鼠标中的位置
        cv2.putText(img,xy,(x,y),font,2,(0,255,0),1,cv2.LINE_AA)#绘制（x,y）的坐标
        xys.append([x,y])#将x，y加入到列表中
        cv2.circle(img,(x,y),5,(0,0,255),-1)#使用刚刚点击的x，y的坐标画圆
    elif event == cv2.EVENT_RBUTTONUP:#点击右键
        pts = np.array(xys,np.int32)#根据刚刚的列表来创建顶点
        cv2.polylines(img,[pts],True,(255,0,0),2)#画多边形，蓝色边框
        xys = []#重置列表
    cv2.imshow("drawing",img)#画图
cv2.namedWindow("drawing")#为图像窗口命名
cv2.setMouseCallback("drawing",draw)#为窗口绑定调回函数
cv2.imshow("drawing",img)
cv2.waitKey(0)
cv2.destroyAllWindows()