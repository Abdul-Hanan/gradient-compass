# gradient-compass

Calculates mean gradient direction for significant edges in a grayscale image.

This project computes the Sobel gradients for a static grayscale image, converts them to polar coordinates, and then calculates the average orientation in degrees for pixels with a significant gradient magnitude. All visual output is saved to files, and the final average orientation is printed to the console, making it suitable for headless environments.

## How to Run

1.  **Clone the repository (or save the files):**
    Ensure you have `main.py`, `requirements.txt`, and `README.md` in the same directory.

2.  **Install dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

3.  **Run the script:**
    ```bash
    python main.py
    ```

The script will generate a synthetic test image, perform the gradient analysis, and save the following output files in the current directory:
- `synthetic_input.png`: The generated grayscale image used for analysis.
- `gradient_magnitude.png`: A grayscale visualization of the gradient magnitudes.
- `gradient_orientation_map.png`: A grayscale visualization of the gradient orientations (0-360 degrees mapped to 0-255).

The calculated average gradient orientation in degrees will be printed to the console.