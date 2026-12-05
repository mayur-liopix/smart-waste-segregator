import cv2
cap = cv2.VideoCapture(0)          # try 1 or 2 if 0 is the wrong camera
while True:
    ok, frame = cap.read()
    if not ok:
        print("Camera failed"); break
    cv2.imshow("tray", frame)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        cv2.imwrite("sample.jpg", frame)
    if key == ord("q"):
        break
cap.release()
cv2.destroyAllWindows() 