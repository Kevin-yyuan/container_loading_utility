document.addEventListener('DOMContentLoaded', () => {
    const containerWidthInput = document.getElementById('container-width');
    const containerHeightInput = document.getElementById('container-height');
    const packageListDiv = document.getElementById('package-list');
    const addPackageBtn = document.getElementById('add-package-btn');
    const packBtn = document.getElementById('pack-btn');
    const containerDisplay = document.getElementById('container-display');
    const unpackedListUl = document.querySelector('#unpacked-list ul');

    let packageIdCounter = 0;

    const addPackage = () => {
        packageIdCounter++;
        const packageItem = document.createElement('div');
        packageItem.classList.add('package-item');
        packageItem.id = `package-${packageIdCounter}`;
        packageItem.innerHTML = `
            <label>W:</label>
            <input type="number" class="package-width" value="50">
            <label>H:</label>
            <input type="number" class="package-height" value="50">
            <button class="remove-package-btn" data-id="${packageIdCounter}">✖</button>
        `;
        packageListDiv.appendChild(packageItem);
    };

    packageListDiv.addEventListener('click', (e) => {
        if (e.target.classList.contains('remove-package-btn')) {
            const id = e.target.dataset.id;
            document.getElementById(`package-${id}`).remove();
        }
    });

    packBtn.addEventListener('click', async () => {
        const container = {
            width: containerWidthInput.value,
            height: containerHeightInput.value
        };

        const packages = [];
        document.querySelectorAll('.package-item').forEach(item => {
            packages.push({
                width: item.querySelector('.package-width').value,
                height: item.querySelector('.package-height').value
            });
        });

        const response = await fetch('/pack', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ container, packages })
        });

        const result = await response.json();

        if (result.error) {
            alert(`Error: ${result.error}`);
            return;
        }

        renderVisualization(container, result.packed);
        renderUnpackedList(result.not_packed);
    });

    const renderVisualization = (container, packedItems) => {
        // Define a max display size for the container for UI purposes
        const maxDisplayWidth = 500;
        const maxDisplayHeight = 500;
        const scale = Math.min(maxDisplayWidth / container.width, maxDisplayHeight / container.height);

        containerDisplay.style.width = `${container.width * scale}px`;
        containerDisplay.style.height = `${container.height * scale}px`;
        containerDisplay.innerHTML = ''; // Clear previous items

        packedItems.forEach(item => {
            const itemDiv = document.createElement('div');
            itemDiv.classList.add('packed-item');
            itemDiv.style.width = `${item.width * scale}px`;
            itemDiv.style.height = `${item.height * scale}px`;
            itemDiv.style.left = `${item.x * scale}px`;
            itemDiv.style.top = `${item.y * scale}px`;
            itemDiv.textContent = `${item.width}x${item.height}`;
            containerDisplay.appendChild(itemDiv);
        });
    };

    const renderUnpackedList = (unpackedItems) => {
        unpackedListUl.innerHTML = ''; // Clear previous list
        if (unpackedItems.length === 0) {
            const li = document.createElement('li');
            li.textContent = 'None';
            unpackedListUl.appendChild(li);
        } else {
            unpackedItems.forEach(item => {
                const li = document.createElement('li');
                li.textContent = `Package: ${item.width}x${item.height}`;
                unpackedListUl.appendChild(li);
            });
        }
    };

    addPackageBtn.addEventListener('click', addPackage);

    // Add a few default packages to start
    addPackage();
    addPackage();
});
