#images ke liye tha grayscle and  color ful o,1

# import cv2
# img = cv2.imread('download.jpg',-1)

# print(img)

# cv2.imshow('image',img)
# k = cv2.waitKey(0)

# if k == 27:
#   cv2.destroyAllWindows()
# elif k == ord('s'):

#  cv2.imwrite('download_copy.jpg',img)
#  cv2.destroyAllWindows()


#how to read ,write,show vidoes from camera

# import cv2
# cap = cv2.VideoCapture(0);#we camera 0,1, so at all

# while(True):
#     ret,frame = cap.read()

#     cv2.imshow('frame',frame)

#     if cv2.waitKey(1) & 0xff == ord('q'):
#         break
# cap.release()
# cv2.destroyAllWindows()

 

#grayscale

# import cv2
# cap = cv2.VideoCapture(0);#we camera 0,1, so at all
# print(cap.isOpened())
# while(cap.isOpened)():
#     ret,frame = cap.read()
    
#     print(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#     print(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

#     gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#     cv2.imshow('frame',gray)

#     if cv2.waitKey(1) & 0xff == ord('q'):
#         break
# cap.release()
# cv2.destroyAllWindows()

##colouring and video avi output

