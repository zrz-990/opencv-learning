import cv2

img_path = "D:/image_xiangmu/image/1.png"
img = cv2.imread(img_path,cv2.IMREAD_REDUCED_COLOR_2)
cv2.imshow("1",img)
# b = img[:,:,0]
# g = img[:,:,1]
# r = img[:,:,2]
# cv2.imshow("0",b)
# cv2.imshow("1",g)
# cv2.imshow("2",r)
# cv2.waitKey(0)

#使用cv2.split()拆分
# b,g,r = cv2.split(img)
# cv2.imshow("0",b)
# cv2.imshow("1",g)
# cv2.imshow("2",r)
# cv2.waitKey(0)

#合并图像通道
b,g,r = cv2.split(img)
rgb = cv2.merge([r,g,b])
gbr = cv2.merge([g,b,r])

cv2.imshow("1",rgb)
cv2.imshow("2",gbr)
cv2.waitKey(0)
cv2.destroyAllWindows()

