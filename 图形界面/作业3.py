#制作靶心
import numpy as np
import cv2

img = np.zeros((200, 320, 3), np.uint8) + 255

cx, cy = 160, 100
font = cv2.FONT_HERSHEY_SIMPLEX

# 靶心
cv2.circle(img, (cx, cy), 10, (0, 0, 0), -1)

# 两个圆环
for r in (40, 80):
    cv2.circle(img, (cx, cy), r, (0, 0, 0), 20)

# 十字线：红色，居中
cv2.line(img, (cx, 10), (cx, 190), (0, 0, 255), 1)
cv2.line(img, (10, cy), (310, cy), (0, 0, 255), 1)

# 标注环数
cv2.putText(img, "10", (150, 108), font, 0.6, (0, 255, 0), 2, cv2.LINE_AA)
cv2.putText(img, "9",  (192, 106), font, 0.6, (0, 255, 0), 2, cv2.LINE_AA)
cv2.putText(img, "8",  (232, 106), font, 0.6, (0, 255, 0), 2, cv2.LINE_AA)

cv2.imshow("img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()