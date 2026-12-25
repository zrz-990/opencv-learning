#绘制箭靶并标注环数
import numpy as np
import cv2

img = np.zeros((200,320,3),np.uint8)+255
cv2.namedWindow("img",cv2.WINDOW_NORMAL)
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.circle(img,(160,100),10,(0,0,0),-1)
r = 40
j = 0
while True:
    cv2.circle(img,(160,100),r,(0,0,0),20)
    if j == 3:
        break
    j += 3
    r += 40
cv2.line(img,(165,10),(165,310),(255,255,255),2)
cv2.line(img,(10,100),(310,100),(255,255,255),2)
cv2.putText(img,"10",(165,100),font,1,(0,255,0),1,cv2.LINE_AA)
cv2.putText(img,"9",(105,140),font,1,(0,255,0),1,cv2.LINE_AA)
cv2.putText(img,"8",(145,180),font,1,(0,255,0),1,cv2.LINE_AA)
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()