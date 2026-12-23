import cv2
import os

from pygments.styles import vs

# #视频处理步骤：
# #先创建VideoCapture对象（使用数据对象或者摄像头来作为数据来源）
vc_path = r"D:\image_xiangmu\image\vc\vc1.mp4"#视频的地址
vc = cv2.VideoCapture(vc_path)#创建VideoCapture对象
if not vc.isOpened():
    print("无视频",vc_path)
    raise SystemExit(1)

fps = vc.get(cv2.CAP_PROP_FPS)#读取视频帧率
size = (
    int(vc.get(cv2.CAP_PROP_FRAME_WIDTH)),
    int(vc.get(cv2.CAP_PROP_FRAME_HEIGHT)),
)#读取视频大小（高和款）#size要转成int行#vc.get默认返回float

# print("帧数",fps)
# print("大小",size)
# success, frame = vc.read()#读取第一帧
# while success:
#     cv2.imshow("frame",frame)#在窗口展示
#     success, frame = vc.read()#读取下一帧
#     key = cv2.waitKey(25)
#     if key == 27:
#         break
# vc.release()#关闭视频

# '''将视频写入文件'''
# VW = cv2.VideoWriter("cv2.avi",#视频保存文件名#要求（int高int宽）
#
#                      cv2.VideoWriter_fourcc("X","V","I","D"),#解码格式
#
#                      fps, size)#帧数率和大小
#
# success,frame = vc.read()
# while success:
#     VW.write(frame)
#     success, frame = vc.read()
# vc.release()



