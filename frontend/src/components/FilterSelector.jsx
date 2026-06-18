import { useState, useEffect } from "react"
import "./FilterSelector.css"

// Liste des filtres (identique à ce que renvoie le backend)
// On la définit ici pour ne pas dépendre d'un appel réseau supplémentaire
const FILTERS = [
  // ── Filtres linéaires ──
  { id: "lissage",          label: "Lissage (Moyenneur)",    category: "Linéaire" },
  { id: "gaussien",         label: "Flou Gaussien",          category: "Linéaire" },
  { id: "sharpen",          label: "Netteté (Sharpen)",      category: "Linéaire" },
  { id: "laplacien",        label: "Laplacien (Passe-Haut)", category: "Linéaire" },
  // ── Filtres non linéaires ──
  { id: "median",           label: "Médian",                 category: "Non linéaire" },
  { id: "minimum",          label: "Minimum (Érosion)",      category: "Non linéaire" },
  { id: "maximum",          label: "Maximum (Dilatation)",   category: "Non linéaire" },
  { id: "minmax_adaptatif", label: "Min-Max Adaptatif",      category: "Non linéaire" },
  { id: "nagao",            label: "Nagao",                  category: "Non linéaire" },
  // ── Détection de contours ──
  { id: "roberts",          label: "Roberts",                category: "Contours" },
  { id: "prewitt",          label: "Prewitt",                category: "Contours" },
  { id: "sobel",            label: "Sobel",                  category: "Contours" },
  { id: "canny",            label: "Canny",                  category: "Contours" },
  { id: "kirsch",           label: "Kirsch",                 category: "Contours" },
  { id: "robinson",         label: "Robinson",               category: "Contours" },
]

// Grouper les filtres par catégorie
function groupByCategory(filters) {
  return filters.reduce((acc, f) => {
    if (!acc[f.category]) acc[f.category] = []
    acc[f.category].push(f)
    return acc
  }, {})
}

function FilterSelector({ selectedFilter, onFilterChange }) {
  const grouped = groupByCategory(FILTERS)

  return (
    <div className="filter-section">
      <h2 className="section-title">2. Choisir un filtre</h2>

      <select
        className="filter-select"
        value={selectedFilter}
        onChange={(e) => onFilterChange(e.target.value)}
      >
        {/* Afficher les filtres groupés par catégorie */}
        {Object.entries(grouped).map(([category, filters]) => (
          <optgroup key={category} label={`── ${category} ──`}>
            {filters.map((f) => (
              <option key={f.id} value={f.id}>
                {f.label}
              </option>
            ))}
          </optgroup>
        ))}
      </select>

      {/* Badge montrant la catégorie du filtre sélectionné */}
      {selectedFilter && (() => {
        const found = FILTERS.find(f => f.id === selectedFilter)
        if (!found) return null
        return (
          <span className={`category-badge cat-${found.category.toLowerCase().replace(" ", "")}`}>
            {found.category}
          </span>
        )
      })()}
    </div>
  )
}

export default FilterSelector
