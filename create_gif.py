import cv2
import imageio
import os

def cartoonize(frame):
    """Apply cartoon effect to a frame."""
    # Convert to gray
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)

    # Detect edges
    edges = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, 9, 9
    )

    # Apply bilateral filter to smooth colors
    color = cv2.bilateralFilter(frame, 9, 250, 250)

    # Combine edges and colors
    cartoon = cv2.bitwise_and(color, color, mask=edges)
    return cartoon

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Error: Could not open camera.")
        return

    frames = []
    image_count = 0
    print("🎥 Press 'A' to capture cartoon frame, 'Q' or 'ESC' to quit and save smiling.gif")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("⚠️ Failed to grab frame. Exiting...")
            break

        # Apply cartoon effect
        cartoon_frame = cartoonize(frame)

        # Show preview
        display_frame = cartoon_frame.copy()
        cv2.putText(display_frame, f"Frames: {image_count}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        cv2.imshow("Cartoon GIF Recorder", display_frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("a"):
            image_count += 1
            rgb_frame = cv2.cvtColor(cartoon_frame, cv2.COLOR_BGR2RGB)
            frames.append(rgb_frame)
            print(f"🎨 Captured cartoon frame #{image_count}")
        elif key == ord("q") or key == 27:  # ESC
            print("🛑 Stopping capture...")
            break

    # Cleanup
    cap.release()
    cv2.destroyAllWindows()

    print(f"✅ Total frames captured: {len(frames)}")

    # Save GIF
    if frames:
        output_path = os.path.join(os.getcwd(), "smiling.gif")
        try:
            imageio.mimsave(output_path, frames, fps=3)
            print(f"🎉 Cartoon GIF saved successfully as: {output_path}")
        except Exception as e:
            print(f"❌ Error saving GIF: {e}")
    else:
        print("⚠️ No frames captured. GIF not created.")

if __name__ == "__main__":
    main()
