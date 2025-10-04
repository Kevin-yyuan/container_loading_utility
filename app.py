
from flask import Flask, request, jsonify, render_template
from packer import Package, ContainerLoader

app = Flask(__name__, template_folder='.', static_folder='static')

@app.route('/')
def index():
    """Serve the main HTML page."""
    return render_template('index.html')

@app.route('/pack', methods=['POST'])
def pack_packages():
    """API endpoint to run the packing algorithm."""
    data = request.get_json()

    try:
        container_width = int(data['container']['width'])
        container_height = int(data['container']['height'])
        
        packages_data = data.get('packages', [])
        if not packages_data:
            return jsonify({'packed': [], 'not_packed': []})

        packages = [Package(width=int(p['width']), height=int(p['height'])) for p in packages_data]

        loader = ContainerLoader(container_width, container_height)
        result = loader.pack(packages)

        # The result['packed'] is a list of dicts: [{'package': Package, 'x': int, 'y': int}]
        # We need to serialize the Package object within it.
        packed_serialized = [
            {
                'width': item['package'].width,
                'height': item['package'].height,
                'x': item['x'],
                'y': item['y']
            }
            for item in result['packed']
        ]

        # The result['not_packed'] is a list of Package objects.
        not_packed_serialized = [
            {'width': pkg.width, 'height': pkg.height}
            for pkg in result['not_packed']
        ]

        return jsonify({
            'packed': packed_serialized,
            'not_packed': not_packed_serialized
        })

    except (ValueError, TypeError, KeyError) as e:
        return jsonify({'error': f'Invalid input data: {str(e)}'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)

