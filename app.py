from flask import Flask, render_template, request, jsonify
import math
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Enhanced shape calculation functions
def calculate_2d_shape(shape, dimensions, units):
    try:
        dims = [float(d) for d in dimensions.values() if d]
        
        calculations = {
            'square': lambda: {
                'area': dims[0] ** 2,
                'perimeter': 4 * dims[0]
            },
            'rectangle': lambda: {
                'area': dims[0] * dims[1],
                'perimeter': 2 * (dims[0] + dims[1])
            },
            'circle': lambda: {
                'area': math.pi * dims[0] ** 2,
                'perimeter': 2 * math.pi * dims[0]
            },
            'triangle': lambda: {
                'area': 0.5 * dims[0] * dims[1],
                'perimeter': dims[0] + dims[1] + dims[2] if len(dims) == 3 else 'N/A'
            },
            'ellipse': lambda: {
                'area': math.pi * dims[0] * dims[1],
                'perimeter': math.pi * (3 * (dims[0] + dims[1]) - math.sqrt((3 * dims[0] + dims[1]) * (dims[0] + 3 * dims[1])))
            },
            'parallelogram': lambda: {
                'area': dims[0] * dims[1],
                'perimeter': 2 * (dims[0] + dims[1])
            },
            'rhombus': lambda: {
                'area': (dims[0] * dims[1]) / 2,
                'perimeter': 4 * dims[0]
            },
            'trapezoid': lambda: {
                'area': 0.5 * (dims[0] + dims[1]) * dims[2],
                'perimeter': dims[0] + dims[1] + dims[2] + dims[3]
            },
            'pentagon': lambda: {
                'area': (1/4) * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * dims[0] ** 2,
                'perimeter': 5 * dims[0]
            },
            'hexagon': lambda: {
                'area': (3 * math.sqrt(3) * dims[0] ** 2) / 2,
                'perimeter': 6 * dims[0]
            },
            'octagon': lambda: {
                'area': 2 * (1 + math.sqrt(2)) * dims[0] ** 2,
                'perimeter': 8 * dims[0]
            },
            'kite': lambda: {
                'area': (dims[0] * dims[1]) / 2,
                'perimeter': 2 * (dims[0] + dims[1])
            },
            'semicircle': lambda: {
                'area': (math.pi * dims[0] ** 2) / 2,
                'perimeter': (math.pi * dims[0]) + (2 * dims[0])
            },
            'annulus': lambda: {
                'area': math.pi * (dims[1] ** 2 - dims[0] ** 2),
                'perimeter': 2 * math.pi * (dims[0] + dims[1])
            },
            'sector': lambda: {
                'area': (dims[1] * math.pi * dims[0] ** 2) / 360,
                'perimeter': (2 * dims[0]) + ((dims[1] * math.pi * dims[0]) / 180)
            }
        }
        
        if shape in calculations:
            return calculations[shape]()
        else:
            return {'error': f'Shape {shape} not supported'}
            
    except Exception as e:
        return {'error': str(e)}

def calculate_3d_shape(shape, dimensions, units):
    try:
        dims = [float(d) for d in dimensions.values() if d]
        
        calculations = {
            'cube': lambda: {
                'volume': dims[0] ** 3,
                'surface_area': 6 * dims[0] ** 2
            },
            'sphere': lambda: {
                'volume': (4/3) * math.pi * dims[0] ** 3,
                'surface_area': 4 * math.pi * dims[0] ** 2
            },
            'cylinder': lambda: {
                'volume': math.pi * dims[0] ** 2 * dims[1],
                'surface_area': 2 * math.pi * dims[0] * (dims[0] + dims[1])
            },
            'cone': lambda: {
                'slant_height': math.sqrt(dims[0] ** 2 + dims[1] ** 2),
                'volume': (1/3) * math.pi * dims[0] ** 2 * dims[1],
                'surface_area': math.pi * dims[0] * (dims[0] + math.sqrt(dims[1] ** 2 + dims[0] ** 2))
            },
            'pyramid': lambda: {
                'volume': (1/3) * dims[0] * dims[1],
                'surface_area': dims[0] + (1/2) * dims[2] * math.sqrt(4 * dims[1] ** 2 + dims[2] ** 2)
            },
            'rectangular_prism': lambda: {
                'volume': dims[0] * dims[1] * dims[2],
                'surface_area': 2 * (dims[0]*dims[1] + dims[1]*dims[2] + dims[0]*dims[2])
            },
            'triangular_prism': lambda: {
                'volume': (1/2) * dims[0] * dims[1] * dims[2],
                'surface_area': dims[0]*dims[1] + dims[2]*(dims[0] + dims[1] + math.sqrt(dims[0]**2 + dims[1]**2))
            },
            'hemisphere': lambda: {
                'volume': (2/3) * math.pi * dims[0] ** 3,
                'surface_area': 3 * math.pi * dims[0] ** 2
            },
            'torus': lambda: {
                'volume': (math.pi * dims[0] ** 2) * (2 * math.pi * dims[1]),
                'surface_area': (2 * math.pi * dims[0]) * (2 * math.pi * dims[1])
            },
            'ellipsoid': lambda: {
                'volume': (4/3) * math.pi * dims[0] * dims[1] * dims[2],
                'surface_area': 4 * math.pi * (((dims[0]*dims[1])**1.6 + (dims[0]*dims[2])**1.6 + (dims[1]*dims[2])**1.6)/3)**(1/1.6)
            },
            'frustum': lambda: {
                'volume': (1/3) * math.pi * dims[2] * (dims[0]**2 + dims[1]**2 + dims[0]*dims[1]),
                'surface_area': math.pi * (dims[0] + dims[1]) * math.sqrt((dims[1]-dims[0])**2 + dims[2]**2) + math.pi * (dims[0]**2 + dims[1]**2)
            },
            'octahedron': lambda: {
                'volume': (math.sqrt(2) / 3) * dims[0] ** 3,
                'surface_area': 2 * math.sqrt(3) * dims[0] ** 2
            },
            'dodecahedron': lambda: {
                'volume': (15 + 7 * math.sqrt(5)) / 4 * dims[0] ** 3,
                'surface_area': 3 * math.sqrt(25 + 10 * math.sqrt(5)) * dims[0] ** 2
            },
            'icosahedron': lambda: {
                'volume': (5 * (3 + math.sqrt(5)) / 12) * dims[0] ** 3,
                'surface_area': 5 * math.sqrt(3) * dims[0] ** 2
            }
        }
        
        if shape in calculations:
            result = calculations[shape]()
            return result
        else:
            return {'error': f'Shape {shape} not supported'}
            
    except Exception as e:
        return {'error': str(e)}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    shape_type = data.get('type')
    shape = data.get('shape')
    dimensions = data.get('dimensions', {})
    units = data.get('units', 'm')
    
    if shape_type == '2d':
        result = calculate_2d_shape(shape, dimensions, units)
    else:
        result = calculate_3d_shape(shape, dimensions, units)
    
    # Add units to result
    if 'error' not in result:
        area_suffix = f" {units}²" if shape_type == '2d' else f" {units}²"
        volume_suffix = f" {units}³"
        length_suffix = f" {units}"
        
        for key in result:
            if isinstance(result[key], (int, float)) and not math.isnan(result[key]):
                if 'area' in key:
                    result[key] = f"{result[key]:.6f}{area_suffix}"
                elif 'volume' in key:
                    result[key] = f"{result[key]:.6f}{volume_suffix}"
                elif 'perimeter' in key or 'height' in key or 'radius' in key:
                    result[key] = f"{result[key]:.6f}{length_suffix}"
                else:
                    result[key] = f"{result[key]:.6f}"
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
