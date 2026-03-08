
import cv2
import time
import mediapipe as mp
import handtrackingmodule as htm
pTime = 0
cap = cv2.VideoCapture(0)
detector = htm.handDetector()

while True:
        success, img = cap.read()

        if not success:
            print("Failed to capture frame")
            break

        img = detector.findHands(img)
        lmlist = detector.findPosition(img)

        if len(lmlist) != 0:
            print(lmlist[4])  # thumb tip

        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime

        cv2.putText(img, str(int(fps)), (10, 70),
                    cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 255), 3)

        cv2.imshow("Image", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break