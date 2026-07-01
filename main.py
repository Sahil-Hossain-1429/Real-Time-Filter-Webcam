import cv2, numpy

defaultCamera = 0
cap = cv2.VideoCapture(defaultCamera)

if not cap.isOpened():
    print("Error: Could not open video capture device.")
    print("Make sure your webcam is connected and not in use by another application.")
    exit()

print("Webcam opened successfully!")
print("Press 'q' to quit the application")

while True:
    # Read a frame from the webcam
    returnStatus, frame = cap.read()

    # Checking if frame was read successfully
    if not returnStatus:
        print("Error: Failed to read frame from webcam")
        break

    # Display each frame in a window
    cv2.imshow("Webcam Feed", frame)

    # Implement an exit condition using cv2.waitKey
    # cv2.waitKey(1) waits for 1 millisecond for a key press
    # If 'q' is pressed (ord'q'), break the loop
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'): # ord is a built in function , it returns numeric code for a character
        print("Exiting...")
        break
    # waitKey() checks for keyboard input.
    # Some systems return extra bits along with the actual key code.
    # '& 0xFF' keeps only the last 8 bits (the real ASCII key value),
    # so key comparisons like ord('q') work consistently.

key = cv2.waitKey(1) & 0xFF

# Release the video capture object and destroy all windos on exit
cap.release()
cv2.destroyAllWindows()

print("Application closed successfully.")

