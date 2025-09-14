from pydantic import BaseModel, Field
from typing import Optional, Dict, List

# ============================================================================
# MODELOS BASE Y UTILITARIOS
# ============================================================================

class KeyStat(BaseModel):
    """Estadísticas clave para cualquier organismo"""
    label: str = Field(description="Etiqueta de la estadística")
    value: str = Field(description="Valor de la estadística")

class HistoricalData(BaseModel):
    """Datos históricos de seguimiento"""
    year: str = Field(description="Año de los datos")
    unit: str = Field(description="Unidad de medida")
    description: str = Field(default="", description="Descripción adicional")
    values: Dict[str, int] = Field(default_factory=dict, description="Valores por categoría")
    value: int = Field(default=0, description="Valor principal")

class DistributionInfo(BaseModel):
    """Información de distribución geográfica"""
    darwin: Optional[str] = Field(default=None, alias="Darwin", description="Presencia en Isla Darwin")
    espanola: Optional[str] = Field(default=None, alias="Española", description="Presencia en Isla Española")
    fernandina: Optional[str] = Field(default=None, alias="Fernandina", description="Presencia en Isla Fernandina")
    floreana: Optional[str] = Field(default=None, alias="Floreana", description="Presencia en Isla Floreana")
    genovesa: Optional[str] = Field(default=None, alias="Genovesa", description="Presencia en Isla Genovesa")
    isabela: Optional[str] = Field(default=None, alias="Isabela", description="Presencia en Isla Isabela")
    marchena: Optional[str] = Field(default=None, alias="Marchena", description="Presencia en Isla Marchena")
    pinta: Optional[str] = Field(default=None, alias="Pinta", description="Presencia en Isla Pinta")
    pinzon: Optional[str] = Field(default=None, alias="Pinzón", description="Presencia en Isla Pinzón")
    san_cristobal: Optional[str] = Field(default=None, alias="San Cristóbal", description="Presencia en Isla San Cristóbal")
    santa_cruz: Optional[str] = Field(default=None, alias="Santa Cruz", description="Presencia en Isla Santa Cruz")
    santa_fe: Optional[str] = Field(default=None, alias="Santa Fé", description="Presencia en Isla Santa Fé")
    santiago: Optional[str] = Field(default=None, alias="Santiago", description="Presencia en Isla Santiago")
    wolf: Optional[str] = Field(default=None, alias="Wolf", description="Presencia en Isla Wolf")

class TaxonomicInfo(BaseModel):
    """Información taxonómica básica"""
    family: Optional[str] = Field(default=None, alias="Family", description="Familia taxonómica")
    genus: Optional[str] = Field(default=None, alias="Genus", description="Género")
    specific_epithtet: Optional[str] = Field(default=None, alias="Specific Epithtet", description="Epíteto específico")
    
    @property
    def scientific_name(self) -> str:
        """Nombre científico completo"""
        if self.genus and self.specific_epithtet:
            return f"{self.genus} {self.specific_epithtet}"
        elif self.genus:
            return self.genus
        return ""

# ============================================================================
# MODELO PARA PLANTAS
# ============================================================================

class PlantData(BaseModel):
    """Modelo específico para datos de plantas de Galápagos"""
    
    # Información taxonómica
    text: Optional[str] = Field(default=None, alias="Text", description="Nombre científico")
    family: Optional[str] = Field(default=None, alias="Family", description="Familia botánica")
    genus: Optional[str] = Field(default=None, alias="Genus", description="Género")
    specific_epithtet: Optional[str] = Field(default=None, alias="Specific Epithtet", description="Epíteto específico")
    
    # Nombres comunes
    english_common_name: Optional[str] = Field(default=None, alias="English Common Name", description="Nombre común en inglés")
    spanish_common_name: Optional[str] = Field(default=None, alias="Spanish Common Name", description="Nombre común en español")
    local_name: Optional[str] = Field(default=None, alias="Local Name", description="Nombre local")
    
    # Estado de conservación
    iucn_status: Optional[str] = Field(default=None, alias="IUCN Status", description="Estado de conservación IUCN")
    
    # Distribución geográfica
    darwin: Optional[str] = Field(default=None, alias="Darwin")
    espanola: Optional[str] = Field(default=None, alias="Española")
    fernandina: Optional[str] = Field(default=None, alias="Fernandina")
    floreana: Optional[str] = Field(default=None, alias="Floreana")
    genovesa: Optional[str] = Field(default=None, alias="Genovesa")
    isabela: Optional[str] = Field(default=None, alias="Isabela")
    marchena: Optional[str] = Field(default=None, alias="Marchena")
    pinta: Optional[str] = Field(default=None, alias="Pinta")
    pinzon: Optional[str] = Field(default=None, alias="Pinzón")
    san_cristobal: Optional[str] = Field(default=None, alias="San Cristóbal")
    santa_cruz: Optional[str] = Field(default=None, alias="Santa Cruz")
    santa_fe: Optional[str] = Field(default=None, alias="Santa Fé")
    santiago: Optional[str] = Field(default=None, alias="Santiago")
    wolf: Optional[str] = Field(default=None, alias="Wolf")
    
    # Comentarios y descripciones
    spanish_comments: Optional[str] = Field(default=None, alias="Spanish Comments", description="Comentarios en español")
    distribution_comments: Optional[str] = Field(default=None, alias="Distribution Comments", description="Comentarios sobre distribución")
    spanish_distribution_comments: Optional[str] = Field(default=None, alias="Spanish Distribution Comments", description="Comentarios de distribución en español")
    english_comments: Optional[str] = Field(default=None, alias="English Comments", description="Comentarios en inglés")
    
    # Descripciones
    english_description: Optional[str] = Field(default=None, alias="English Description", description="Descripción en inglés")
    spanish_description: Optional[str] = Field(default=None, alias="Spanish Description", description="Descripción en español")
    
    # Metadatos adicionales
    keyStats: List[KeyStat] = Field(default_factory=list, description="Estadísticas clave")
    historicalData: List[HistoricalData] = Field(default_factory=list, description="Datos históricos")
    
    class Config:
        populate_by_name = True

# ============================================================================
# MODELO PARA ANIMALES
# ============================================================================

class AnimalData(BaseModel):
    """Modelo específico para datos de animales de Galápagos"""
    
    # Información taxonómica
    text: Optional[str] = Field(default=None, alias="Text", description="Nombre científico")
    family: Optional[str] = Field(default=None, alias="Family", description="Familia zoológica")
    genus: Optional[str] = Field(default=None, alias="Genus", description="Género")
    specific_epithtet: Optional[str] = Field(default=None, alias="Specific Epithtet", description="Epíteto específico")
    
    # Nombres comunes
    english_common_name: Optional[str] = Field(default=None, alias="English Common Name", description="Nombre común en inglés")
    spanish_common_name: Optional[str] = Field(default=None, alias="Spanish Common Name", description="Nombre común en español")
    local_name: Optional[str] = Field(default=None, alias="Local Name", description="Nombre local")
    
    # Estado de conservación
    iucn_status: Optional[str] = Field(default=None, alias="IUCN Status", description="Estado de conservación IUCN")
    
    # Distribución geográfica
    darwin: Optional[str] = Field(default=None, alias="Darwin")
    espanola: Optional[str] = Field(default=None, alias="Española")
    fernandina: Optional[str] = Field(default=None, alias="Fernandina")
    floreana: Optional[str] = Field(default=None, alias="Floreana")
    genovesa: Optional[str] = Field(default=None, alias="Genovesa")
    isabela: Optional[str] = Field(default=None, alias="Isabela")
    marchena: Optional[str] = Field(default=None, alias="Marchena")
    pinta: Optional[str] = Field(default=None, alias="Pinta")
    pinzon: Optional[str] = Field(default=None, alias="Pinzón")
    san_cristobal: Optional[str] = Field(default=None, alias="San Cristóbal")
    santa_cruz: Optional[str] = Field(default=None, alias="Santa Cruz")
    santa_fe: Optional[str] = Field(default=None, alias="Santa Fé")
    santiago: Optional[str] = Field(default=None, alias="Santiago")
    wolf: Optional[str] = Field(default=None, alias="Wolf")
    
    # Comentarios y descripciones
    spanish_comments: Optional[str] = Field(default=None, alias="Spanish Comments", description="Comentarios en español")
    distribution_comments: Optional[str] = Field(default=None, alias="Distribution Comments", description="Comentarios sobre distribución")
    spanish_distribution_comments: Optional[str] = Field(default=None, alias="Spanish Distribution Comments", description="Comentarios de distribución en español")
    english_comments: Optional[str] = Field(default=None, alias="English Comments", description="Comentarios en inglés")
    
    # Descripciones
    english_description: Optional[str] = Field(default=None, alias="English Description", description="Descripción en inglés")
    spanish_description: Optional[str] = Field(default=None, alias="Spanish Description", description="Descripción en español")
    
    # Metadatos adicionales
    keyStats: List[KeyStat] = Field(default_factory=list, description="Estadísticas clave")
    historicalData: List[HistoricalData] = Field(default_factory=list, description="Datos históricos")
    
    class Config:
        populate_by_name = True

# ============================================================================
# MODELO PARA HONGOS
# ============================================================================

class FungusData(BaseModel):
    """Modelo específico para datos de hongos y líquenes de Galápagos"""
    
    # Información taxonómica
    text: Optional[str] = Field(default=None, alias="Text", description="Nombre científico")
    family: Optional[str] = Field(default=None, alias="Family", description="Familia fúngica")
    genus: Optional[str] = Field(default=None, alias="Genus", description="Género")
    specific_epithtet: Optional[str] = Field(default=None, alias="Specific Epithtet", description="Epíteto específico")
    
    # Nombres comunes
    english_common_name: Optional[str] = Field(default=None, alias="English Common Name", description="Nombre común en inglés")
    spanish_common_name: Optional[str] = Field(default=None, alias="Spanish Common Name", description="Nombre común en español")
    local_name: Optional[str] = Field(default=None, alias="Local Name", description="Nombre local")
    
    # Estado de conservación
    iucn_status: Optional[str] = Field(default=None, alias="IUCN Status", description="Estado de conservación IUCN")
    
    # Distribución geográfica
    darwin: Optional[str] = Field(default=None, alias="Darwin")
    espanola: Optional[str] = Field(default=None, alias="Española")
    fernandina: Optional[str] = Field(default=None, alias="Fernandina")
    floreana: Optional[str] = Field(default=None, alias="Floreana")
    genovesa: Optional[str] = Field(default=None, alias="Genovesa")
    isabela: Optional[str] = Field(default=None, alias="Isabela")
    marchena: Optional[str] = Field(default=None, alias="Marchena")
    pinta: Optional[str] = Field(default=None, alias="Pinta")
    pinzon: Optional[str] = Field(default=None, alias="Pinzón")
    san_cristobal: Optional[str] = Field(default=None, alias="San Cristóbal")
    santa_cruz: Optional[str] = Field(default=None, alias="Santa Cruz")
    santa_fe: Optional[str] = Field(default=None, alias="Santa Fé")
    santiago: Optional[str] = Field(default=None, alias="Santiago")
    wolf: Optional[str] = Field(default=None, alias="Wolf")
    
    # Comentarios y descripciones
    spanish_comments: Optional[str] = Field(default=None, alias="Spanish Comments", description="Comentarios en español")
    distribution_comments: Optional[str] = Field(default=None, alias="Distribution Comments", description="Comentarios sobre distribución")
    spanish_distribution_comments: Optional[str] = Field(default=None, alias="Spanish Distribution Comments", description="Comentarios de distribución en español")
    english_comments: Optional[str] = Field(default=None, alias="English Comments", description="Comentarios en inglés")
    
    # Descripciones
    english_description: Optional[str] = Field(default=None, alias="English Description", description="Descripción en inglés")
    spanish_description: Optional[str] = Field(default=None, alias="Spanish Description", description="Descripción en español")
    
    # Metadatos adicionales
    keyStats: List[KeyStat] = Field(default_factory=list, description="Estadísticas clave")
    historicalData: List[HistoricalData] = Field(default_factory=list, description="Datos históricos")
    
    class Config:
        populate_by_name = True

# ============================================================================
# MODELO PARA GRUPOS ECOLÓGICOS
# ============================================================================

class EcologicalGroupData(BaseModel):
    """Modelo específico para grupos ecológicos de Galápagos"""
    
    # Información taxonómica
    text: Optional[str] = Field(default=None, alias="Text", description="Nombre del grupo ecológico")
    family: Optional[str] = Field(default=None, alias="Family", description="Familia o categoría")
    genus: Optional[str] = Field(default=None, alias="Genus", description="Género si aplica")
    specific_epithtet: Optional[str] = Field(default=None, alias="Specific Epithtet", description="Epíteto específico si aplica")
    
    # Nombres comunes
    english_common_name: Optional[str] = Field(default=None, alias="English Common Name", description="Nombre común en inglés")
    spanish_common_name: Optional[str] = Field(default=None, alias="Spanish Common Name", description="Nombre común en español")
    local_name: Optional[str] = Field(default=None, alias="Local Name", description="Nombre local")
    
    # Estado de conservación
    iucn_status: Optional[str] = Field(default=None, alias="IUCN Status", description="Estado de conservación IUCN")
    
    # Distribución geográfica
    darwin: Optional[str] = Field(default=None, alias="Darwin")
    espanola: Optional[str] = Field(default=None, alias="Española")
    fernandina: Optional[str] = Field(default=None, alias="Fernandina")
    floreana: Optional[str] = Field(default=None, alias="Floreana")
    genovesa: Optional[str] = Field(default=None, alias="Genovesa")
    isabela: Optional[str] = Field(default=None, alias="Isabela")
    marchena: Optional[str] = Field(default=None, alias="Marchena")
    pinta: Optional[str] = Field(default=None, alias="Pinta")
    pinzon: Optional[str] = Field(default=None, alias="Pinzón")
    san_cristobal: Optional[str] = Field(default=None, alias="San Cristóbal")
    santa_cruz: Optional[str] = Field(default=None, alias="Santa Cruz")
    santa_fe: Optional[str] = Field(default=None, alias="Santa Fé")
    santiago: Optional[str] = Field(default=None, alias="Santiago")
    wolf: Optional[str] = Field(default=None, alias="Wolf")
    
    # Comentarios y descripciones
    spanish_comments: Optional[str] = Field(default=None, alias="Spanish Comments", description="Comentarios en español")
    distribution_comments: Optional[str] = Field(default=None, alias="Distribution Comments", description="Comentarios sobre distribución")
    spanish_distribution_comments: Optional[str] = Field(default=None, alias="Spanish Distribution Comments", description="Comentarios de distribución en español")
    english_comments: Optional[str] = Field(default=None, alias="English Comments", description="Comentarios en inglés")
    
    # Descripciones
    english_description: Optional[str] = Field(default=None, alias="English Description", description="Descripción en inglés")
    spanish_description: Optional[str] = Field(default=None, alias="Spanish Description", description="Descripción en español")
    
    # Metadatos adicionales
    keyStats: List[KeyStat] = Field(default_factory=list, description="Estadísticas clave")
    historicalData: List[HistoricalData] = Field(default_factory=list, description="Datos históricos")
    
    class Config:
        populate_by_name = True

# ============================================================================
# MODELO GENÉRICO (Para compatibilidad)
# ============================================================================

class BiodiversityData(BaseModel):
    """Modelo genérico que puede representar cualquier organismo"""
    
    # Información taxonómica
    text: Optional[str] = Field(default=None, alias="Text", description="Nombre científico")
    family: Optional[str] = Field(default=None, alias="Family", description="Familia taxonómica")
    genus: Optional[str] = Field(default=None, alias="Genus", description="Género")
    specific_epithtet: Optional[str] = Field(default=None, alias="Specific Epithtet", description="Epíteto específico")
    
    # Nombres comunes
    english_common_name: Optional[str] = Field(default=None, alias="English Common Name", description="Nombre común en inglés")
    spanish_common_name: Optional[str] = Field(default=None, alias="Spanish Common Name", description="Nombre común en español")
    local_name: Optional[str] = Field(default=None, alias="Local Name", description="Nombre local")
    
    # Estado de conservación
    iucn_status: Optional[str] = Field(default=None, alias="IUCN Status", description="Estado de conservación IUCN")
    
    # Distribución geográfica
    darwin: Optional[str] = Field(default=None, alias="Darwin")
    espanola: Optional[str] = Field(default=None, alias="Española")
    fernandina: Optional[str] = Field(default=None, alias="Fernandina")
    floreana: Optional[str] = Field(default=None, alias="Floreana")
    genovesa: Optional[str] = Field(default=None, alias="Genovesa")
    isabela: Optional[str] = Field(default=None, alias="Isabela")
    marchena: Optional[str] = Field(default=None, alias="Marchena")
    pinta: Optional[str] = Field(default=None, alias="Pinta")
    pinzon: Optional[str] = Field(default=None, alias="Pinzón")
    san_cristobal: Optional[str] = Field(default=None, alias="San Cristóbal")
    santa_cruz: Optional[str] = Field(default=None, alias="Santa Cruz")
    santa_fe: Optional[str] = Field(default=None, alias="Santa Fé")
    santiago: Optional[str] = Field(default=None, alias="Santiago")
    wolf: Optional[str] = Field(default=None, alias="Wolf")
    
    # Comentarios y descripciones
    spanish_comments: Optional[str] = Field(default=None, alias="Spanish Comments", description="Comentarios en español")
    distribution_comments: Optional[str] = Field(default=None, alias="Distribution Comments", description="Comentarios sobre distribución")
    spanish_distribution_comments: Optional[str] = Field(default=None, alias="Spanish Distribution Comments", description="Comentarios de distribución en español")
    english_comments: Optional[str] = Field(default=None, alias="English Comments", description="Comentarios en inglés")
    
    # Descripciones
    english_description: Optional[str] = Field(default=None, alias="English Description", description="Descripción en inglés")
    spanish_description: Optional[str] = Field(default=None, alias="Spanish Description", description="Descripción en español")
    
    # Metadatos adicionales
    keyStats: List[KeyStat] = Field(default_factory=list, description="Estadísticas clave")
    historicalData: List[HistoricalData] = Field(default_factory=list, description="Datos históricos")
    
    class Config:
        populate_by_name = True





    