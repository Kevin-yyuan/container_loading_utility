# Container Loading Optimization Utility

This project provides an interactive web application to visualize a 2D container loading solution, commonly known as the bin packing problem. It uses a Python backend with Flask to run the packing logic and an HTML/JavaScript frontend to display the results visually.

## Interactive Web Demo

The primary way to use this utility is through the web interface. It allows you to:
- Define the container's dimensions.
- Dynamically add and remove packages of different sizes.
- Trigger the packing algorithm and see the results rendered in real-time.
- Get a clear list of which packages were successfully packed and which were not.

This provides an immediate, visual understanding of how the packing algorithm works.



## Running the Web Application

To run the interactive demo on your local machine, follow these steps.

1.  **Install Dependencies:**
    Make sure you have Python installed. Then, install all the required packages using the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start the Server:**
    Run the `app.py` script from your terminal.
    ```bash
    python app.py
    ```

3.  **View in Browser:**
    Open your web browser and navigate to the following address:
    [http://127.0.0.1:5001](http://127.0.0.1:5001)

## Running with Docker

Alternatively, if you have Docker installed, you can run the application inside a container.

1.  **Build the Docker Image:**
    From the project's root directory, run the following command to build the image.
    ```bash
    docker build -t container-loader .
    ```

2.  **Run the Docker Container:**
    Once the image is built, run the following command to start the container.
    ```bash
    docker run -p 5001:5000 container-loader
    ```

3.  **View in Browser:**
    Open your web browser and navigate to the following address:
    [http://127.0.0.1:5001](http://127.0.0.1:5001)

## The Problem

The 2D bin packing problem is a classic optimization challenge. In logistics and manufacturing, it translates to efficiently loading a container or pallet with items of varying sizes to maximize space utilization and minimize waste. This utility simulates this process by attempting to fit a list of rectangular "packages" into a single, larger rectangular "container."

## The Algorithm

This utility implements a **greedy "First Fit Decreasing" (by area)** strategy. This approach is heuristic, meaning it aims for a good solution quickly, though it may not always be the absolute most optimal one.

The steps are as follows:
1.  **Sort:** The list of packages is sorted in descending order based on their area (`width * height`). This prioritizes placing the largest items first.
2.  **Pack:** The algorithm iterates through the sorted packages one by one.
3.  **Placement:** It attempts to place each package into the first available "row" that can accommodate its width and height. If no existing row can fit the package, it attempts to create a new row below the existing ones, provided there is enough vertical space left in the container.

## Running the Tests

This project uses `pytest` for unit testing. Ensure you have installed the dependencies as described above, then run the tests from your project's root directory.

```bash
pytest
```

## Performance Analysis

The time complexity of this greedy algorithm is dominated by the initial sorting step. The complexity is O(N log N), where N is the number of packages, due to the sort. The subsequent packing loop is O(N * M), where M is the number of rows created, which in the worst case is N. Therefore, the overall complexity is approximately O(N^2). While not the fastest for extremely large datasets, it provides a practical and effective solution for many common scenarios.

## Technologies Used

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Containerization:** Docker
- **Testing:** pytest
