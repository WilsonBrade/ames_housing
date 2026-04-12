# Rapport d'analyse sur la base de donnée **ames housing** 

## **Introduction**
Le logement constitue l’un des principaux postes de dépense des ménages et reflète, de manière indirecte, leur niveau de revenu et de bien-être économique. En l’absence d’informations directes sur les revenus, les caractéristiques du logement peuvent être mobilisées comme des proxys du niveau de vie.

Cette étude s’appuie sur la base de données Ames Housing, qui recense un ensemble détaillé de caractéristiques structurelles, qualitatives et financières des logements de la ville d’Ames (Iowa, États-Unis).
L’objectif est d’analyser la relation entre revenu et dépense des ménages, d’identifier les inégalités économiques et d’en proposer une interprétation à la lumière de la théorie économique du ménage.

## **Méthodologie**
### **Données**
La base Ames Housing contient plusieurs milliers d’observations décrivant des logements à travers des variables quantitatives (prix, surfaces, nombre de pièces) et qualitatives (qualité, quartier, type de logement). Le prix de vente du logement est utilisé comme indicateur central de la valeur économique du bien.

### **Construction des indicateurs**
En l’absence de revenu observé, deux indicateurs synthétiques ont été construits :
* **Indicateur de revenu** : basé sur le prix de vente du logement, la surface habitable et la qualité globale du bien, normalisés à l'aide d'une méthode Min Max afin de les rendre comparables et associables
* **Indicateur de dépense** : basé sur les caractéristiques reflétatn l'effort d'entretient des équiments de la maison (garage, piscine, sous-sol)

C'est indicateurs permettent d'approcher respectivement la capacité économique des ménages et leur niveau de dépense 

### **Traitements des données** 
Les valeurs manquatnes ont été traitées par suppression ou imputation lorsque cela était pertinent. Les valeurs aberrantes ont été identifiées à l'aide de visualisation et conservées lorqu'elles correspondaient à des situations économiquemement plausibles 

### **Resultats** 
L’analyse descriptive met en évidence une forte asymétrie dans la distribution du revenu synthétique, indiquant que la majorité des ménages se situent à un niveau de vie modéré tandis qu’une minorité concentre des niveaux de revenu élevés.

Le nuage de points entre l’indicateur de revenu et l’indicateur de dépense révèle une relation positive marquée : les ménages disposant d’un revenu plus élevé tendent à consacrer davantage de ressources au logement. Cette relation confirme le rôle du logement comme principal poste de dépense et comme révélateur du niveau de vie.

L’analyse par quartier montre par ailleurs des disparités spatiales significatives. Certains quartiers concentrent des ménages à revenu et dépenses élevés, suggérant une segmentation résidentielle et des inégalités économiques territoriales.

### **Discussion**
Les résultats sont cohérents avec la théorie économique du ménage, selon laquelle le logement est un bien normal dont la consommation augmente avec le revenu. L’hétérogénéité observée entre ménages à revenu comparable traduit des préférences différentes, des contraintes spécifiques ou des choix résidentiels distincts.

Toutefois, cette analyse présente plusieurs limites. L’absence de revenu observé impose le recours à des proxys, ce qui peut introduire un biais d’interprétation. La base de données concerne principalement des ménages propriétaires ou des transactions immobilières, ce qui peut engendrer un biais de sélection et limiter la généralisation des résultats. Enfin, l’analyse repose sur des hypothèses implicites de comparabilité des ménages et d’homogénéité des conditions de marché.

### **Conclusion**
Cette étude montre que les données immobilières peuvent être utilisées de manière pertinente pour analyser le niveau de vie et les dépenses des ménages. La relation positive entre revenu synthétique et dépense de logement met en évidence le rôle central du logement dans l’évaluation du bien-être économique et des inégalités.

Les résultats soulignent également que ces inégalités sont à la fois individuelles et spatiales, le quartier de résidence constituant un déterminant indirect du niveau de vie.
Des extensions futures pourraient intégrer des données sur les revenus, la composition des ménages ou recourir à des méthodes économétriques afin d’approfondir l’analyse des déterminants des inégalités économiques.