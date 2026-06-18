from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
import base64
import filters   # notre fichier filters.py

app = Flask(__name__)
CORS(app)   # autorise le frontend React (port 5173) à appeler ce backend (port 5000)


@app.route('/apply-filter', methods=['POST'])
def apply_filter():
    """
    Reçoit :
      - 'image'  : fichier image envoyé par le frontend
      - 'filter' : nom du filtre (ex: 'sobel', 'canny', 'gaussien'...)
    Renvoie :
      - JSON avec l'image filtrée encodée en base64
    """
    # 1. Récupérer l'image et le nom du filtre depuis la requête
    file = request.files.get('image')
    filter_name = request.form.get('filter', 'gaussien')

    if file is None:
        return jsonify({'error': 'Aucune image reçue'}), 400

    # 2. Lire l'image en niveaux de gris (comme dans vos notebooks)
    img_array = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_GRAYSCALE)

    if img is None:
        return jsonify({'error': 'Image invalide ou format non supporté'}), 400

    # 3. Appliquer le filtre choisi
    result = filters.apply(img, filter_name)

    # 4. Encoder l'image résultat en base64 pour l'envoyer au frontend
    _, buffer = cv2.imencode('.png', result)
    img_base64 = base64.b64encode(buffer).decode('utf-8')

    return jsonify({'image': img_base64})


@app.route('/filters', methods=['GET'])
def get_filters():
    """
    Renvoie la liste de tous les filtres disponibles.
    Le frontend l'utilise pour remplir le menu de sélection.
    """
    filter_list = [
        # Filtres spatiaux linéaires
        {"id": "lissage",          "label": "Lissage (Moyenneur)",     "category": "Linéaire"},
        {"id": "gaussien",         "label": "Flou Gaussien",           "category": "Linéaire"},
        {"id": "sharpen",          "label": "Netteté (Sharpen)",       "category": "Linéaire"},
        {"id": "laplacien",        "label": "Laplacien (Passe-Haut)",  "category": "Linéaire"},
        # Filtres non linéaires
        {"id": "median",           "label": "Médian",                  "category": "Non linéaire"},
        {"id": "minimum",          "label": "Minimum (Érosion)",       "category": "Non linéaire"},
        {"id": "maximum",          "label": "Maximum (Dilatation)",    "category": "Non linéaire"},
        {"id": "minmax_adaptatif", "label": "Min-Max Adaptatif",       "category": "Non linéaire"},
        {"id": "nagao",            "label": "Nagao",                   "category": "Non linéaire"},
        # Détection de contours
        {"id": "roberts",          "label": "Roberts",                 "category": "Contours"},
        {"id": "prewitt",          "label": "Prewitt",                 "category": "Contours"},
        {"id": "sobel",            "label": "Sobel",                   "category": "Contours"},
        {"id": "canny",            "label": "Canny",                   "category": "Contours"},
        {"id": "kirsch",           "label": "Kirsch",                  "category": "Contours"},
        {"id": "robinson",         "label": "Robinson",                "category": "Contours"},
    ]
    return jsonify(filter_list)


if __name__ == '__main__':
    print("✅ Serveur Flask démarré sur http://localhost:5000")
    app.run(debug=True, port=5000)
