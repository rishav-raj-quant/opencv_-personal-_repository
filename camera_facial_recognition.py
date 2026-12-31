#!/usr/bin/env python3
"""Webcam face-detection demo using an OpenCV Haar cascade."""

import cv2


class CameraFaceDetection:
    """Read webcam frames and draw boxes around detected face regions."""

    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        self.frame_count = 0
        self.total_faces_detected = 0

    def detect_faces(self, frame):
        """Return face boxes and the grayscale frame."""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
        )
        return faces, gray

    def run_camera_stream(self):
        """Open the default camera and display detected face regions."""
        capture = cv2.VideoCapture(0)
        if not capture.isOpened():
            print("Could not open the camera. Check the device connection.")
            return False

        print("Camera opened. Press q to quit or s to save a frame.")
        try:
            while True:
                ok, frame = capture.read()
                if not ok:
                    print("Could not read a frame from the camera.")
                    break

                self.frame_count += 1
                faces, _ = self.detect_faces(frame)
                self.total_faces_detected += len(faces)

                for x, y, width, height in faces:
                    cv2.rectangle(
                        frame,
                        (x, y),
                        (x + width, y + height),
                        (0, 255, 0),
                        2,
                    )
                    cv2.putText(
                        frame,
                        "Face detected",
                        (x, max(y - 10, 0)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        (0, 255, 0),
                        2,
                    )

                info = (
                    f"Frames: {self.frame_count} | "
                    f"Faces in frame: {len(faces)}"
                )
                cv2.putText(
                    frame,
                    info,
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 255),
                    2,
                )
                cv2.imshow("OpenCV Face Detection", frame)

                key = cv2.waitKey(1) & 0xFF
                if key == ord("q"):
                    break
                if key == ord("s"):
                    filename = f"capture_{self.frame_count}.jpg"
                    cv2.imwrite(filename, frame)
                    print(f"Saved {filename}")
        finally:
            capture.release()
            cv2.destroyAllWindows()

        print(f"Frames processed: {self.frame_count}")
        print(f"Face detections across frames: {self.total_faces_detected}")
        return True


def main():
    detector = CameraFaceDetection()
    detector.run_camera_stream()


if __name__ == "__main__":
    main()
