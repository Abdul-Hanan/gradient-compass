import cv2
import numpy as np

# --- Synthetic Image Generation ---
def generate_test_image(width=200, height=200):
    """
    Generates a grayscale image with various simple shapes (lines, rectangle)
    to provide clear gradient orientations for testing.
    """
    img = np.zeros((height, width), dtype=np.uint8)

    # Draw a white diagonal line (top-left to bottom-right)
    cv2.line(img, (int(width*0.1), int(height*0.1)), (int(width*0.9), int(height*0.9)), 255, 3)
    
    # Draw a white horizontal line in the middle
    cv2.line(img, (int(width*0.1), int(height*0.5)), (int(width*0.9), int(height*0.5)), 255, 3)
    
    # Draw a white square in the bottom-left quadrant
    cv2.rectangle(img, (int(width*0.1), int(height*0.7)), (int(width*0.3), int(height*0.9)), 255, -1)
    
    # Draw a white vertical line
    cv2.line(img, (int(width*0.7), int(height*0.1)), (int(width*0.7), int(height*0.9)), 255, 3)

    return img

# --- Main Logic ---
def main():
    print("Starting Gradient Orientation Analyzer...")

    # 1. Generate a grayscale test image
    input_image = generate_test_image()
    cv2.imwrite("synthetic_input.png", input_image)
    print(f"Saved synthetic input image to 'synthetic_input.png'")

    # Ensure the image is grayscale (it already is from generation, but good practice)
    # If the generator were to produce a 3-channel image, this would convert it.
    if len(input_image.shape) == 3:
        gray_image = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
    else:
        gray_image = input_image

    # 2. Compute Sobel gradients
    # Use CV_64F for precision in calculations of gradients
    grad_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
    grad_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)

    # 3. Convert gradient components to polar coordinates (magnitude and angle)
    # angleInDegrees=True returns angles in 0-360 degrees
    magnitude, angle = cv2.cartToPolar(grad_x, grad_y, angleInDegrees=True)

    # 4. Filter for pixels with significant gradient magnitudes
    # Define a threshold based on a percentage of the maximum magnitude
    max_magnitude = np.max(magnitude)
    
    # Use 10% of the max magnitude as a threshold for 'significant' gradients.
    # This filters out noise and flat areas where gradient direction is unreliable.
    magnitude_threshold = max_magnitude * 0.1
    
    # If the image is entirely flat (max_magnitude is 0), then no significant gradients exist.
    if max_magnitude == 0:
        print("Image is entirely flat. No gradients to analyze.")
        significant_angles = np.array([])
    else:
        significant_angles = angle[magnitude > magnitude_threshold]

    if len(significant_angles) == 0:
        print("No significant gradients found after thresholding. Cannot calculate average orientation.")
        average_orientation_deg = None
    else:
        # 5. Average the angles using circular statistics (mean of unit vectors)
        # Directly averaging angles can be misleading (e.g., average of 1 and 359 is 180, not 0).
        # Convert angles to radians for trigonometric functions
        angles_rad = np.deg2rad(significant_angles)

        # Calculate the mean of the cosine and sine components of the unit vectors
        avg_cos = np.mean(np.cos(angles_rad))
        avg_sin = np.mean(np.sin(angles_rad))

        # Calculate the average orientation using atan2, which handles all quadrants
        average_orientation_rad = np.arctan2(avg_sin, avg_cos)

        # Convert the average orientation back to degrees
        average_orientation_deg = np.rad2deg(average_orientation_rad)
        
        # Normalize the result to be within the 0-360 degree range
        average_orientation_deg = (average_orientation_deg + 360) % 360

        print(f"Calculated average gradient orientation: {average_orientation_deg:.2f} degrees")

    # 6. Save visual output to files (no display on headless server)

    # Normalize magnitude for display (0-255)
    # The magnitude values are float, convert to 8-bit unsigned integer for image saving.
    magnitude_display = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
    cv2.imwrite("gradient_magnitude.png", magnitude_display)
    print(f"Saved gradient magnitude map to 'gradient_magnitude.png'")

    # Normalize angles for display (0-255)
    # Angles are 0-360. Map them to 0-255 for grayscale image representation.
    # Note: A simple grayscale map of angles can be hard to interpret visually for direction,
    # but it fulfills the "save visual output" requirement without needing color libraries.
    angle_display = (angle / 360.0 * 255).astype(np.uint8)
    cv2.imwrite("gradient_orientation_map.png", angle_display)
    print(f"Saved gradient orientation map to 'gradient_orientation_map.png'")

    print("Gradient Orientation Analyzer finished.")

if __name__ == "__main__":
    main()