import "./ResultDisplay.css"

function ResultDisplay({ originalImage, filteredImage, loading }) {

  // État initial : aucune image
  if (!originalImage) {
    return (
      <div className="result-empty">
        <span className="result-icon">🔬</span>
        <p>Chargez une image et appliquez un filtre pour voir le résultat ici.</p>
      </div>
    )
  }

  return (
    <div className="result-section">
      <h2 className="section-title">3. Résultat</h2>

      <div className="images-grid">

        {/* Image originale */}
        <div className="image-card">
          <div className="image-card-header">Image originale</div>
          <div className="image-card-body">
            <img src={originalImage} alt="Originale" className="result-img" />
          </div>
        </div>

        {/* Image filtrée */}
        <div className="image-card">
          <div className="image-card-header">Image filtrée</div>
          <div className="image-card-body">
            {loading ? (
              <div className="loading-spinner">
                <div className="spinner"></div>
                <p>Traitement en cours...</p>
              </div>
            ) : filteredImage ? (
              <>
                <img src={filteredImage} alt="Filtrée" className="result-img" />
                {/* Bouton télécharger */}
                <a
                  href={filteredImage}
                  download="image_filtree.png"
                  className="btn-download"
                >
                  ⬇️ Télécharger
                </a>
              </>
            ) : (
              <div className="result-placeholder">
                <p>Le résultat apparaîtra ici après l'application du filtre.</p>
              </div>
            )}
          </div>
        </div>

      </div>
    </div>
  )
}

export default ResultDisplay
