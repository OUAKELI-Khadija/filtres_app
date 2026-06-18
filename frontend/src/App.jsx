import { useState } from "react"
import ImageUploader from "./components/ImageUploader"
import FilterSelector from "./components/FilterSelector"
import ResultDisplay from "./components/ResultDisplay"
import "./App.css"

function App() {
  // Image originale choisie par l'utilisateur (objet File)
  const [imageFile, setImageFile] = useState(null)
  // URL locale pour afficher l'image originale en preview
  const [imagePreview, setImagePreview] = useState(null)
  // Image filtrée reçue du backend (base64)
  const [filteredImage, setFilteredImage] = useState(null)
  // Filtre actuellement sélectionné
  const [selectedFilter, setSelectedFilter] = useState("gaussien")
  // État de chargement pendant l'appel API
  const [loading, setLoading] = useState(false)
  // Message d'erreur éventuel
  const [error, setError] = useState(null)

  // Appelé quand l'utilisateur choisit une image
  const handleImageChange = (file, previewUrl) => {
    setImageFile(file)
    setImagePreview(previewUrl)
    setFilteredImage(null)  // réinitialiser le résultat précédent
    setError(null)
  }

  // Appelé quand l'utilisateur clique sur "Appliquer le filtre"
  const handleApplyFilter = async () => {
    if (!imageFile) {
      setError("Veuillez d'abord choisir une image.")
      return
    }

    setLoading(true)
    setError(null)

    try {
      // Préparer les données à envoyer (image + nom du filtre)
      const formData = new FormData()
      formData.append("image", imageFile)
      formData.append("filter", selectedFilter)

      // Envoyer la requête au backend Flask
      const response = await fetch("http://localhost:5000/apply-filter", {
        method: "POST",
        body: formData,
      })

      if (!response.ok) {
        throw new Error("Erreur du serveur. Vérifiez que le backend Flask est lancé.")
      }

      const data = await response.json()

      // L'image filtrée est en base64, on crée une URL d'image
      setFilteredImage(`data:image/png;base64,${data.image}`)

    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      {/* En-tête */}
      <header className="app-header">
        <h1>🔬 Filtres d'image</h1>
        <p>Chargez une image, choisissez un filtre et visualisez le résultat</p>
      </header>

      {/* Corps principal */}
      <main className="app-main">

        {/* Panneau gauche : upload + sélection */}
        <div className="panel panel-left">
          <ImageUploader onImageChange={handleImageChange} imagePreview={imagePreview} />
          <FilterSelector selectedFilter={selectedFilter} onFilterChange={setSelectedFilter} />

          <button
            className="btn-apply"
            onClick={handleApplyFilter}
            disabled={loading || !imageFile}
          >
            {loading ? "⏳ Application en cours..." : "✅ Appliquer le filtre"}
          </button>

          {error && <p className="error-msg">❌ {error}</p>}
        </div>

        {/* Panneau droit : résultat */}
        <div className="panel panel-right">
          <ResultDisplay
            originalImage={imagePreview}
            filteredImage={filteredImage}
            loading={loading}
          />
        </div>

      </main>
    </div>
  )
}

export default App
