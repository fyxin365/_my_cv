import cv2
import os
import argparse

class ImageInfo(object):
    def __init__(self,file_name,width,height):
        self.file_name = file_name
        self.width = width
        self.height = height
    def __str__(self):
        return(f"文件名称：{self.file_name},宽度：{self.width},高度：{self.height}")
def parse_arg():
    args = argparse.ArgumentParser(description="批量获取图片信息")
    args.add_argument("--folder",type=str,default=r"D:\test",help="获取文件地址")
    parse = args.parse_args()
    return parse

if __name__ == "__main__":
    args = parse_arg()
    path = args.folder
    endpart = (".png",".jpg")
    result = []
    path_list = []

    if not os.path.isdir(path):
        print("未找到文件夹位置")
        exit()

    for filename in os.listdir(path):
        name_part,end_part = os.path.splitext(filename)
        end_result = end_part.lower()

        if end_result not in endpart:
            continue

        full_path = os.path.join(path,filename)
        path_list.append(full_path)

        if not os.path.isfile(full_path):
            continue
        img = cv2.imread(full_path)

        if img is None:
            print(f"跳过损坏图片{full_path}")
            continue
        h,w = img.shape[:2]
        imgif = ImageInfo(filename,w,h)
        result.append(imgif)

    first_img = cv2.imread(path_list[0])
    cv2.imshow("first_img",first_img)
    cv2.waitKey(0)
    count = 1
    for item in result:
        with open("1.txt","a",encoding="utf-8") as f:
            f.write(str(count)+"."+str(item)+"\n")
        count+=1
        print(item)