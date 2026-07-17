from sklearn.preprocessing import LabelEncoder

CROP_INSIGHTS = {
    "rice": {
        "best_season": "Kharif (Monsoon)",
        "soil_type": "Clayey loam",
        "water_requirement": "High",
        "fertilizer_recommendation": "NPK with more nitrogen, apply urea and DAP.",
        "growth_duration": "100-150 days",
        "harvesting_tips": "Harvest when grains are firm and less than 20% moisture.",
        "pest_management": "Watch for stem borer and blast; use integrated pest management.",
    },
    "maize": {
        "best_season": "Kharif or Rabi",
        "soil_type": "Loamy soil",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Apply balanced NPK with zinc if needed.",
        "growth_duration": "90-120 days",
        "harvesting_tips": "Harvest when kernels are firm and milk line reaches base.",
        "pest_management": "Monitor for stem borers and fall armyworm.",
    },
    "chickpea": {
        "best_season": "Rabi",
        "soil_type": "Well drained loam",
        "water_requirement": "Low to moderate",
        "fertilizer_recommendation": "Use phosphate-rich fertilizer for good pod set.",
        "growth_duration": "90-120 days",
        "harvesting_tips": "Harvest when pods are dry but before shattering.",
        "pest_management": "Control pod borer and aphids with botanical sprays.",
    },
    "kidneybeans": {
        "best_season": "Rabi",
        "soil_type": "Loamy to sandy loam",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Apply balanced NPK and potassium fertilizer.",
        "growth_duration": "120-140 days",
        "harvesting_tips": "Leave pods to dry on plant before harvest.",
        "pest_management": "Prevent bacterial blight and pod borer.",
    },
    "pigeonpeas": {
        "best_season": "Kharif",
        "soil_type": "Well drained loam",
        "water_requirement": "Low",
        "fertilizer_recommendation": "Keep nitrogen low and add phosphorus.",
        "growth_duration": "150-180 days",
        "harvesting_tips": "Harvest when pods are mature and seeds are hard.",
        "pest_management": "Monitor for pod borers and leaf hoppers.",
    },
    "mothbeans": {
        "best_season": "Kharif",
        "soil_type": "Light sandy loam",
        "water_requirement": "Low",
        "fertilizer_recommendation": "Minimal nitrogen; focus on phosphorus and potassium.",
        "growth_duration": "60-75 days",
        "harvesting_tips": "Harvest before pods split open.",
        "pest_management": "Use crop rotation and natural predators.",
    },
    "mungbean": {
        "best_season": "Kharif/Rabi",
        "soil_type": "Loam",
        "water_requirement": "Low to moderate",
        "fertilizer_recommendation": "Add moderate nitrogen and phosphorus.",
        "growth_duration": "60-90 days",
        "harvesting_tips": "Harvest when pods are yellow and dry.",
        "pest_management": "Watch for aphids and whitefly.",
    },
    "blackgram": {
        "best_season": "Kharif",
        "soil_type": "Loamy soil",
        "water_requirement": "Low",
        "fertilizer_recommendation": "Use phosphorus and small nitrogen dose.",
        "growth_duration": "70-90 days",
        "harvesting_tips": "Harvest at full maturity and when leaves begin to dry.",
        "pest_management": "Control bean fly and leaf miner.",
    },
    "lentil": {
        "best_season": "Rabi",
        "soil_type": "Clay loam",
        "water_requirement": "Low",
        "fertilizer_recommendation": "Add phosphorus and potash with low nitrogen.",
        "growth_duration": "90-120 days",
        "harvesting_tips": "Harvest when pods are brown and dry.",
        "pest_management": "Monitor for weevils and foliar diseases.",
    },
    "pomegranate": {
        "best_season": "Summer/rainy planting",
        "soil_type": "Loamy soil with good drainage",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Use potash-rich fertilizer for fruit quality.",
        "growth_duration": "12-18 months to first harvest",
        "harvesting_tips": "Harvest when skin turns deep color and arils are juicy.",
        "pest_management": "Protect from fruit borer and aphids.",
    },
    "banana": {
        "best_season": "All year with irrigation",
        "soil_type": "Rich loam",
        "water_requirement": "High",
        "fertilizer_recommendation": "Frequent NPK feeding with magnesium.",
        "growth_duration": "9-12 months",
        "harvesting_tips": "Harvest when fruit starts to fill and has a golden tint.",
        "pest_management": "Use sanitation and traps against nematodes and weevils.",
    },
    "mango": {
        "best_season": "Summer",
        "soil_type": "Loamy to sandy loam",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Apply nitrogen before flowering and K after fruit set.",
        "growth_duration": "3-5 years in orchard stage",
        "harvesting_tips": "Harvest when fruit color and aroma are ripe.",
        "pest_management": "Monitor for fruit fly and powdery mildew.",
    },
    "grapes": {
        "best_season": "Spring",
        "soil_type": "Loam with good drainage",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Use balanced NPK with micronutrients.",
        "growth_duration": "8-10 months to first harvest",
        "harvesting_tips": "Harvest when sugar content and berry firmness are optimal.",
        "pest_management": "Control powdery mildew and birds.",
    },
    "watermelon": {
        "best_season": "Summer",
        "soil_type": "Sandy loam",
        "water_requirement": "High",
        "fertilizer_recommendation": "Apply nitrogen early and potassium later.",
        "growth_duration": "70-90 days",
        "harvesting_tips": "Harvest when fruit sounds hollow and tendrils brown.",
        "pest_management": "Watch for fruit flies and aphids.",
    },
    "muskmelon": {
        "best_season": "Summer",
        "soil_type": "Sandy loam",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Use calcium and potassium-rich fertilizer.",
        "growth_duration": "70-90 days",
        "harvesting_tips": "Harvest when fruit aroma and netting develop.",
        "pest_management": "Control aphids and powdery mildew.",
    },
    "apple": {
        "best_season": "Spring planting",
        "soil_type": "Loamy soil with good drainage",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Apply nitrogen in early spring and potash in summer.",
        "growth_duration": "1-2 years for young trees",
        "harvesting_tips": "Harvest when fruit skin color and firmness are balanced.",
        "pest_management": "Manage codling moth and apple scab.",
    },
    "orange": {
        "best_season": "Spring",
        "soil_type": "Loamy soil",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Use nitrogen-rich fertilizer with micronutrients.",
        "growth_duration": "2-3 years for production",
        "harvesting_tips": "Harvest when color and sweetness are ideal.",
        "pest_management": "Prevent fruit flies and citrus canker.",
    },
    "papaya": {
        "best_season": "Warm season",
        "soil_type": "Sandy loam",
        "water_requirement": "High",
        "fertilizer_recommendation": "Apply regular NPK with magnesium.",
        "growth_duration": "6-12 months",
        "harvesting_tips": "Harvest when fruit begins to turn yellow.",
        "pest_management": "Protect against fruit flies and root rot.",
    },
    "coconut": {
        "best_season": "Year-round",
        "soil_type": "Sandy loam with good drainage",
        "water_requirement": "High",
        "fertilizer_recommendation": "Use potassium-rich fertilizer and organic matter.",
        "growth_duration": "3-5 years for nut production",
        "harvesting_tips": "Harvest at the correct maturity stage for use.",
        "pest_management": "Monitor for rhinoceros beetle and bud rot.",
    },
    "cotton": {
        "best_season": "Kharif",
        "soil_type": "Loam",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Use nitrogen in early growth and potash later.",
        "growth_duration": "150-180 days",
        "harvesting_tips": "Harvest when bolls are fully opened.",
        "pest_management": "Monitor bollworms and aphids.",
    },
    "jute": {
        "best_season": "Kharif",
        "soil_type": "Alluvial clay loam",
        "water_requirement": "High",
        "fertilizer_recommendation": "Use nitrogen and potash carefully.",
        "growth_duration": "100-120 days",
        "harvesting_tips": "Harvest before flowering and when stems are tender.",
        "pest_management": "Watch for semilooper and stem rot.",
    },
    "coffee": {
        "best_season": "Rainy season",
        "soil_type": "Loamy soil with organic matter",
        "water_requirement": "Moderate",
        "fertilizer_recommendation": "Use balanced NPK and mulch regularly.",
        "growth_duration": "2-3 years to first harvest",
        "harvesting_tips": "Harvest ripe cherries selectively.",
        "pest_management": "Manage berry borer and leaf rust.",
    },
}

CROP_ICONS = {
    "rice": "🌾",
    "maize": "🌽",
    "chickpea": "🥜",
    "kidneybeans": "🫘",
    "pigeonpeas": "🌱",
    "mothbeans": "🌿",
    "mungbean": "🍈",
    "blackgram": "🟤",
    "lentil": "🍲",
    "pomegranate": "🍎",
    "banana": "🍌",
    "mango": "🥭",
    "grapes": "🍇",
    "watermelon": "🍉",
    "muskmelon": "🍈",
    "apple": "🍏",
    "orange": "🍊",
    "papaya": "🍍",
    "coconut": "🥥",
    "cotton": "🧵",
    "jute": "🌾",
    "coffee": "☕",
}


def get_crop_guidance(crop_name):
    if not crop_name:
        return None
    key = crop_name.strip().lower()
    return CROP_INSIGHTS.get(key)


def get_crop_icon(crop_name):
    return CROP_ICONS.get(crop_name.strip().lower(), "🌾")


def format_confidence(confidence):
    if confidence is None:
        return "N/A"
    return f"{confidence * 100:.1f}%"


def format_date(value):
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return str(value)


def load_sample_insights():
    return {
        "best_season": "Seasonal guidance not available.",
        "soil_type": "Soil recommendation not available.",
        "water_requirement": "Water guidance not available.",
        "fertilizer_recommendation": "Fertilizer guidance not available.",
        "growth_duration": "Growth duration not available.",
        "harvesting_tips": "Harvesting guidance not available.",
        "pest_management": "Pest management guidance not available.",
    }
