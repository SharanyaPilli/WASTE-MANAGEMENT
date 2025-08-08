import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    img = cv2.resize(frame, (640, 480))
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Show HSV-converted frame
    cv2.imshow("white Frame", rgb)

    lo_gr = np.array([35, 40, 40])
    up_gr = np.array([85, 255, 255])
    rg = cv2.inRange(rgb, lo_gr, up_gr)

    org = cv2.bitwise_and(img, img, mask=rg)
    cv2.imshow("masked", org)

    # Exit loop when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()





#img=cv2.imread("D:\\WASTE-MANAGEMENT\\DATASET\\nature.jpg")
#cv2.imshow("Image",img)
#gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#cv2.imshow("Gray Image",gray)
#blur=cv2.GaussianBlur(gray,(7,7),0)
#cv2.imshow("Blur",blur)
#rgb=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
#cv2.imshow("Original",rgb)
#cv2.imwrite("gray.jpg",gray)

#lo_gr=np.array([35,40,40])
#up_gr=np.array([85,255,255])

#rg=cv2.inRange(rgb,lo_gr,up_gr)

#org=cv2.bitwise_and(img,img,mask=rg)
#cv2.imshow("masked",org)

#cv2.waitKey(0)
#cv2.destroyAllWindow()