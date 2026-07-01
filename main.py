import cv2
import numpy as np


# ==========================
# Camera Setup Functions
# ==========================

def initialize_camera(camera_index=0):
    """Initialize webcam"""

    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        print("Error: Could not open video capture device.")
        print("Make sure your webcam is connected and not in use by another application.")
        exit()

    return cap


def print_controls():
    """Print application controls"""

    print("Webcam opened successfully!")
    print("Press 'q' to quit the application")

    print("\nFilter Controls:")
    print("  'g' - Toggle Grayscale filter")
    print("  'b' - Toggle Blur filter")
    print("  'e' - Toggle Edge Detection filter")
    print("  's' - Toggle Sepia filter")
    print("  'r' - Reset (no filters)")
    print("  'q' - Quit")
    print()


# ==========================
# Filter Functions
# ==========================

def apply_grayscale(frame):
    """Convert frame to grayscale"""
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def apply_blur(frame):
    """Apply Gaussian blur"""
    return cv2.GaussianBlur(frame, (15, 15), 0)


def apply_edge_detection(frame):
    """Apply Canny edge detection"""

    if len(frame.shape) == 3:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    else:
        gray = frame

    edges = cv2.Canny(gray, 100, 200)

    return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)


def apply_sepia(frame):
    """Apply sepia effect"""

    sepia_kernel = np.array([
        [0.272, 0.534, 0.131],
        [0.349, 0.686, 0.168],
        [0.393, 0.769, 0.189]
    ])

    sepia_frame = cv2.transform(frame, sepia_kernel)

    sepia_frame = np.clip(sepia_frame, 0, 255).astype(np.uint8)

    return sepia_frame


def apply_filters(frame, filters):
    """Apply all selected filters"""

    result = frame.copy()

    if filters["grayscale"]:
        result = apply_grayscale(result)

        if len(result.shape) == 2:
            result = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

    if filters["blur"] and not filters["grayscale"]:
        result = apply_blur(result)

    elif filters["blur"] and filters["grayscale"]:
        result = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
        result = apply_blur(result)
        result = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

    if filters["edge"]:
        result = apply_edge_detection(result)

    if filters["sepia"]:
        result = apply_sepia(result)

    return result


# ==========================
# Display Functions
# ==========================

def print_frame_info(frame):
    """Print frame information once"""

    frame_shape = frame.shape
    frame_height = frame_shape[0]
    frame_width = frame_shape[1]
    frame_channels = frame_shape[2]

    print(
        f"Frame Shape: {frame_shape} | "
        f"Height: {frame_height}, Width: {frame_width}, Channels: {frame_channels}"
    )

    print(f"Frame Data Type: {frame.dtype}")


def get_active_filters(filters):
    """Return active filter names"""

    active_filters = []

    if filters["grayscale"]:
        active_filters.append("Grayscale")

    if filters["blur"]:
        active_filters.append("Blur")

    if filters["edge"]:
        active_filters.append("Edge Detection")

    if filters["sepia"]:
        active_filters.append("Sepia")

    return active_filters


def display_frame(frame, filters):
    """Display processed frame"""

    active_filters = get_active_filters(filters)

    if active_filters:
        status_text = "Filters: " + ", ".join(active_filters)
    else:
        status_text = "Filters: None"

    cv2.putText(
        frame,
        status_text,
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.imshow("Webcam Feed", frame)


# ==========================
# Keyboard Functions
# ==========================

def handle_key_press(key, filters):
    """Handle keyboard input"""

    if key == ord('q'):
        print("Exiting...")
        return False

    elif key == ord('g'):
        filters["grayscale"] = not filters["grayscale"]
        status = "ON" if filters["grayscale"] else "OFF"
        print(f"Grayscale filter: {status}")

    elif key == ord('b'):
        filters["blur"] = not filters["blur"]
        status = "ON" if filters["blur"] else "OFF"
        print(f"Blur filter: {status}")

    elif key == ord('e'):
        filters["edge"] = not filters["edge"]
        status = "ON" if filters["edge"] else "OFF"
        print(f"Edge Detection filter: {status}")

    elif key == ord('s'):
        filters["sepia"] = not filters["sepia"]
        status = "ON" if filters["sepia"] else "OFF"
        print(f"Sepia filter: {status}")

    elif key == ord('r'):
        filters["grayscale"] = False
        filters["blur"] = False
        filters["edge"] = False
        filters["sepia"] = False
        print("All filters reset!")

    return True


# ==========================
# Main Program
# ==========================

def run_webcam():

    cap = initialize_camera()

    print_controls()

    filters = {
        "grayscale": False,
        "blur": False,
        "edge": False,
        "sepia": False
    }

    is_frame_info_printed = False

    while True:

        # Read frame
        return_status, frame = cap.read()

        # Check frame
        if not return_status:
            print("Error: Failed to read frame from webcam")
            break

        # Print frame info once
        if not is_frame_info_printed:
            print_frame_info(frame)
            is_frame_info_printed = True

        # Process frame
        processed_frame = apply_filters(frame, filters)

        # Show frame
        display_frame(processed_frame, filters)

        # Read keyboard input
        key = cv2.waitKey(1) & 0xFF

        # Handle keyboard
        should_continue = handle_key_press(key, filters)

        if not should_continue:
            break

    # Cleanup
    cap.release()
    cv2.destroyAllWindows()

    print("Application closed successfully.")


# ==========================
# Start Program
# ==========================

if __name__ == "__main__":
    run_webcam()