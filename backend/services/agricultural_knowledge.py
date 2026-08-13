"""
VARCHAS Agricultural Knowledge Layer
Authoritative plant pathology and Integrated Pest Management (IPM) guidelines
Sources: FAO IPM Standards, ICAR Plant Protection Protocols, State Agricultural Universities (TNAU/PJTSAU)
"""

from typing import Dict, Any, List, Optional

KNOWLEDGE_BASE: Dict[str, Dict[str, Any]] = {
    "Tomato Late Blight": {
        "diagnosis": "Tomato Late Blight",
        "crop": "Tomato",
        "pest_type": "Oomycete / Fungal disease (Phytophthora infestans)",
        "severity": "High",
        "symptoms": [
            "Irregular, dark water-soaked lesions on older leaves expanding rapidly in humid weather.",
            "White fungal downy growth appearing on the underside of affected leaves during high humidity.",
            "Dark brown, sunken lesions on tomato stems and green or ripe fruits."
        ],
        "recommendation": [
            "Immediately prune and safely destroy severely infected leaves and fruits; do not compost infected material.",
            "Apply contact protective fungicide spray such as Mancozeb (2.5 g/L) or Copper Oxychloride (3 g/L) during dry morning hours.",
            "In severe active outbreaks, apply systemic fungicide (Cymoxanil 8% + Mancozeb 64% @ 2 g/L) under expert guidance.",
            "Avoid overhead sprinkler irrigation; switch to root-level drip irrigation to keep canopy dry."
        ],
        "prevention": [
            "Maintain wide plant spacing (60–75 cm) to promote rapid leaf drying and air circulation.",
            "Practice 3-year crop rotation avoiding other Solanaceous crops (Potato, Brinjal, Capsicum).",
            "Apply preventive biological spray of Trichoderma harzianum or Bacillus subtilis to soil before transplanting."
        ],
        "source": "FAO Integrated Pest Management Guidelines & ICAR-IIHR Tomato Disease Protocol",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural extension officer or Krishi Vigyan Kendra (KVK)."
    },

    "Tomato Early Blight": {
        "diagnosis": "Tomato Early Blight",
        "crop": "Tomato",
        "pest_type": "Fungal disease (Alternaria solani)",
        "severity": "Moderate",
        "symptoms": [
            "Small brownish-black spots appearing on older lower leaves, developing concentric target/bullseye rings.",
            "Yellowing (chlorosis) of leaf tissue surrounding the dark lesions, leading to premature defoliation.",
            "Dark, leathery sunken spots at the stem end of fruits."
        ],
        "recommendation": [
            "Prune off lower infected leaves touching the soil surface to stop fungal splash dispersal.",
            "Apply protective foliar spray of Chlorothalonil (2 g/L) or Mancozeb 75% WP (2 g/L).",
            "Mulch the soil around the base of plants with clean straw or plastic mulch to create a splash barrier."
        ],
        "prevention": [
            "Select certified disease-tolerant hybrid varieties (e.g., Arka Rakshak, Abhinav).",
            "Ensure balanced nitrogen fertilization; avoid excessive vegetative succulence that attracts fungal spores.",
            "Follow 2-year crop rotation with non-host cereals or legumes (Maize, Groundnut)."
        ],
        "source": "ICAR-Indian Institute of Vegetable Research (IIVR) & FAO Tomato Protection Guide",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural extension officer."
    },

    "Tomato Bacterial Spot": {
        "diagnosis": "Tomato Bacterial Spot",
        "crop": "Tomato",
        "pest_type": "Bacterial infection (Xanthomonas vesicatoria)",
        "severity": "Moderate to High",
        "symptoms": [
            "Small, dark brown to black circular spots (1-3 mm) with greasy water-soaked appearance.",
            "Leaves turn yellow around spots, dry out, and drop prematurely.",
            "Rough, raised scabby dark spots on fruits."
        ],
        "recommendation": [
            "Apply Copper Hydroxide (2 g/L) combined with Streptocycline (100 ppm) during early infection stage.",
            "Strictly avoid working in or cultivating the field when the crop canopy is wet to prevent bacterial spreading.",
            "Sanitize all farm pruning shears and equipment with 10% sodium hypochlorite solution."
        ],
        "prevention": [
            "Use certified pathogen-free seeds treated with hot water (50°C for 25 minutes) or bio-agents.",
            "Ensure well-drained field beds and avoid overhead irrigation."
        ],
        "source": "ICAR-IIVR Vegetable Health Manual & Extension Agronomy Handbook",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    },

    "Tomato Yellow Leaf Curl Virus": {
        "diagnosis": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "crop": "Tomato",
        "pest_type": "Viral disease (Begomovirus, vectored by Whiteflies)",
        "severity": "High",
        "symptoms": [
            "Upward cupping and curling of young leaflets with prominent yellowing of leaf margins.",
            "Severe plant stunting, shortened internodes, and bushy appearance.",
            "Heavy reduction in flower setting and fruit production."
        ],
        "recommendation": [
            "Rogue out and bury severely infected stunted plants immediately to remove virus reservoirs.",
            "Control the whitefly vector (Bemisia tabaci) by installing yellow sticky traps (15–20 traps/acre).",
            "Foliar spray with Neem oil (5 ml/L) or systemic insecticide (Imidacloprid 17.8 SL @ 0.5 ml/L) during early vegetative phase."
        ],
        "prevention": [
            "Grow 2 rows of barrier crops (Maize or Sorghum) around the tomato field border to block whitefly drift.",
            "Use reflective silver mulching in nursery and open fields to repel whiteflies."
        ],
        "source": "ICAR-National Research Centre for Integrated Pest Management (NCIPM)",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    },

    "Tomato Healthy": {
        "diagnosis": "Tomato Healthy",
        "crop": "Tomato",
        "pest_type": "Healthy Plant Foliage",
        "severity": "None",
        "symptoms": [
            "Vibrant, uniform green foliage with clear leaf margins.",
            "No necrotic lesions, yellowing, or viral distortion present.",
            "Stout stems and normal flowering/fruiting vigor."
        ],
        "recommendation": [
            "No disease treatment required. Continue regular scheduled irrigation and balanced nutrition.",
            "Maintain routine weekly field scouting to catch any initial pest incidence early."
        ],
        "prevention": [
            "Apply prophylactic bio-formulation (Neem oil 3000 ppm @ 3 ml/L) every 15 days.",
            "Ensure balanced N-P-K (120:60:60 kg/ha) with micronutrient foliar spray (Zinc, Boron) at flowering."
        ],
        "source": "ICAR Good Agricultural Practices (GAP) for Solanaceous Crops",
        "warning": "AI-assisted identification. Maintain regular agronomic field monitoring."
    },

    "Potato Late Blight": {
        "diagnosis": "Potato Late Blight",
        "crop": "Potato",
        "pest_type": "Oomycete / Fungal disease (Phytophthora infestans)",
        "severity": "High",
        "symptoms": [
            "Rapidly enlarging water-soaked blackish-brown spots on leaf tips and margins.",
            "White mildew ring visible on leaf undersides during cool, fog-laden or cloudy mornings.",
            "Tubers exhibit brownish-purple skin discoloration with dry granular rot beneath."
        ],
        "recommendation": [
            "Spray systemic fungicides (Dimethomorph 50% WP @ 1 g/L or Metalaxyl-Mancozeb @ 2.5 g/L) immediately upon first symptom.",
            "Perform proper soil earthing-up (ridging) to cover exposed tubers from spore rain wash."
        ],
        "prevention": [
            "Plant only certified disease-free seed tubers from verified cold stores.",
            "Eliminate cull piles and volunteer potato plants around field boundaries."
        ],
        "source": "ICAR-Central Potato Research Institute (CPRI) Disease Advisory",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    },

    "Potato Early Blight": {
        "diagnosis": "Potato Early Blight",
        "crop": "Potato",
        "pest_type": "Fungal disease (Alternaria solani)",
        "severity": "Moderate",
        "symptoms": [
            "Brown angular spots with concentric target rings on lower mature leaves.",
            "Leaf tissue turns yellow and curls as infection progresses."
        ],
        "recommendation": [
            "Spray Mancozeb (2.5 g/L) or Azoxystrobin (1 ml/L) targeting both upper and lower leaf surfaces.",
            "Ensure consistent soil moisture to prevent plant moisture stress."
        ],
        "prevention": [
            "Rotate crops with non-solanaceous crops such as Wheat or Mustard.",
            "Avoid overhead irrigation during evening hours."
        ],
        "source": "ICAR-CPRI Integrated Disease Management Guidelines",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    },

    "Potato Healthy": {
        "diagnosis": "Potato Healthy",
        "crop": "Potato",
        "pest_type": "Healthy Plant Foliage",
        "severity": "None",
        "symptoms": [
            "Robust green canopy with uniform leaf expansion.",
            "Clean stems with no necrotic lesions or tuber rot signs."
        ],
        "recommendation": [
            "Maintain timely irrigation intervals and proper ridging.",
            "Keep soil well-aerated and scout for aphids periodically."
        ],
        "prevention": [
            "Maintain balanced potash application for enhanced tuber quality and skin strength."
        ],
        "source": "ICAR-CPRI GAP Guidelines",
        "warning": "AI-assisted identification."
    },

    "Corn (Maize) Common Rust": {
        "diagnosis": "Corn (Maize) Common Rust",
        "crop": "Maize",
        "pest_type": "Fungal disease (Puccinia sorghi)",
        "severity": "Moderate",
        "symptoms": [
            "Small, powdery golden-brown to cinnamon-brown pustules scattered across both upper and lower leaf surfaces.",
            "Pustules rupture epidermal tissue, releasing powdery spores that smudge on fingers.",
            "Severe infection leads to leaf chlorosis and premature drying."
        ],
        "recommendation": [
            "Foliar application of Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1 ml/L or Propiconazole 25% EC @ 1 ml/L if rust appears before silking.",
            "Ensure adequate potassium nutrition to enhance natural plant defense against fungal penetration."
        ],
        "prevention": [
            "Sow certified rust-resistant hybrid varieties suited for your agro-climatic zone.",
            "Plant early in the season to escape peak airborne spore buildup."
        ],
        "source": "ICAR-Indian Institute of Maize Research (IIMR) Crop Protection Portal",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    },

    "Corn (Maize) Northern Leaf Blight": {
        "diagnosis": "Corn (Maize) Northern Leaf Blight",
        "crop": "Maize",
        "pest_type": "Fungal disease (Exserohilum turcicum)",
        "severity": "Moderate to High",
        "symptoms": [
            "Elongated, cigar-shaped grayish-green to tan lesions (2.5 to 15 cm long) parallel to leaf veins.",
            "Lesions coalesce, causing extensive foliar blight resembling drought scorch."
        ],
        "recommendation": [
            "Spray Mancozeb 75% WP @ 2.5 g/L or Pyraclostrobin 20% WG @ 1 g/L upon initial lesion observation.",
            "Deep plow fields post-harvest to bury fungal residue."
        ],
        "prevention": [
            "Practice 2-year crop rotation with non-graminaceous crops (Soybean, Groundnut).",
            "Use treated hybrid seed lines."
        ],
        "source": "ICAR-IIMR Disease Management Manual",
        "warning": "AI-assisted identification. Confirm uncertain cases with an agricultural expert."
    },

    "Corn (Maize) Healthy": {
        "diagnosis": "Corn (Maize) Healthy",
        "crop": "Maize",
        "pest_type": "Healthy Plant Foliage",
        "severity": "None",
        "symptoms": [
            "Vigorous dark green elongated leaves with clean parallel venation.",
            "Strong stalk development with no fungal pustules or caterpillar boring holes."
        ],
        "recommendation": [
            "Maintain split nitrogen application (basal, knee-high, and tasseling stages).",
            "Monitor periodically for Fall Armyworm (Spodoptera frugiperda) whorl damage."
        ],
        "prevention": [
            "Install pheromone traps (4 traps/acre) for continuous insect pest monitoring."
        ],
        "source": "ICAR-IIMR Best Management Practices",
        "warning": "AI-assisted identification."
    },

    "Cotton Bacterial Blight": {
        "diagnosis": "Cotton Bacterial Blight",
        "crop": "Cotton",
        "pest_type": "Bacterial infection (Xanthomonas citri pv. malvacearum)",
        "severity": "Moderate to High",
        "symptoms": [
            "Angular, water-soaked leaf spots bounded by small leaf veinlets (Angular Leaf Spot phase).",
            "Blackish-brown lesions along main leaf veins (Black Arm phase) and water-soaked spots on developing bolls."
        ],
        "recommendation": [
            "Foliar spray with Copper Oxychloride (2.5 g/L) + Streptocycline (100 ppm) at 12–15 day intervals.",
            "Avoid excessive overhead irrigation and refrain from inter-cultivation when foliage is damp."
        ],
        "prevention": [
            "Acid-delint seed treatment with concentrated sulfuric acid (100 ml/kg seed) followed by fungicide-antibiotic slurry.",
            "Maintain balanced N-P-K fertilizer ratio; avoid excess nitrogen that stimulates soft succulent tissue."
        ],
        "source": "ICAR-Central Institute for Cotton Research (CICR) Advisory",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    },

    "Cotton Healthy": {
        "diagnosis": "Cotton Healthy",
        "crop": "Cotton",
        "pest_type": "Healthy Plant Foliage",
        "severity": "None",
        "symptoms": [
            "Well-formed lobed green leaves without angular vein spots or leaf curl distortion.",
            "Clean square formation and healthy boll retention."
        ],
        "recommendation": [
            "Continue regular scouting for sucking pests (Jassids, Thrips, Whiteflies).",
            "Maintain timely square and boll nutrient sprays (Planofix, 19:19:19)."
        ],
        "prevention": [
            "Install yellow and blue sticky traps for early pest detection."
        ],
        "source": "ICAR-CICR Crop Management Guide",
        "warning": "AI-assisted identification."
    },

    "Apple Scab": {
        "diagnosis": "Apple Scab",
        "crop": "Apple",
        "pest_type": "Fungal disease (Venturia inaequalis)",
        "severity": "High",
        "symptoms": [
            "Olive-green to dull velvety black spots on leaf surfaces and young fruitlets.",
            "Infected leaves twist, pucker, and fall prematurely; fruits develop scabby cracked lesions."
        ],
        "recommendation": [
            "Spray Captan 50% WP @ 2.5 g/L or Difenoconazole 25% EC @ 0.5 ml/L during pink bud and petal fall stages.",
            "Collect and destroy fallen leaf litter beneath the tree canopy to eliminate overwintering ascocarps."
        ],
        "prevention": [
            "Prune tree canopy annually to facilitate sunlight penetration and quick canopy aeration.",
            "Apply urea 5% spray to orchard floor after autumn leaf fall to accelerate leaf decomposition."
        ],
        "source": "FAO Orchard Protection Guidelines & ICAR-CITH Advisory",
        "warning": "AI-assisted identification. Confirm uncertain cases with an agricultural expert."
    },

    "Grape Black Rot": {
        "diagnosis": "Grape Black Rot",
        "crop": "Grape",
        "pest_type": "Fungal disease (Guignardia bidwellii)",
        "severity": "Moderate to High",
        "symptoms": [
            "Small, circular reddish-brown spots on leaves surrounded by dark margins with tiny black pimple-like pycnidia.",
            "Berries turn brown, shrivel, and transform into hard, black, wrinkled mummies."
        ],
        "recommendation": [
            "Spray Mancozeb (2.5 g/L) or Kresoxim-methyl 44.3% SC @ 0.7 ml/L from early shoot growth until veraison.",
            "Prune and remove all mummified berries and infected canes during dormant pruning."
        ],
        "prevention": [
            "Canopy shoot thinning to maximize aeration and reduce morning dew persistence.",
            "Sanitize vineyard floors by removing all cane trimmings."
        ],
        "source": "ICAR-National Research Centre for Grapes (NRCG) Disease Protocol",
        "warning": "AI-assisted identification. Confirm uncertain cases with an agricultural expert."
    },

    "Healthy Crop Foliage": {
        "diagnosis": "Healthy Crop Foliage",
        "crop": "General Crop",
        "pest_type": "Healthy Plant Foliage",
        "severity": "None",
        "symptoms": [
            "Uniform chlorophyll green pigmentation across the leaf lamina.",
            "No necrotic lesions, viral mosaic discoloration, or fungal sporulation observed."
        ],
        "recommendation": [
            "The plant appears healthy! Maintain recommended soil moisture and scheduled crop nutrition.",
            "Continue periodic scouting every 7–10 days to monitor for early insect or fungal incidence."
        ],
        "prevention": [
            "Adhere to Integrated Pest Management (IPM) protocols and balanced macro/micronutrient management."
        ],
        "source": "FAO General Crop Health & Agricultural Extension Standards",
        "warning": "AI-assisted identification. Keep regular field observations."
    }
}


def get_agricultural_knowledge(diagnosis_key: str, crop_hint: Optional[str] = None) -> Dict[str, Any]:
    """
    Retrieves authoritative agronomic data for a recognized diagnosis.
    Provides verified fallback if exact key is not found in database.
    """
    # 1. Exact Match
    if diagnosis_key in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[diagnosis_key]

    # 2. Case-insensitive / partial match
    diag_lower = diagnosis_key.lower()
    for key, data in KNOWLEDGE_BASE.items():
        if key.lower() == diag_lower or key.lower() in diag_lower:
            return data

    # Check for keyword matches (e.g. "late blight", "early blight", "rust", "bacterial spot", "healthy")
    for key, data in KNOWLEDGE_BASE.items():
        if "late blight" in diag_lower and "late blight" in key.lower():
            return data
        if "early blight" in diag_lower and "early blight" in key.lower():
            return data
        if "rust" in diag_lower and "rust" in key.lower():
            return data
        if "healthy" in diag_lower and "healthy" in key.lower():
            return data

    # 3. Fallback for unlisted condition
    crop_name = crop_hint if crop_hint else "General Crop"
    return {
        "diagnosis": diagnosis_key,
        "crop": crop_name,
        "pest_type": "Plant Pathology / Pest Condition",
        "severity": "Moderate",
        "symptoms": [
            "Visible foliar discoloration, chlorosis, or necrotic spotting on plant tissue."
        ],
        "recommendation": [
            "Isolate the affected plants and inspect surrounding crop rows for similar symptoms.",
            "Avoid overhead irrigation to minimize leaf wetness duration.",
            "Consult your nearest Krishi Vigyan Kendra (KVK) or agricultural extension officer with a physical plant sample for laboratory verification."
        ],
        "prevention": [
            "Practice crop rotation and field sanitation.",
            "Apply neem-based organic bio-protectants during early growth stages."
        ],
        "source": "FAO Integrated Pest Management & Agricultural Extension Protocols",
        "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    }
