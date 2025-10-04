"""
This module provides classes for solving a 2D container loading problem.
"""

class Package:
    """Represents a package with specific dimensions."""
    def __init__(self, width: int, height: int):
        if not (isinstance(width, (int, float)) and isinstance(height, (int, float))):
            raise TypeError("Width and height must be numeric.")
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")
        self.width = width
        self.height = height

    @property
    def area(self) -> float:
        """Calculates the area of the package."""
        return self.width * self.height

    def __repr__(self) -> str:
        return f"Package(width={self.width}, height={self.height})"

class ContainerLoader:
    """
    Manages the process of packing packages into a container using a greedy
    First Fit Decreasing algorithm based on package area.
    """
    def __init__(self, container_width: int, container_height: int):
        if not (isinstance(container_width, (int, float)) and isinstance(container_height, (int, float))):
            raise TypeError("Container width and height must be numeric.")
        if container_width <= 0 or container_height <= 0:
            raise ValueError("Container width and height must be positive.")
        self.container_width = container_width
        self.container_height = container_height
        self.rows = []
        self.packed_packages = []
        self.not_packed_packages = []

    def pack(self, packages: list[Package]) -> dict:
        """
        Packs a list of packages into the container.

        The method uses a greedy "First Fit Decreasing" algorithm. Packages are
        sorted by area in descending order. They are then placed one by one into
        the first available row that can accommodate them. If no such row exists,
        a new row is created if there is sufficient vertical space.

        Args:
            packages (list[Package]): A list of Package objects to be packed.

        Returns:
            dict: A dictionary with two keys:
                'packed': A list of dictionaries, where each dictionary contains
                          the packed package and its 'x', 'y' coordinates.
                          e.g., [{'package': Package, 'x': 0, 'y': 0}]
                'not_packed': A list of the packages that could not be packed.
        """
        # 1. Sort packages by area in descending order (First Fit Decreasing).
        # This heuristic prioritizes placing larger, more difficult items first.
        sorted_packages = sorted(packages, key=lambda p: p.area, reverse=True)

        # 2. Initialize data structures for tracking rows and packed/unpacked items.
        # Each row is a dict: {'y': int, 'width_used': int, 'max_height': int}
        open_rows = []
        y_cursor = 0  # Tracks the y-position for the top of the next new row.

        packed_list = []
        not_packed_list = []

        # 3. Iterate through each package and attempt to place it.
        for package in sorted_packages:
            # Pre-emptively filter out packages that are too large for the container.
            if package.width > self.container_width or package.height > self.container_height:
                not_packed_list.append(package)
                continue

            placed = False
            # 4. Try to place the package in an existing row (the "First Fit" part).
            for row in open_rows:
                # Check if the package fits vertically and horizontally in this row.
                if package.height <= row['max_height'] and \
                   (row['width_used'] + package.width) <= self.container_width:
                    
                    # If it fits, record its coordinates and update the row's used width.
                    x_coord = row['width_used']
                    y_coord = row['y']
                    
                    row['width_used'] += package.width
                    packed_list.append({'package': package, 'x': x_coord, 'y': y_coord})
                    placed = True
                    break # Move to the next package once placed.
            
            # 5. If not placed in an existing row, create a new row for it.
            if not placed:
                # Check if there is enough vertical space left in the container for a new row.
                if (y_cursor + package.height) <= self.container_height:
                    
                    # Define the new row's properties.
                    new_row = {
                        'y': y_cursor,
                        'width_used': package.width,
                        'max_height': package.height
                    }
                    open_rows.append(new_row)
                    
                    # Record the package's coordinates at the start of the new row.
                    x_coord = 0
                    y_coord = y_cursor
                    packed_list.append({'package': package, 'x': x_coord, 'y': y_coord})

                    # Move the y_cursor down for the next potential row.
                    y_cursor += package.height
                    placed = True

            # 6. If the package still couldn't be placed, it's considered not packed.
            if not placed:
                not_packed_list.append(package)

        return {'packed': packed_list, 'not_packed': not_packed_list}
