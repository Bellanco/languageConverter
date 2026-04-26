// Modelos Kotlin para A FALA Dictionaries
// Estructura consolidada con traducciones agrupadas

import android.os.Parcelable
import kotlinx.parcelize.Parcelize
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

// ============================================================================
// DICCIONARIO NORMAL: Fala → Español
// Estructura: Entradas en Fala con una o múltiples traducciones en Español
// ============================================================================

@Serializable
@Parcelize
data class WordModel(
    @SerialName("id")
    val id: String = "",
    
    @SerialName("word")
    val word: String = "",
    
    @SerialName("grammaticalInfo")
    val grammaticalInfo: String? = null,
    
    @SerialName("dialects")
    val dialects: String? = null,
    
    // Puede ser un string único O un array (para compatibilidad)
    @SerialName("translation")
    val translation: String? = null,
    
    @SerialName("translations")
    val translations: List<TranslationModel>? = null,
    
    @SerialName("scientificName")
    val scientificName: String? = null,
    
    @SerialName("definitions")
    val definitions: List<String>? = null,
    
    @SerialName("examples")
    val examples: List<String>? = null,
    
    @SerialName("exampleTranslations")
    val exampleTranslations: List<String?>? = null,
    
    @SerialName("note")
    val note: String? = null
) : Parcelable {
    // Método auxiliar para obtener la traducción principal
    fun getMainTranslation(): String? {
        return translation ?: translations?.firstOrNull()?.translation
    }
    
    // Método auxiliar para obtener todas las traducciones
    fun getAllTranslations(): List<TranslationModel> {
        return if (!translations.isNullOrEmpty()) {
            translations
        } else if (!translation.isNullOrEmpty()) {
            listOf(TranslationModel(translation!!, dialects ?: ""))
        } else {
            emptyList()
        }
    }
}

// ============================================================================
// MODELO DE TRADUCCIÓN (Común para ambos diccionarios)
// Agrupa una traducción con sus dialectos asociados
// ============================================================================

@Serializable
@Parcelize
data class TranslationModel(
    @SerialName("translation")
    val translation: String = "",
    
    @SerialName("dialects")
    val dialects: String = ""
) : Parcelable

// ============================================================================
// DICCIONARIO INVERSO: Español → Fala
// Estructura: Entradas en Español con múltiples traducciones en Fala
// ============================================================================

@Serializable
@Parcelize
data class ReverseWordModel(
    @SerialName("id")
    val id: String = "",
    
    @SerialName("word")
    val word: String = "",
    
    @SerialName("grammaticalInfo")
    val grammaticalInfo: String? = null,
    
    @SerialName("translations")
    val translations: List<TranslationModel> = emptyList()
) : Parcelable {
    // Método auxiliar para obtener la traducción principal (primera)
    fun getMainTranslation(): String? {
        return translations.firstOrNull()?.translation
    }
    
    // Método auxiliar para obtener todas las traducciones con dialectos
    fun getTranslationsByDialect(dialect: String): List<String> {
        return translations
            .filter { it.dialects.contains(dialect) }
            .map { it.translation }
    }
}
