import cv2
import numpy as np
from scipy.ndimage import minimum_filter, maximum_filter, generic_filter


def apply(img, filter_name):
    """
    Applique un filtre sur une image en niveaux de gris.
    img         : image NumPy (grayscale)
    filter_name : nom du filtre (string)
    Retourne    : image filtrée (NumPy)
    """

    # ──────────────────────────────────────────────
    # FILTRES SPATIAUX LINÉAIRES (codes_filters.ipynb)
    # ──────────────────────────────────────────────

    if filter_name == "lissage":
        # Filtre moyenneur 3x3 — lisse l'image
        kernel = np.ones((3, 3), np.float32) / 9
        return cv2.filter2D(img, -1, kernel)

    elif filter_name == "gaussien":
        # Filtre gaussien 5x5 — lissage plus doux
        return cv2.GaussianBlur(img, (5, 5), 0)

    elif filter_name == "sharpen":
        # Filtre de netteté — accentue les détails
        kernel = np.array([
            [ 0, -1,  0],
            [-1,  5, -1],
            [ 0, -1,  0]
        ])
        return cv2.filter2D(img, -1, kernel)

    elif filter_name == "laplacien":
        # Filtre passe-haut Laplacien — détecte les contours
        result = cv2.Laplacian(img, cv2.CV_64F)
        return cv2.convertScaleAbs(result)

    # ──────────────────────────────────────────────
    # FILTRES SPATIAUX NON LINÉAIRES
    # ──────────────────────────────────────────────

    elif filter_name == "median":
        # Filtre médian 5x5 — élimine le bruit sel et poivre
        return cv2.medianBlur(img, 5)

    elif filter_name == "minimum":
        # Filtre minimum (érosion morphologique)
        return np.uint8(minimum_filter(img, size=5))

    elif filter_name == "maximum":
        # Filtre maximum (dilatation morphologique)
        return np.uint8(maximum_filter(img, size=5))

    elif filter_name == "minmax_adaptatif":
        # Filtre Min-Max adaptatif (fenêtre 3x3)
        def minmax_adaptatif(voisinage):
            pixel_central = voisinage[len(voisinage) // 2]
            m = np.min(voisinage)
            M = np.max(voisinage)
            seuil = (M - m) / 2
            return m if pixel_central < seuil else M

        return np.uint8(generic_filter(img, minmax_adaptatif, size=3))

    elif filter_name == "nagao":
        # Filtre de Nagao — préserve les contours (fenêtre 5x5)
        def calcul_nagao(fenetre_2d):
            r1 = fenetre_2d[1:4, 1:4]
            r2 = fenetre_2d[0:3, 2]
            r3 = fenetre_2d[2:5, 2]
            r4 = fenetre_2d[2, 0:3]
            r5 = fenetre_2d[2, 2:5]
            r6 = fenetre_2d[0:3, 0:3]
            r7 = fenetre_2d[0:3, 2:5]
            r8 = fenetre_2d[2:5, 0:3]
            r9 = fenetre_2d[2:5, 2:5]
            regions = [r1, r2, r3, r4, r5, r6, r7, r8, r9]
            variances = [np.var(r) for r in regions]
            idx_min = np.argmin(variances)
            return np.mean(regions[idx_min])

        def interface_nagao(voisinage_1d):
            return calcul_nagao(voisinage_1d.reshape((5, 5)))

        result = generic_filter(img, interface_nagao, size=(5, 5))
        return np.uint8(result)

    # ──────────────────────────────────────────────
    # DÉTECTION DE CONTOURS (contours.ipynb)
    # ──────────────────────────────────────────────

    elif filter_name == "roberts":
        # Filtre de Roberts — gradients diagonaux
        img_blur = cv2.GaussianBlur(img, (5, 5), 0)
        roberts_x = np.array([[1, 0], [0, -1]], dtype=np.float32)
        roberts_y = np.array([[0, 1], [-1, 0]], dtype=np.float32)
        rx = cv2.filter2D(img_blur, cv2.CV_32F, roberts_x)
        ry = cv2.filter2D(img_blur, cv2.CV_32F, roberts_y)
        return np.uint8(np.clip(np.sqrt(rx**2 + ry**2), 0, 255))

    elif filter_name == "prewitt":
        # Filtre de Prewitt — gradients horizontaux et verticaux
        img_blur = cv2.GaussianBlur(img, (5, 5), 0)
        prewitt_x = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]], dtype=np.float32)
        prewitt_y = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]], dtype=np.float32)
        px = cv2.filter2D(img_blur, cv2.CV_32F, prewitt_x)
        py = cv2.filter2D(img_blur, cv2.CV_32F, prewitt_y)
        return np.uint8(np.clip(np.sqrt(px**2 + py**2), 0, 255))

    elif filter_name == "sobel":
        # Filtre de Sobel — combinaison H + V
        img_blur = cv2.GaussianBlur(img, (5, 5), 0)
        sobel_x = cv2.Sobel(img_blur, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(img_blur, cv2.CV_64F, 0, 1, ksize=3)
        return np.uint8(np.clip(np.sqrt(sobel_x**2 + sobel_y**2), 0, 255))

    elif filter_name == "canny":
        # Détecteur de Canny — détection fine des contours
        img_blur = cv2.GaussianBlur(img, (5, 5), 0)
        return cv2.Canny(img_blur, 50, 150)

    elif filter_name == "kirsch":
        # Filtre de Kirsch — 8 directions cardinales
        img_blur = cv2.GaussianBlur(img, (5, 5), 0)
        kirsch_kernels = [
            np.array([[ 5,  5,  5], [-3,  0, -3], [-3, -3, -3]]),
            np.array([[ 5,  5, -3], [ 5,  0, -3], [-3, -3, -3]]),
            np.array([[ 5, -3, -3], [ 5,  0, -3], [ 5, -3, -3]]),
            np.array([[-3, -3, -3], [ 5,  0, -3], [ 5,  5, -3]]),
            np.array([[-3, -3, -3], [-3,  0, -3], [ 5,  5,  5]]),
            np.array([[-3, -3, -3], [-3,  0,  5], [-3,  5,  5]]),
            np.array([[-3, -3,  5], [-3,  0,  5], [-3, -3,  5]]),
            np.array([[-3,  5,  5], [-3,  0,  5], [-3, -3, -3]])
        ]
        result = np.zeros(img_blur.shape, dtype=np.float32)
        for k in kirsch_kernels:
            grad = cv2.filter2D(img_blur, cv2.CV_32F, k)
            result = np.maximum(result, grad)
        return np.uint8(np.clip(result, 0, 255))

    elif filter_name == "robinson":
        # Filtre de Robinson — 8 directions
        img_blur = cv2.GaussianBlur(img, (5, 5), 0)
        robinson_kernels = [
            np.array([[ 1,  2,  1], [ 0,  0,  0], [-1, -2, -1]]),
            np.array([[ 0,  1,  2], [-1,  0,  1], [-2, -1,  0]]),
            np.array([[-1,  0,  1], [-2,  0,  2], [-1,  0,  1]]),
            np.array([[-2, -1,  0], [-1,  0,  1], [ 0,  1,  2]]),
            np.array([[-1, -2, -1], [ 0,  0,  0], [ 1,  2,  1]]),
            np.array([[ 0, -1, -2], [ 1,  0, -1], [ 2,  1,  0]]),
            np.array([[ 1,  0, -1], [ 2,  0, -2], [ 1,  0, -1]]),
            np.array([[ 2,  1,  0], [ 1,  0, -1], [ 0, -1, -2]])
        ]
        result = np.zeros(img_blur.shape, dtype=np.float32)
        for k in robinson_kernels:
            grad = cv2.filter2D(img_blur, cv2.CV_32F, k)
            result = np.maximum(result, grad)
        return np.uint8(np.clip(result, 0, 255))

    else:
        # Filtre inconnu → retourner l'image originale
        return img
