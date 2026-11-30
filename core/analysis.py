
# ============================================================
# ASTROVEDA - ADVANCED NUMEROLOGY ANALYSIS ENGINE
# File: core/analysis.py
# ============================================================

from datetime import datetime
from core.numerology import (
    calculate_numerology,
    generate_client_report,
    get_quick_summary
)

from core.lo_shu import (
    analyze_lo_shu_grid,
    generate_lo_shu_report,
    get_lo_shu_summary,
    generate_advanced_lo_shu
_analysis,
    generate_missing_number_report
)

from core.remedies import (
    get_remedies,
    generate_remedy_report,
    generate_combined_remedies
)

from core.compatibility import (
    get_compatibility_score,
    compare_personalities,
    analyze_relationship,
    generate_compatibility_report,
    get_compatibility_summary
)

from core.name_numerology import (
    calculate_pythagorean_name,
    calculate_chaldean_name,
    generate_name_analysis,
    generate_name_report,
    validate_name
)

from core.numerology import (
    calculate_mulank,
    calculate_bhagyank
)
# ============================================================
# 1. MULANK MEANINGS
# ============================================================

MULANK_MEANINGS = {
    1: "Leadership, independence and initiative.",
    2: "Cooperation, sensitivity and diplomacy.",
    3: "Creativity, communication and expression.",
    4: "Discipline, planning and practical thinking.",
    5: "Adaptability, curiosity and freedom.",
    6: "Responsibility, harmony and relationships.",
    7: "Research, reflection and spiritual curiosity.",
    8: "Ambition, management and determination.",
    9: "Courage, compassion and humanitarian spirit."
}


# ============================================================
# 2. BHAGYANK / LIFE PATH MEANINGS
# ============================================================

BHAGYANK_MEANINGS = {
    1: "नेतृत्व, आत्मनिर्भरता और अपनी पहचान स्थापित करने का जीवन मार्ग।",
    2: "सहयोग, संवेदनशीलता, कूटनीति और संबंधों के माध्यम से आगे बढ़ने का मार्ग।",
    3: "रचनात्मकता, ज्ञान, अभिव्यक्ति और सामाजिक प्रभाव का जीवन मार्ग।",
    4: "अनुशासन, परिश्रम, व्यवस्था और मजबूत आधार बनाने का मार्ग।",
    5: "परिवर्तन, स्वतंत्रता, अनुभव और नए अवसरों की खोज का मार्ग।",
    6: "परिवार, प्रेम, जिम्मेदारी, सेवा और सामंजस्य का जीवन मार्ग।",
    7: "आत्मचिंतन, शोध, ज्ञान और आध्यात्मिक खोज का मार्ग।",
    8: "कर्म, प्रबंधन, महत्वाकांक्षा और जिम्मेदारी का जीवन मार्ग।",
    9: "मानवता, सेवा, उदारता और व्यापक दृष्टिकोण का जीवन मार्ग।",
    11: "अंतर्ज्ञान, प्रेरणा, आदर्शवाद और उच्च विचारों का विशेष जीवन मार्ग।",
    22: "बड़े विचारों को व्यावहारिक रूप देने और स्थायी निर्माण का विशेष जीवन मार्ग।",
    33: "करुणा, मार्गदर्शन, सेवा और ज्ञान साझा करने का विशेष जीवन मार्ग।"
}


# ============================================================
# 3. DETAILED NUMBER PROFILES
# ============================================================

NUMBER_PROFILES = {

    1: {
        "name": "सूर्य प्रधान अंक",
        "personality": "आपके व्यक्तित्व में आत्मविश्वास, स्वतंत्र विचार, नेतृत्व क्षमता और अपनी अलग पहचान बनाने की इच्छा प्रमुख रहती है। आप अपने निर्णय स्वयं लेना पसंद करते हैं और जीवन में आगे बढ़ने के लिए पहल करने का स्वभाव रखते हैं।",
        "strengths": [
            "नेतृत्व और निर्णय लेने की क्षमता",
            "आत्मविश्वास और महत्वाकांक्षा",
            "नई शुरुआत करने का साहस",
            "स्वतंत्र सोच और मौलिक विचार",
            "लक्ष्य के प्रति समर्पण"
        ],
        "challenges": [
            "कभी-कभी अधिक आत्मनिर्भर हो जाना",
            "दूसरों की सलाह स्वीकार करने में कठिनाई",
            "अधीरता और जल्दी परिणाम पाने की इच्छा",
            "अपनी बात पर अधिक अड़े रहना"
        ],
        "career": "प्रबंधन, प्रशासन, उद्यमिता, नेतृत्व, सरकारी सेवाएँ, व्यवसाय, राजनीति, स्वतंत्र कार्य और निर्णय लेने वाले पद आपके स्वभाव के अनुकूल हो सकते हैं।",
        "money": "आर्थिक मामलों में स्वतंत्र निर्णय लेने की प्रवृत्ति रहती है। दीर्घकालीन योजना, नियमित बचत और जोखिम का आकलन आर्थिक स्थिरता के लिए उपयोगी रहेंगे।",
        "relationship": "आप संबंधों में सम्मान, विश्वास और स्वतंत्रता को महत्व देते हैं। भावनाओं को व्यक्त करने और साथी की राय को समान महत्व देने से संबंधों में मधुरता बढ़ती है।",
        "life_advice": "नेतृत्व के साथ विनम्रता और धैर्य बनाए रखें। दूसरों की क्षमताओं को भी महत्व दें।"
    },

    2: {
        "name": "चंद्र प्रधान अंक",
        "personality": "आपका स्वभाव संवेदनशील, सहयोगी, कल्पनाशील और भावनात्मक समझ से युक्त हो सकता है। आप लोगों की भावनाओं को समझने तथा संबंधों में संतुलन बनाए रखने का प्रयास करते हैं।",
        "strengths": [
            "सहयोग और सामंजस्य की भावना",
            "भावनात्मक समझ",
            "कल्पनाशीलता और रचनात्मकता",
            "कूटनीतिक व्यवहार",
            "धैर्यपूर्वक सुनने की क्षमता"
        ],
        "challenges": [
            "अधिक संवेदनशील हो जाना",
            "निर्णय लेने में संकोच",
            "दूसरों की राय से प्रभावित होना",
            "भावनात्मक उतार-चढ़ाव"
        ],
        "career": "काउंसलिंग, शिक्षण, कला, लेखन, मानव संसाधन, जनसंपर्क, डिजाइन, सेवा और सहयोग आधारित कार्य अनुकूल हो सकते हैं।",
        "money": "आर्थिक निर्णयों में भावनाओं के स्थान पर स्पष्ट योजना अपनाना लाभदायक रहेगा। नियमित बचत और सोच-समझकर निवेश पर ध्यान दें।",
        "relationship": "आप प्रेम, अपनापन और भावनात्मक सुरक्षा को महत्व देते हैं। अपनी अपेक्षाएँ स्पष्ट रखना और आत्मसम्मान बनाए रखना आवश्यक है।",
        "life_advice": "संवेदनशीलता आपकी विशेषता है। इसके साथ आत्मविश्वास और निर्णय लेने की क्षमता विकसित करें।"
    },

    3: {
        "name": "गुरु प्रधान अंक",
        "personality": "आपके स्वभाव में ज्ञान, रचनात्मकता, अभिव्यक्ति, उत्साह और सीखने की इच्छा प्रमुख हो सकती है। आप अपने विचारों से दूसरों को प्रभावित करने और जीवन में विस्तार पाने की आकांक्षा रखते हैं।",
        "strengths": [
            "ज्ञान प्राप्त करने की रुचि",
            "प्रभावशाली संवाद क्षमता",
            "रचनात्मक अभिव्यक्ति",
            "आशावादी दृष्टिकोण",
            "मार्गदर्शन और शिक्षण की क्षमता"
        ],
        "challenges": [
            "एक साथ कई कार्य शुरू करना",
            "निरंतरता में कमी",
            "अधिक अपेक्षाएँ रखना",
            "कभी-कभी बातों में अधिक विस्तार"
        ],
        "career": "शिक्षा, लेखन, मीडिया, वक्तृत्व, प्रशिक्षण, परामर्श, प्रबंधन, रचनात्मक व्यवसाय और ज्ञान आधारित क्षेत्रों में संभावनाएँ बन सकती हैं।",
        "money": "ज्ञान और कौशल के माध्यम से आर्थिक प्रगति की दिशा बन सकती है। खर्चों पर नियंत्रण और योजनाबद्ध बचत महत्वपूर्ण रहेगी।",
        "relationship": "आप संबंधों में संवाद, सम्मान और सकारात्मकता पसंद करते हैं। साथी को पर्याप्त समय देना और भावनात्मक पक्ष समझना लाभदायक रहेगा।",
        "life_advice": "ज्ञान और प्रतिभा को नियमित कर्म तथा अनुशासन के साथ जोड़ें। अधूरे कार्यों को पूरा करने की आदत विकसित करें।"
    },

    4: {
        "name": "राहु प्रधान अंक",
        "personality": "आपके व्यक्तित्व में व्यावहारिकता, संगठन क्षमता, मेहनत और अलग ढंग से सोचने की प्रवृत्ति हो सकती है। आप व्यवस्थित तरीके से काम करना और ठोस परिणाम प्राप्त करना पसंद करते हैं।",
        "strengths": [
            "अनुशासन और परिश्रम",
            "व्यावहारिक सोच",
            "योजना और संगठन क्षमता",
            "समस्याओं का विश्लेषण",
            "जिम्मेदारी निभाने की क्षमता"
        ],
        "challenges": [
            "परिवर्तन स्वीकार करने में कठिनाई",
            "कभी-कभी कठोर दृष्टिकोण",
            "अधिक सोच-विचार",
            "अपेक्षित परिणाम में देरी से निराशा"
        ],
        "career": "तकनीकी क्षेत्र, इंजीनियरिंग, निर्माण, प्रशासन, अनुसंधान, प्रबंधन, योजना, संचालन और व्यवस्थित व्यवसाय अनुकूल हो सकते हैं।",
        "money": "नियमित परिश्रम और दीर्घकालीन योजना आर्थिक आधार मजबूत करने में सहायक हो सकती है। जल्दबाजी में जोखिम लेने से बचें।",
        "relationship": "आप संबंधों में स्थिरता और भरोसा चाहते हैं। भावनाओं की अभिव्यक्ति तथा लचीला व्यवहार संबंधों को मजबूत बनाएगा।",
        "life_advice": "अनुशासन बनाए रखते हुए बदलाव के लिए भी तैयार रहें। धैर्य और लचीलापन आपकी प्रगति को बेहतर बना सकते हैं।"
    },

    5: {
        "name": "बुध प्रधान अंक",
        "personality": "आपका स्वभाव जिज्ञासु, संवादप्रिय, सक्रिय और परिवर्तन को अपनाने वाला हो सकता है। नए अनुभव, जानकारी और स्वतंत्रता आपको प्रेरित करते हैं।",
        "strengths": [
            "तेज समझ और सीखने की क्षमता",
            "संवाद और संपर्क कौशल",
            "परिस्थितियों के अनुसार ढलना",
            "नई संभावनाओं की पहचान",
            "बहुमुखी प्रतिभा"
        ],
        "challenges": [
            "एकाग्रता बनाए रखने में कठिनाई",
            "बार-बार योजनाएँ बदलना",
            "जल्दबाजी में निर्णय",
            "निरंतरता की कमी"
        ],
        "career": "व्यापार, मार्केटिंग, संचार, मीडिया, लेखन, यात्रा, तकनीक, बिक्री, नेटवर्किंग और स्वतंत्र व्यवसाय में संभावनाएँ हो सकती हैं।",
        "money": "नए अवसरों की पहचान आपकी विशेषता हो सकती है। आर्थिक स्थिरता के लिए बजट, बचत और सोच-समझकर निर्णय लेना आवश्यक है।",
        "relationship": "आप संबंधों में संवाद, मित्रता और व्यक्तिगत स्वतंत्रता को महत्व देते हैं। स्पष्टता और निरंतरता से संबंध बेहतर बनते हैं।",
        "life_advice": "अपनी बहुमुखी प्रतिभा को एक स्पष्ट लक्ष्य की दिशा में लगाएँ। नियमितता आपकी सफलता की कुंजी बन सकती है।"
    },

    6: {
        "name": "शुक्र प्रधान अंक",
        "personality": "आपके स्वभाव में प्रेम, सौंदर्यबोध, जिम्मेदारी, सामंजस्य और दूसरों की देखभाल की भावना प्रमुख हो सकती है। आप अपने आसपास सुखद और संतुलित वातावरण बनाना पसंद करते हैं।",
        "strengths": [
            "प्रेम और सहयोग की भावना",
            "सौंदर्य एवं कला की समझ",
            "जिम्मेदारी निभाने की क्षमता",
            "संबंधों में समर्पण",
            "सामंजस्य स्थापित करना"
        ],
        "challenges": [
            "दूसरों के लिए अधिक त्याग करना",
            "भावनात्मक अपेक्षाएँ बढ़ना",
            "सभी को प्रसन्न रखने का प्रयास",
            "सुविधाओं पर अधिक खर्च"
        ],
        "career": "कला, डिजाइन, सौंदर्य, फैशन, शिक्षा, आतिथ्य, परामर्श, जनसंपर्क, इंटीरियर और सेवा आधारित व्यवसाय अनुकूल हो सकते हैं।",
        "money": "सुख-सुविधाओं और परिवार पर खर्च की प्रवृत्ति रह सकती है। बचत और खर्च के बीच संतुलन आर्थिक मजबूती देगा।",
        "relationship": "आप प्रेम, निष्ठा और भावनात्मक निकटता को महत्व देते हैं। अपनी सीमाएँ तय करना और अपेक्षाओं में संतुलन रखना आवश्यक है।",
        "life_advice": "दूसरों की देखभाल के साथ स्वयं के विकास और आर्थिक अनुशासन को भी महत्व दें।"
    },

    7: {
        "name": "केतु प्रधान अंक",
        "personality": "आपके स्वभाव में गहन चिंतन, शोध, विश्लेषण, अंतर्ज्ञान और ज्ञान की खोज प्रमुख हो सकती है। आप किसी विषय को सतही रूप से स्वीकार करने के बजाय उसकी गहराई समझना पसंद करते हैं।",
        "strengths": [
            "विश्लेषणात्मक सोच",
            "शोध और अध्ययन में रुचि",
            "आत्मचिंतन",
            "सूक्ष्म निरीक्षण",
            "स्वतंत्र विचार क्षमता"
        ],
        "challenges": [
            "अधिक अंतर्मुखी हो जाना",
            "अनावश्यक चिंतन",
            "भावनाएँ व्यक्त करने में संकोच",
            "सामाजिक दूरी बनाए रखना"
        ],
        "career": "अनुसंधान, तकनीक, लेखन, शिक्षा, मनोविज्ञान, विश्लेषण, अध्यात्म, डेटा और विशेषज्ञता आधारित क्षेत्रों में रुचि तथा संभावनाएँ हो सकती हैं।",
        "money": "आर्थिक निर्णयों में गहराई से विचार करना उपयोगी है। अत्यधिक संदेह या निर्णय टालने की प्रवृत्ति से बचें।",
        "relationship": "आपको गहरे विश्वास और मानसिक जुड़ाव की आवश्यकता होती है। अपनी भावनाएँ खुलकर व्यक्त करना संबंधों को मजबूत कर सकता है।",
        "life_advice": "ज्ञान और आत्मचिंतन के साथ सामाजिक सहभागिता तथा व्यावहारिक कार्यों में भी संतुलन रखें।"
    },

    8: {
        "name": "शनि प्रधान अंक",
        "personality": "आपके स्वभाव में महत्वाकांक्षा, जिम्मेदारी, अनुशासन, प्रबंधन और कठिन परिस्थितियों में टिके रहने की क्षमता प्रमुख हो सकती है। आप स्थायी उपलब्धियों और मजबूत आधार को महत्व देते हैं।",
        "strengths": [
            "धैर्य और दृढ़ निश्चय",
            "प्रबंधन क्षमता",
            "जिम्मेदारी का भाव",
            "व्यावहारिक निर्णय",
            "लक्ष्य के प्रति प्रतिबद्धता"
        ],
        "challenges": [
            "अधिक गंभीरता",
            "काम का अत्यधिक दबाव लेना",
            "भावनाएँ व्यक्त करने में कठिनाई",
            "परिणाम को लेकर चिंता"
        ],
        "career": "प्रबंधन, वित्त, प्रशासन, उद्योग, कानून, निर्माण, संगठन संचालन, व्यापार और दीर्घकालीन परियोजनाओं में संभावनाएँ हो सकती हैं।",
        "money": "योजनाबद्ध आर्थिक प्रबंधन, बचत और दीर्घकालीन दृष्टिकोण आपके लिए उपयोगी हो सकते हैं। जोखिम का मूल्यांकन करके ही निर्णय लें।",
        "relationship": "आप संबंधों में भरोसा, स्थिरता और जिम्मेदारी को महत्व देते हैं। भावनात्मक अभिव्यक्ति और समय देना संबंधों को बेहतर बनाएगा।",
        "life_advice": "परिश्रम के साथ धैर्य रखें। सफलता की यात्रा में अपने स्वास्थ्य, संबंधों और मानसिक संतुलन को भी महत्व दें।"
    },

    9: {
        "name": "मंगल प्रधान अंक",
        "personality": "आपके व्यक्तित्व में साहस, ऊर्जा, उत्साह, नेतृत्व और सेवा की भावना प्रमुख हो सकती है। आप अन्याय के विरुद्ध आवाज उठाने और कठिन परिस्थितियों में सक्रिय भूमिका निभाने की प्रवृत्ति रखते हैं।",
        "strengths": [
            "साहस और आत्मबल",
            "ऊर्जा और सक्रियता",
            "नेतृत्व की भावना",
            "सहायता और सेवा का भाव",
            "कठिन परिस्थितियों का सामना"
        ],
        "challenges": [
            "जल्द प्रतिक्रिया देना",
            "क्रोध पर नियंत्रण की आवश्यकता",
            "अत्यधिक भावुक निर्णय",
            "दूसरों के लिए स्वयं को थका देना"
        ],
        "career": "प्रशासन, सुरक्षा सेवाएँ, खेल, सामाजिक कार्य, नेतृत्व, चिकित्सा सेवा, उद्यमिता, प्रबंधन और जनहित के कार्य अनुकूल हो सकते हैं।",
        "money": "ऊर्जा और पहल से अवसर तलाशने की क्षमता हो सकती है। आर्थिक निर्णयों में संयम और योजनाबद्ध निवेश महत्वपूर्ण रहेंगे।",
        "relationship": "आप संबंधों में निष्ठा, स्पष्टता और समर्पण चाहते हैं। क्रोध पर नियंत्रण और धैर्यपूर्ण संवाद संबंधों में मधुरता बनाए रखेंगे।",
        "life_advice": "अपनी ऊर्जा को सकारात्मक दिशा दें। साहस के साथ संयम और विवेक बनाए रखें।"
    }
}


# ============================================================
# 4. MASTER NUMBER PROFILES
# ============================================================

MASTER_PROFILES = {

    11: {
        "name": "मास्टर नंबर 11 - Visionary",
        "personality": "अंक ज्योतिष की परंपरा में 11 को अंतर्ज्ञान, प्रेरणा, संवेदनशीलता और उच्च आदर्शों से जोड़ा जाता है। ऐसे व्यक्तित्व में कल्पनाशीलता और दूसरों को प्रेरित करने की क्षमता पर विशेष बल दिया जाता है।",
        "strengths": [
            "अंतर्ज्ञान और सूक्ष्म समझ",
            "प्रेरणादायक विचार",
            "रचनात्मकता",
            "आदर्शवादी दृष्टिकोण",
            "मानवीय संवेदनशीलता"
        ],
        "challenges": [
            "भावनात्मक संवेदनशीलता",
            "अधिक अपेक्षाएँ",
            "आत्म-संदेह",
            "विचारों और व्यवहार में संतुलन"
        ],
        "career": "शिक्षण, लेखन, कला, मार्गदर्शन, परामर्श, रचनात्मक क्षेत्र और प्रेरणादायक कार्यों में रुचि हो सकती है।",
        "money": "आदर्शों के साथ व्यावहारिक आर्थिक योजना और अनुशासन बनाए रखना उपयोगी रहेगा।",
        "relationship": "मानसिक और भावनात्मक जुड़ाव महत्वपूर्ण हो सकता है। स्पष्ट संवाद और भावनात्मक संतुलन संबंधों को मजबूत करेगा।",
        "life_advice": "अपनी अंतर्ज्ञान क्षमता के साथ तथ्य, अनुभव और व्यावहारिक विवेक को भी महत्व दें।"
    },

    22: {
        "name": "मास्टर नंबर 22 - Master Builder",
        "personality": "अंक ज्योतिष में 22 को बड़े विचारों को वास्तविक स्वरूप देने, संगठन, दूरदृष्टि और निर्माण क्षमता से जोड़ा जाता है।",
        "strengths": [
            "दीर्घकालीन दृष्टिकोण",
            "व्यावहारिक योजना",
            "संगठन और प्रबंधन",
            "बड़े लक्ष्य निर्धारित करना",
            "विचारों को कार्यरूप देना"
        ],
        "challenges": [
            "अत्यधिक जिम्मेदारी लेना",
            "काम का दबाव",
            "पूर्णता की अपेक्षा",
            "आराम और काम में असंतुलन"
        ],
        "career": "उद्यमिता, प्रबंधन, निर्माण, प्रशासन, योजना, सामाजिक परियोजनाएँ और बड़े संगठनात्मक कार्यों में रुचि हो सकती है।",
        "money": "व्यवस्थित वित्तीय योजना और दीर्घकालीन सोच महत्वपूर्ण रहेगी।",
        "relationship": "काम और व्यक्तिगत जीवन में संतुलन तथा भावनात्मक उपलब्धता बनाए रखना आवश्यक है।",
        "life_advice": "बड़े लक्ष्य को छोटे, स्पष्ट और नियमित चरणों में पूरा करें।"
    },

    33: {
        "name": "मास्टर नंबर 33 - Compassionate Teacher",
        "personality": "अंक ज्योतिष की परंपरा में 33 को करुणा, सेवा, मार्गदर्शन, जिम्मेदारी और ज्ञान साझा करने की भावना से जोड़ा जाता है।",
        "strengths": [
            "करुणा और सहानुभूति",
            "मार्गदर्शन की क्षमता",
            "सेवा भावना",
            "रचनात्मक अभिव्यक्ति",
            "दूसरों को प्रोत्साहित करना"
        ],
        "challenges": [
            "दूसरों की जिम्मेदारी अधिक लेना",
            "स्वयं की आवश्यकताओं की उपेक्षा",
            "भावनात्मक थकान",
            "अत्यधिक आदर्शवाद"
        ],
        "career": "शिक्षा, मार्गदर्शन, सामाजिक सेवा, परामर्श, कला, स्वास्थ्य सेवा और जनकल्याण से जुड़े कार्यों में रुचि हो सकती है।",
        "money": "सेवा और उदारता के साथ आर्थिक सीमाएँ तथा नियमित बचत बनाए रखना उपयोगी रहेगा।",
        "relationship": "आपसी सम्मान, सहयोग और भावनात्मक संतुलन संबंधों को बेहतर बनाएगा।",
        "life_advice": "दूसरों के कल्याण के साथ अपनी आवश्यकताओं और व्यक्तिगत सीमाओं का भी सम्मान करें।"
    }
}


# ============================================================
# 5. NUMBER REDUCTION
# ============================================================

def reduce_to_single_digit(number, preserve_master=True):
    number = abs(int(number))

    while number > 9:
        if preserve_master and number in (11, 22, 33):
            return number

        number = sum(int(digit) for digit in str(number))

    return number


# ============================================================
# 6. GET NUMBER PROFILE
# ============================================================

def get_number_profile(number):
    number = int(number)

    if number in MASTER_PROFILES:
        return MASTER_PROFILES[number]

    number = reduce_to_single_digit(number, preserve_master=False)

    return NUMBER_PROFILES.get(number)


# ============================================================
# 7. MULANK ANALYSIS
# ============================================================

def analyze_mulank(mulank):
    mulank = int(mulank)

    if mulank not in NUMBER_PROFILES:
        raise ValueError("मूलांक 1 से 9 के बीच होना चाहिए।")

    profile = NUMBER_PROFILES[mulank]

    return {
        "number": mulank,
        "name": profile["name"],
        "meaning": MULANK_MEANINGS[mulank],
        "personality": profile["personality"],
        "strengths": profile["strengths"],
        "challenges": profile["challenges"],
        "career": profile["career"],
        "money": profile["money"],
        "relationship": profile["relationship"],
        "life_advice": profile["life_advice"]
    }


# ============================================================
# 8. BHAGYANK ANALYSIS
# ============================================================

def analyze_bhagyank(bhagyank):
    bhagyank = int(bhagyank)

    if bhagyank not in BHAGYANK_MEANINGS:
        bhagyank = reduce_to_single_digit(bhagyank)

    profile = get_number_profile(bhagyank)

    if profile is None:
        raise ValueError("अमान्य भाग्यांक।")

    return {
        "number": bhagyank,
        "name": profile["name"],
        "meaning": BHAGYANK_MEANINGS.get(
            bhagyank,
            BHAGYANK_MEANINGS.get(
                reduce_to_single_digit(bhagyank),
                ""
            )
        ),
        "personality": profile["personality"],
        "strengths": profile["strengths"],
        "challenges": profile["challenges"],
        "career": profile["career"],
        "money": profile["money"],
        "relationship": profile["relationship"],
        "life_advice": profile["life_advice"]
    }


# ============================================================
# 9. COMBINED MULANK + BHAGYANK ANALYSIS
# ============================================================

COMBINATION_INSIGHTS = {

    (1, 1): "नेतृत्व और आत्मनिर्भरता का प्रभाव अधिक प्रमुख हो सकता है। धैर्य और सहयोग से आपकी निर्णय क्षमता और बेहतर बन सकती है।",
    (1, 2): "नेतृत्व और संवेदनशीलता का संयोजन है। आत्मविश्वास के साथ दूसरों की भावनाओं को समझना उपयोगी रहेगा।",
    (1, 3): "नेतृत्व, ज्ञान और अभिव्यक्ति का मेल है। अपने विचारों को योजनाबद्ध कार्य में बदलना महत्वपूर्ण रहेगा।",
    (1, 4): "स्वतंत्र सोच और अनुशासन का संयोजन है। दृढ़ता के साथ लचीलापन बनाए रखें।",
    (1, 5): "नेतृत्व और परिवर्तनशीलता का मेल है। नए अवसरों के साथ निरंतरता बनाए रखना आवश्यक है।",
    (1, 6): "आत्मनिर्भरता और जिम्मेदारी का संयोजन है। व्यक्तिगत लक्ष्य और संबंधों में संतुलन रखें।",
    (1, 7): "नेतृत्व और गहन चिंतन का मेल है। विचारों को व्यावहारिक निर्णयों में बदलें।",
    (1, 8): "महत्वाकांक्षा और प्रबंधन क्षमता का संयोजन है। जिम्मेदारी के साथ धैर्य बनाए रखें।",
    
    (1, 9): "नेतृत्व और साहस का प्रभाव है। ऊर्जा को सकारात्मक तथा रचनात्मक दिशा दें।",

    (2, 2): "संवेदनशीलता, सहयोग और भावनात्मक समझ का प्रभाव प्रमुख हो सकता है। आत्मविश्वास बनाए रखें।",
    (2, 3): "संवेदनशीलता और रचनात्मक अभिव्यक्ति का मेल है। अपनी प्रतिभा को खुलकर सामने लाएँ।",
    (2, 4): "भावनात्मक समझ और व्यावहारिकता का संयोजन है। निर्णयों में संतुलन उपयोगी रहेगा।",
    (2, 5): "सहयोग और स्वतंत्रता का मेल है। संबंधों और व्यक्तिगत स्वतंत्रता के बीच संतुलन रखें।",
    (2, 6): "प्रेम, संवेदनशीलता और जिम्मेदारी का संयोजन है। दूसरों के साथ स्वयं का भी ध्यान रखें।",
    (2, 7): "अंतर्ज्ञान और आत्मचिंतन का मेल है। संवाद और सामाजिक जुड़ाव बनाए रखना लाभदायक होगा।",
    (2, 8): "संवेदनशीलता और जिम्मेदारी का संयोजन है। भावनात्मक तथा आर्थिक निर्णयों में स्पष्टता रखें।",
    (2, 9): "करुणा और सेवा भावना का प्रभाव है। भावनाओं के साथ व्यावहारिक विवेक बनाए रखें।",

    (3, 3): "ज्ञान, रचनात्मकता और अभिव्यक्ति का प्रभाव प्रबल हो सकता है। निरंतरता सफलता के लिए महत्वपूर्ण रहेगी।",
    (3, 4): "रचनात्मकता और अनुशासन का मेल है। योजनाओं को व्यवस्थित ढंग से पूरा करें।",
    (3, 5): "संवाद, जिज्ञासा और नए अनुभवों का संयोजन है। एकाग्रता बनाए रखें।",
    (3, 6): "ज्ञान, रचनात्मकता और जिम्मेदारी का मेल है। अपनी प्रतिभा का उपयोग उपयोगी कार्यों में करें।",
    (3, 7): "ज्ञान और शोध की प्रवृत्ति का संयोजन है। विचारों के साथ व्यावहारिक कदम भी उठाएँ।",
    (3, 8): "ज्ञान और प्रबंधन क्षमता का मेल है। दीर्घकालीन लक्ष्यों पर ध्यान दें।",
    (3, 9): "रचनात्मकता और सेवा भावना का संयोजन है। अपने विचारों को समाजोपयोगी कार्यों में लगाएँ।",

    (4, 4): "अनुशासन, व्यवस्था और परिश्रम का प्रभाव प्रमुख हो सकता है। बदलाव के प्रति लचीलापन रखें।",
    (4, 5): "व्यावहारिकता और स्वतंत्रता का मेल है। योजनाओं में निरंतरता और परिवर्तन में संतुलन रखें।",
    (4, 6): "जिम्मेदारी और स्थिरता का संयोजन है। परिवार तथा कार्यक्षेत्र में संतुलन बनाएँ।",
    (4, 7): "व्यावहारिकता और गहन चिंतन का मेल है। अधिक सोचने के बजाय समय पर निर्णय लें।",
    (4, 8): "अनुशासन, प्रबंधन और महत्वाकांक्षा का प्रभाव है। धैर्य और नियमितता उपयोगी रहेंगे।",
    (4, 9): "व्यवस्था और सक्रियता का संयोजन है। ऊर्जा को योजनाबद्ध दिशा देना महत्वपूर्ण रहेगा।",

    (5, 5): "स्वतंत्रता, परिवर्तन और संवाद का प्रभाव प्रमुख हो सकता है। स्थिरता और अनुशासन पर ध्यान दें।",
    (5, 6): "स्वतंत्रता और संबंधों की जिम्मेदारी का मेल है। समय तथा प्राथमिकताओं का संतुलन रखें।",
    (5, 7): "जिज्ञासा और शोध की प्रवृत्ति का संयोजन है। ज्ञान को व्यावहारिक अनुभव से जोड़ें।",
    (5, 8): "परिवर्तनशीलता और प्रबंधन का मेल है। सोच-समझकर जोखिम लें।",
    (5, 9): "सक्रियता, स्वतंत्रता और साहस का संयोजन है। जल्दबाजी से बचकर लक्ष्य निर्धारित करें।",

    (6, 6): "प्रेम, परिवार, जिम्मेदारी और सामंजस्य का प्रभाव प्रमुख हो सकता है। आत्मदेखभाल भी आवश्यक है।",
    (6, 7): "जिम्मेदारी और आत्मचिंतन का मेल है। भावनाओं को व्यक्त करना सीखें।",
    (6, 8): "परिवार और व्यावसायिक जिम्मेदारी का संयोजन है। दोनों के लिए उचित समय निर्धारित करें।",
    (6, 9): "प्रेम, सेवा और करुणा का मेल है। दूसरों की सहायता के साथ अपनी सीमाएँ भी पहचानें।",

    (7, 7): "आत्मचिंतन, शोध और ज्ञान की खोज का प्रभाव अधिक हो सकता है। सामाजिक जुड़ाव बनाए रखें।",
    (7, 8): "विश्लेषण और प्रबंधन का मेल है। योजनाओं को व्यवहार में उतारें।",
    (7, 9): "ज्ञान और सेवा भावना का संयोजन है। अपने अनुभवों का उपयोग सकारात्मक योगदान में करें।",

    (8, 8): "अनुशासन, महत्वाकांक्षा और जिम्मेदारी का प्रभाव प्रमुख हो सकता है। काम और विश्राम में संतुलन रखें।",
    (8, 9): "प्रबंधन और साहस का मेल है। नेतृत्व के साथ धैर्य तथा संयम बनाए रखें।",

    (9, 9): "साहस, ऊर्जा, सेवा और मानवता का प्रभाव प्रमुख हो सकता है। अपनी ऊर्जा का संतुलित उपयोग करें।"
}


# ============================================================
# 10. COMBINED MULANK + BHAGYANK ANALYSIS
# ============================================================

def analyze_combination(mulank, bhagyank):
    mulank = int(mulank)
    bhagyank = int(bhagyank)

    if mulank not in NUMBER_PROFILES:
        raise ValueError("मूलांक 1 से 9 के बीच होना चाहिए।")

    if bhagyank not in BHAGYANK_MEANINGS:
        bhagyank = reduce_to_single_digit(bhagyank)

    direct = COMBINATION_INSIGHTS.get((mulank, bhagyank))
    reverse = COMBINATION_INSIGHTS.get((bhagyank, mulank))

    if direct:
        insight = direct
    elif reverse:
        insight = reverse
    else:
        insight = (
            NUMBER_PROFILES[mulank]["personality"]
            + " "
            + get_number_profile(bhagyank)["personality"]
        )

    return {
        "mulank": mulank,
        "bhagyank": bhagyank,
        "combination": f"{mulank} + {bhagyank}",
        "analysis": insight
    }


# ============================================================
# 11. MASTER NUMBER SPECIAL ANALYSIS
# ============================================================

def analyze_master_number(number):
    number = int(number)

    if number not in MASTER_PROFILES:
        raise ValueError("Master Number केवल 11, 22 या 33 हो सकता है।")

    profile = MASTER_PROFILES[number]

    return {
        "number": number,
        "name": profile["name"],
        "personality": profile["personality"],
        "strengths": profile["strengths"],
        "challenges": profile["challenges"],
        "career": profile["career"],
        "money": profile["money"],
        "relationship": profile["relationship"],
        "life_advice": profile["life_advice"]
    }


# ============================================================
# 12. COMPLETE ANALYSIS
# ============================================================

def generate_complete_analysis(mulank, bhagyank):
    mulank = int(mulank)
    bhagyank = int(bhagyank)

    mulank_data = analyze_mulank(mulank)
    bhagyank_data = analyze_bhagyank(bhagyank)
    combined_data = analyze_combination(mulank, bhagyank)

    return {
        "mulank_analysis": mulank_data,
        "bhagyank_analysis": bhagyank_data,
        "combined_analysis": combined_data,
        "master_number_analysis": (
            analyze_master_number(bhagyank)
            if bhagyank in MASTER_PROFILES
            else None
        )
    }


# ============================================================
# 13. CLIENT REPORT GENERATOR
# ============================================================

def generate_analysis_report(
    client_name,
    birth_date,
    mulank,
    bhagyank
):
    result = generate_complete_analysis(mulank, bhagyank)

    m = result["mulank_analysis"]
    b = result["bhagyank_analysis"]
    c = result["combined_analysis"]

    report = []

    report.append("ASTROVEDA")
    report.append("व्यक्तिगत अंक ज्योतिष विश्लेषण")
    report.append("=" * 55)

    report.append(f"नाम: {client_name}")
    report.append(f"जन्मतिथि: {birth_date}")
    report.append(f"मूलांक: {mulank}")
    report.append(f"भाग्यांक: {bhagyank}")

    report.append("\n1. मूलांक विश्लेषण")
    report.append("-" * 40)
    report.append(f"अंक का प्रभाव: {m['name']}")
    report.append(m["personality"])

    report.append("\nप्रमुख गुण:")
    for item in m["strengths"]:
        report.append(f"• {item}")

    report.append("\nध्यान देने योग्य पक्ष:")
    for item in m["challenges"]:
        report.append(f"• {item}")

    report.append("\n2. भाग्यांक विश्लेषण")
    report.append("-" * 40)
    report.append(f"जीवन मार्ग: {b['name']}")
    report.append(b["meaning"])
    report.append(b["personality"])

    report.append("\n3. मूलांक और भाग्यांक का संयुक्त विश्लेषण")
    report.append("-" * 40)
    report.append(c["analysis"])

    if result["master_number_analysis"]:
        master = result["master_number_analysis"]
        report.append("\n4. विशेष मास्टर नंबर विश्लेषण")
        report.append("-" * 40)
        report.append(master["name"])
        report.append(master["personality"])

    report.append("\n5. करियर और व्यवसाय")
    report.append("-" * 40)
    report.append(f"मूलांक: {m['career']}")
    report.append(f"भाग्यांक: {b['career']}")

    report.append("\n6. धन और आर्थिक दृष्टिकोण")
    report.append("-" * 40)
    report.append(f"मूलांक: {m['money']}")
    report.append(f"भाग्यांक: {b['money']}")

    report.append("\n7. प्रेम और संबंध")
    report.append("-" * 40)
    report.append(f"मूलांक: {m['relationship']}")
    report.append(f"भाग्यांक: {b['relationship']}")

    report.append("\n8. व्यक्तिगत मार्गदर्शन")
    report.append("-" * 40)
    report.append(f"मूलांक: {m['life_advice']}")
    report.append(f"भाग्यांक: {b['life_advice']}")

    report.append("\n" + "=" * 55)
    report.append("ASTROVEDA - अंक ज्योतिष मार्गदर्शन")
    report.append(
        "यह रिपोर्ट पारंपरिक अंक ज्योतिष की मान्यताओं पर आधारित "
        "व्याख्या है, निश्चित भविष्यवाणी नहीं।"
    )

    return "\n".join(report)


# ============================================================
# 14. QUICK SUMMARY
# ============================================================

def get_analysis_summary(mulank, bhagyank):
    result = generate_complete_analysis(mulank, bhagyank)

    return {
        "mulank": mulank,
        "bhagyank": bhagyank,
        "mulank_name": result["mulank_analysis"]["name"],
        "bhagyank_name": result["bhagyank_analysis"]["name"],
        "combined_insight": result["combined_analysis"]["analysis"]
    }


# ============================================================
# 15. VALIDATION
# ============================================================

def validate_analysis_numbers(mulank, bhagyank):
    try:
        mulank = int(mulank)
        bhagyank = int(bhagyank)

        if mulank not in range(1, 10):
            return False, "मूलांक 1 से 9 के बीच होना चाहिए।"

        if bhagyank not in (
            1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22, 33
        ):
            return False, "भाग्यांक मान्य नहीं है।"

        return True, "अंक सफलतापूर्वक सत्यापित हुए।"

    except (ValueError, TypeError):
        return False, "कृपया सही संख्याएँ दर्ज करें।"


def get_numerology_analysis(day, month, year, name=None):
    """
    ASTROVEDA Complete Numerology Analysis
    """

    analysis = calculate_numerology(
        day,
        month,
        year,
        name=name
    )

    report = generate_client_report(
        day,
        month,
        year,
        name=name
    )

    summary = get_quick_summary(
        day,
        month,
        year
    )

    return {
        "analysis": analysis,
        "report": report,
        "summary": summary
    }

def get_remedies_analysis(mulank, bhagyank):
    """
    ASTROVEDA Combined Remedies Analysis
    """

    mulank_remedies = get_remedies(mulank)
    bhagyank_remedies = get_remedies(bhagyank)

    combined = generate_combined_remedies(
        mulank,
        bhagyank
    )

    mulank_report = generate_remedy_report(mulank)
    bhagyank_report = generate_remedy_report(bhagyank)

    return {
        "mulank_remedies": mulank_remedies,
        "bhagyank_remedies": bhagyank_remedies,
        "combined_remedies": combined,
        "mulank_report": mulank_report,
        "bhagyank_report": bhagyank_report
    }

def get_compatibility_analysis(
    person1_number,
    person2_number,
    relationship="love"
):
    """
    ASTROVEDA Compatibility Analysis
    """

    score = get_compatibility_score(
        person1_number,
        person2_number
    )

    personalities = compare_personalities(
        person1_number,
        person2_number
    )

    relationship_analysis = analyze_relationship(
        person1_number,
        person2_number,
        relationship
    )

    report = generate_compatibility_report(
     "व्यक्ति 1",
     "व्यक्ति 2",
     person1_number,
     person2_number,
     relationship
    )

    summary = get_compatibility_summary(
        person1_number,
        person2_number
    )

    return {
        "score": score,
        "personalities": personalities,
        "relationship_analysis": relationship_analysis,
        "report": report,
        "summary": summary
    }

def get_name_numerology_analysis(name):
    """
    ASTROVEDA Name Numerology Analysis
    """

    if not validate_name(name):
        raise ValueError(
            "कृपया नाम अंग्रेजी अक्षरों में दर्ज करें।"
        )

    pythagorean = calculate_pythagorean_name(name)

    chaldean = calculate_chaldean_name(name)

    analysis = generate_name_analysis(name)

    report = generate_name_report(name)

    return {
        "name": name,
        "pythagorean": pythagorean,
        "chaldean": chaldean,
        "analysis": analysis,
        "report": report
    }

def generate_complete_client_analysis(
    day,
    month,
    year,
    name
):
    """
    ASTROVEDA Complete Client Analysis Engine
    """

    # 1. Complete Numerology
    numerology = get_numerology_analysis(
        day,
        month,
        year,
        name=name
    )

    # 2. Calculate Birth Numbers
    mulank = calculate_mulank(day)

    bhagyank = calculate_bhagyank(
        day,
        month,
        year
    )

    # 3. Lo Shu Grid
    lo_shu = get_lo_shu_analysis(
        day,
        month,
        year,
        name=name
    )

    # 4. Remedies
    remedies = get_remedies_analysis(
        mulank,
        bhagyank
    )

    # 5. Name Numerology
    name_analysis = get_name_numerology_analysis(
        name
    )

    return {
        "client_name": name,
        "birth_date": f"{day:02d}-{month:02d}-{year:04d}",
        "mulank": mulank,
        "bhagyank": bhagyank,
        "numerology": numerology,
        "lo_shu": lo_shu,
        "remedies": remedies,
        "name_numerology": name_analysis
    }


def get_lo_shu_analysis(day, month, year, name=None):

    analysis = analyze_lo_shu_grid(
        day,
        month,
        year
    )

    report = generate_lo_shu_report(
        day,
        month,
        year,
        name=name
    )

    summary = get_lo_shu_summary(
        day,
        month,
        year
    )

    return {
        "analysis": analysis,
        "report": report,
        "summary": summary
    }


def get_missing_numbers(day, month, year):
    date_digits = str(day) + str(month) + str(year)

    counts = {number: 0 for number in range(1, 10)}

    for digit in date_digits:
        if digit.isdigit() and digit != "0":
            counts[int(digit)] += 1

    present_numbers = {
        number: count
        for number, count in counts.items()
        if count > 0
    }

    missing_numbers = [
        number for number, count in counts.items()
        if count == 0
    ]

    repeated_numbers = {
        number: count
        for number, count in counts.items()
        if count > 1
    }

    return {
        "present_numbers": present_numbers,
        "missing_numbers": missing_numbers,
        "repeated_numbers": repeated_numbers
    }


def get_number_planet(number):
    planets = {
        1: "सूर्य (Sun)",
        2: "चंद्र (Moon)",
        3: "बृहस्पति (Jupiter)",
        4: "राहु (Rahu)",
        5: "बुध (Mercury)",
        6: "शुक्र (Venus)",
        7: "केतु (Ketu)",
        8: "शनि (Saturn)",
        9: "मंगल (Mars)"
    }
    return planets.get(number, "Unknown")


def get_number_characteristics(number):
    characteristics = {
        1: "नेतृत्व, आत्मविश्वास और स्वतंत्रता",
        2: "सहयोग, संवेदनशीलता और कूटनीति",
        3: "ज्ञान, रचनात्मकता और अभिव्यक्ति",
        4: "व्यवस्था, अनुशासन और व्यावहारिक सोच",
        5: "बुद्धिमत्ता, संवाद और अनुकूलन",
        6: "प्रेम, जिम्मेदारी और सामंजस्य",
        7: "आत्मचिंतन, शोध और आध्यात्मिकता",
        8: "कर्म, धैर्य और प्रबंधन",
        9: "साहस, ऊर्जा और सेवा"
    }
    return characteristics.get(number, "जानकारी उपलब्ध नहीं")


def get_lucky_details(number):
    lucky_details = {
        1: {"colour": "गोल्डन, नारंगी", "day": "रविवार"},
        2: {"colour": "सफेद, क्रीम", "day": "सोमवार"},
        3: {"colour": "पीला", "day": "गुरुवार"},
        4: {"colour": "नीला, ग्रे", "day": "शनिवार"},
        5: {"colour": "हरा", "day": "बुधवार"},
        6: {"colour": "गुलाबी, सफेद", "day": "शुक्रवार"},
        7: {"colour": "हल्का पीला", "day": "सोमवार"},
        8: {"colour": "गहरा नीला, काला", "day": "शनिवार"},
        9: {"colour": "लाल, मैरून", "day": "मंगलवार"}
    }
    return lucky_details.get(number, {})


MISSING_NUMBER_GUIDANCE = {
    1: "आत्मविश्वास, निर्णय लेने और स्वतंत्र पहल पर काम करें।",
    2: "धैर्य, भावनात्मक संतुलन और सहयोग विकसित करें।",
    3: "रचनात्मकता, सीखने और विचार व्यक्त करने का अभ्यास करें।",
    4: "अनुशासन, योजना और नियमित दिनचर्या अपनाएँ।",
    5: "संचार, संतुलन और परिस्थितियों के अनुसार ढलने का अभ्यास करें।",
    6: "परिवार, जिम्मेदारी और संबंधों में सामंजस्य बनाएँ।",
    7: "आत्मचिंतन, अध्ययन और अनुभव से सीखने पर ध्यान दें।",
    8: "धैर्य, वित्तीय अनुशासन और दीर्घकालीन योजना विकसित करें।",
    9: "साहस, करुणा और सामाजिक योगदान को बढ़ावा दें।"
}


def generate_missing_number_report(day, month, year):
    result = get_missing_numbers(day, month, year)

    report = []

    for number in result["missing_numbers"]:
        report.append({
            "number": number,
            "planet": get_number_planet(number),
            "characteristics": get_number_characteristics(number),
            "guidance": MISSING_NUMBER_GUIDANCE[number]
        })

    return {
        "present": result["present_numbers"],
        "missing": result["missing_numbers"],
        "repeated": result["repeated_numbers"],
        "guidance": report
    }


def generate_number_details(number):
    number = reduce_to_single_digit(number)

    return {
        "number": number,
        "planet": get_number_planet(number),
        "characteristics": get_number_characteristics(number),
        "lucky_details": get_lucky_details(number)
    }

# ============================================================
# ASTROVEDA - ADVANCED LO SHU INTEGRATION
# ============================================================

def get_missing_numbers(day, month, year):
    analysis = analyze_lo_shu_grid(day, month, year)

    return {
        "present_numbers": analysis["present_numbers"],
        "missing_numbers": analysis["missing_numbers"],
        "repeated_numbers": analysis["repeated_numbers"]
    }


def get_advanced_lo_shu_analysis(day, month, year):
    return generate_advanced_lo_shu_analysis(
        day, month, year
    )


def get_missing_number_guidance(day, month, year):
    missing = get_missing_numbers(day, month, year)

    return generate_missing_number_report(
        missing["missing_numbers"]
    )


def get_complete_lo_shu_analysis(day, month, year, name=None):
    basic = get_lo_shu_analysis(
        day, month, year, name
    )

    advanced = get_advanced_lo_shu_analysis(
        day, month, year
    )

    return {
        **basic,
        "advanced": advanced,
        "missing_guidance": get_missing_number_guidance(
            day, month, year
        )
    }

# ============================================================
# END OF ASTROVEDA ADVANCED ANALYSIS ENGINE
# ============================================================
