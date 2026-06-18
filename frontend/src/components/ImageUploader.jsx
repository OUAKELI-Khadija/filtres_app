import { useRef } from "react"
import "./ImageUploader.css"

function ImageUploader({ onImageChange, imagePreview }) {
  // Référence vers l'input file caché
  const inputRef = useRef(null)

  // Quand l'utilisateur choisit un fichier
  const handleFileChange = (e) => {
    const file = e.target.files[0]
    if (!file) return

    // Créer une URL locale pour afficher l'image en preview
    const previewUrl = URL.createObjectURL(file)
    onImageChange(file, previewUrl)
  }

  // Déclencher le clic sur l'input caché
  const handleClick = () => {
    inputRef.current.click()
  }

  // Gérer le glisser-déposer
  const handleDrop = (e) => {
    e.preventDefault()
    const file = e.dataTransfer.files[0]
    if (!file) return
    const previewUrl = URL.createObjectURL(file)
    onImageChange(file, previewUrl)
  }

  const handleDragOver = (e) => {
    e.preventDefault()
  }

  return (
    <div className="uploader-section">
      <h2 className="section-title">1. Choisir une image</h2>

      {/* Zone de dépôt */}
      <div
        className={`drop-zone ${imagePreview ? "has-image" : ""}`}
        onClick={handleClick}
        onDrop={handleDrop}
        onDragOver={handleDragOver}
      >
        {imagePreview ? (
          <img src={imagePreview} alt="Image choisie" className="preview-img" />
        ) : (
          <div className="drop-placeholder">
            <span className="drop-icon">🖼️</span>
            <p>Cliquez ou glissez une image ici</p>
            <small>PNG, JPG, BMP, TIF supportés</small>
          </div>
        )}
      </div>

      {/* Input caché (accepte images uniquement) */}
      <input
        ref={inputRef}
        type="file"
        accept="image/*"
        onChange={handleFileChange}
        style={{ display: "none" }}
      />

      {/* Bouton changer l'image si une image est déjà chargée */}
      {imagePreview && (
        <button className="btn-change" onClick={handleClick}>
          🔄 Changer l'image
        </button>
      )}
    </div>
  )
}

export default ImageUploader
