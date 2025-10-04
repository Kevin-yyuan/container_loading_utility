"""
Unit tests for the ContainerLoader and Package classes.
"""

import pytest
from packer import Package, ContainerLoader

@pytest.fixture
def loader() -> ContainerLoader:
    """Provides a standard ContainerLoader instance for tests."""
    return ContainerLoader(container_width=100, container_height=100)

def test_pack_all_fit(loader: ContainerLoader):
    """Tests a simple case where all packages should fit."""
    packages = [
        Package(width=50, height=50),
        Package(width=50, height=50),
        Package(width=100, height=50),
    ]
    result = loader.pack(packages)
    assert len(result['packed']) == 3
    assert len(result['not_packed']) == 0

def test_some_do_not_fit(loader: ContainerLoader):
    """Tests a case where some packages cannot fit."""
    packages = [
        Package(width=80, height=80),  # Fits
        Package(width=80, height=80),  # Does not fit
        Package(width=20, height=80),  # Fits next to the first one
    ]
    # Expected: The two 80x80 packages are sorted first. One is placed.
    # The second 80x80 cannot fit in the first row or a new row.
    # The 20x80 package is tried next and fits in the first row.
    result = loader.pack(packages)
    assert len(result['packed']) == 2
    assert len(result['not_packed']) == 1
    assert result['not_packed'][0].width == 80

def test_empty_package_list(loader: ContainerLoader):
    """Tests packing an empty list of packages."""
    packages = []
    result = loader.pack(packages)
    assert len(result['packed']) == 0
    assert len(result['not_packed']) == 0

def test_package_too_large(loader: ContainerLoader):
    """Tests a package that is wider than the container."""
    packages = [
        Package(width=101, height=50) # Too wide
    ]
    result = loader.pack(packages)
    assert len(result['packed']) == 0
    assert len(result['not_packed']) == 1

def test_package_too_tall(loader: ContainerLoader):
    """Tests a package that is taller than the container."""
    packages = [
        Package(width=50, height=101) # Too tall
    ]
    result = loader.pack(packages)
    assert len(result['packed']) == 0
    assert len(result['not_packed']) == 1

def test_perfect_fit(loader: ContainerLoader):
    """Tests an edge case where packages perfectly fill the container."""
    packages = [
        Package(width=50, height=100),
        Package(width=50, height=100),
    ]
    result = loader.pack(packages)
    assert len(result['packed']) == 2
    assert len(result['not_packed']) == 0

def test_package_area_sorting(loader: ContainerLoader):
    """Ensures packages are sorted by area before packing."""
    # Small package listed first, but large one should be packed first.
    packages = [
        Package(width=10, height=10),   # Area 100
        Package(width=100, height=90), # Area 9000
    ]
    result = loader.pack(packages)
    assert len(result['packed']) == 2
    # Check that the larger package was indeed packed
    assert result['packed'][0]['package'].area == 9000


# Test Package class validation
def test_package_init_validation():
    """Tests the validation in the Package class __init__ method."""
    with pytest.raises(ValueError):
        Package(width=0, height=10)
    with pytest.raises(ValueError):
        Package(width=10, height=-5)
    with pytest.raises(TypeError):
        Package(width="10", height=10)