#抓捕摄像头
import cv2
vc = cv2.VideoCapture(0)#默认摄像头为数据来源
fps = 30
size = (
    int(vc.get(cv2.CAP_PROP_FRAME_WIDTH)),
    int(vc.get(cv2.CAP_PROP_FRAME_HEIGHT))
)
vw = cv2.VideoWriter("../image/vc/cv3.avi",  #读取视频
                     cv2.VideoWriter_fourcc("X","V","I","D"),
                     fps, size)
success, frame = vc.read()
while success:
    vw.write(frame)
    cv2.imshow("帧率", frame)#写入文件
    #如果没有传递参数那就会导致无限等待键盘输入不会连续录制#1 表示等待 1 毫秒；
    # #没有按键就返回 -1，程序继续往下执行；想接近 30fps 的显示速度，也可以用 33 左右（约 30fps）
    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break
    success, frame = vc.read()
vc.release()#关闭播放器
vw.release()#关闭写入器
cv2.destroyAllWindows()