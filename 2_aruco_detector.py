import cv2
import numpy as np

# Verifica versión
print("Versión OpenCV:", cv2.__version__)

# Diccionario y parámetros
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
parameters = cv2.aruco.DetectorParameters()

# Activar cámara
cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Detectar marcadores
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)
    corners, ids, _ = detector.detectMarkers(gray)

    # Dibujar marcadores
    if ids is not None:
        frame = cv2.aruco.drawDetectedMarkers(frame, corners, ids)
        print("IDs detectados:", ids.flatten())

    cv2.imshow('Detección ArUco', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

