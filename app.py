
import streamlit as st

from core.analysis import (
    get_numerology_analysis,
    get_lo_shu_analysis,
    get_remedies_analysis,
    get_compatibility_analysis,
    get_name_numerology_analysis,
    generate_complete_client_analysis
)

st.set_page_config(
    page_title="ASTROVEDA",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* ASTROVEDA Analysis Sections */
.stExpander,
[data-testid="stExpander"],
[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(135deg, #14213D, #1B2D4A) !important;
    border: 1px solid #C9A96E !important;
    border-radius: 12px !important;
}

.stExpander p,
.stExpander div,
[data-testid="stExpander"] p,
[data-testid="stExpander"] div {
    color: #F5EAD1 !important;
}

.stExpander summary,
[data-testid="stExpander"] summary {
    color: #E5C681 !important;
}

/* Main background */
.stApp {
    background: #101A32;
}

/* Headings */
h1, h2, h3, h4 {
    color: #E5C681 !important;
    font-family: 'Noto Sans Devanagari', sans-serif !important;
}

/* Normal text */
.stMarkdown p,
.stMarkdown li,
.stMarkdown span {
    color: #FFFFFF;
}

/* Input labels */
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stDateInput label {
    color: #F5E9D0 !important;
    font-weight: 600 !important;
}

/* Input boxes */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    color: #17243A !important;
    background: #FFFFFF !important;
}

/* Buttons */
.stButton button {
    background: #D8B56D !important;
    color: #101A32 !important;
    border: none !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
}

/* Success messages */
.stAlert p {
    color: #17243A !important;
}

/* JSON/code display */
.stJson,
.stCode,
pre {
    color: #FFFFFF !important;
}

/* SIDEBAR BACKGROUND */
[data-testid="stSidebar"] {
    background: #192844 !important;
    border-right: 1px solid #D8B56D;
}

/* SIDEBAR TEXT */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

/* SIDEBAR HEADINGS */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #E5C681 !important;
}

/* SIDEBAR MENU */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background: #223653 !important;
    border: 1px solid #526078;
    border-radius: 10px;
    padding: 10px;
    margin-bottom: 7px;
}

/* SIDEBAR DIVIDER */
[data-testid="stSidebar"] hr {
    border-color: #D8B56D;
}

/* SIDEBAR BUTTON */
[data-testid="stSidebar"] .stButton button {
    background: #D8B56D !important;
    color: #101A32 !important;
}
</style>
""", unsafe_allow_html=True)

# ASTROVEDA NAVIGATION

st.sidebar.title("🔱 ASTROVEDA")
st.sidebar.caption("Numerology & Astrology Guidance")

menu = st.sidebar.radio(
    "मुख्य मेन्यू चुनें",
    [
        "🏠 Home",
        "🔢 Numerology Analysis",
        "🔲 Lo Shu Grid",
        "💎 Remedies",
        "🟡 Compatibility",
        "🔤 Name Numerology",
        "📜 Complete Client Report"
    ]
)

# HOME DASHBOARD

if menu == "🏠 Home":

    st.title("🔱 ASTROVEDA")
    st.subheader("Numerology & Astrology Guidance")

    st.write(
        "अंकों के माध्यम से व्यक्तित्व, जीवन की संभावनाओं "
        "और व्यक्तिगत मार्गदर्शन का विस्तृत विश्लेषण।"
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.info("🔢 Numerology Analysis")
        st.info("🔲 Lo Shu Grid Analysis")
        st.info("💎 Personalized Remedies")

    with col2:
        st.info("🔤 Name Numerology")
        st.info("🟡 Compatibility Analysis")
        st.info("📜 Complete Client Report")

    st.caption("ASTROVEDA | ज्ञान • अंक • मार्गदर्शन")

# NUMEROLOGY ANALYSIS

elif menu == "🔢 Numerology Analysis":

    st.title("Numerology Analysis")
    st.write("जन्मतिथि के आधार पर मूलांक और भाग्यांक विश्लेषण")

    with st.form("numerology_form"):

        name = st.text_input("Client Name")

        col1, col2, col3 = st.columns(3)

        with col1:
            day = st.number_input(
                "जन्म दिन",
                min_value=1,
                max_value=31,
                value=15
            )

        with col2:
            month = st.number_input(
                "जन्म महीना",
                min_value=1,
                max_value=12,
                value=8
            )

        with col3:
            year = st.number_input(
                "जन्म वर्ष",
                min_value=1900,
                max_value=2100,
                value=1990
            )

        submit = st.form_submit_button(
            "विश्लेषण करें"
        )

    if submit:

       result = get_numerology_analysis(
            int(day),
            int(month),
            int(year)
       )

       st.success("विश्लेषण सफलतापूर्वक तैयार हुआ!")

       st.markdown("✨ASTROVEDA")
       st.markdown("व्यक्तिगत-विश्लेषण")

       if isinstance(result, dict) and result.get("report"):
            st.markdown(result["report"])
       else:
            st.warning("विश्लेषण रिपोर्ट उपलब्ध नहीं है।")

# LO SHU GRID ANALYSIS
elif menu == "🔲 Lo Shu Grid":

    st.title("🔲 Lo Shu Grid Analysis")
    st.write("जन्मतिथि के आधार पर Lo Shu Grid विश्लेषण")

    with st.form("loshu_form"):

        name = st.text_input("Client Name", key="loshu_name")

        col1, col2, col3 = st.columns(3)

        with col1:
            day = st.number_input(
                "जन्म दिन",
                min_value=1,
                max_value=31,
                value=15,
                key="loshu_day"
            )

        with col2:
            month = st.number_input(
                "जन्म महीना",
                min_value=1,
                max_value=12,
                value=8,
                key="loshu_month"
            )

        with col3:
            year = st.number_input(
                "जन्म वर्ष",
                min_value=1900,
                max_value=2100,
                value=1990,
                key="loshu_year"
            )

        submit = st.form_submit_button("Lo Shu Analysis करें")

    
    if submit:

        result = get_lo_shu_analysis(
            int(day),
            int(month),
            int(year),
            name
        )

        st.success("Lo Shu Analysis तैयार है!")

        # GET ANALYSIS DATA
        analysis = result.get("analysis", {})

        if isinstance(analysis, dict):

        
            # 1. LO SHU GRID
            st.subheader("🔲 आपका Lo Shu Grid")

            grid = analysis.get("grid_display", [])

            st.markdown("""
            <style>
            .loshu-grid {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 8px;
                max-width: 480px;
                margin: 20px auto;
            }

            .loshu-cell {
                aspect-ratio: 1 / 1;
                background: linear-gradient(135deg, #14213D, #263B5C);
                border: 2px solid #D8B56D;
                border-radius: 12px;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #E5C681;
                font-size: 30px;
                font-weight: bold;
            }
            </style>
            """, unsafe_allow_html=True)

             
            st.subheader("🔲 आपका Lo Shu Grid")

            grid = analysis.get("grid_display", [])

            planet_names = {
                1: "SUN",
                2: "MOON",
                3: "JUPITER",
                4: "RAHU",
                5: "MERCURY",
                6: "VENUS",
                7: "KETU",
                8: "SATURN",
                9: "MARS"
            }

            st.markdown("""
            <style>
            .loshu-grid {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 8px;
                max-width: 480px;
                margin: 20px auto;
            }

            .loshu-cell {
                aspect-ratio: 1 / 1;
                background: linear-gradient(135deg, #14213D, #263B5C);
                border: 2px solid #D8B56D;
                border-radius: 12px;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                gap: 5px;
            }

            .loshu-number {
                color: #E5C681;
                font-size: 30px;
                font-weight: bold;
            }

            .loshu-planet {
                color: #F5EAD1;
                font-size: 11px;
                font-weight: bold;
            }
            </style>
            """, unsafe_allow_html=True)

            if grid:
                grid_html = '<div class="loshu-grid">'

                for row in grid:
                    for number_text in row:

                        number = int(str(number_text)[0])
                        planet = planet_names[number]

                        grid_html += f"""
                        <div class="loshu-cell">
                            <div class="loshu-number">{number_text}</div>
                            <div class="loshu-planet">{planet}</div>
                        </div>
                        """

                grid_html += '</div>'

                st.markdown(grid_html, unsafe_allow_html=True)
                               

            # 2. NUMBER ANALYSIS
            st.subheader("✨ अंक विश्लेषण")

            st.write(
                "**उपस्थित अंक:**",
                [n for n, count in analysis.get(
                    "number_counts", {}
                ).items() if count > 0]
            )

            st.write(
                "**अनुपस्थित अंक:**",
                analysis.get("missing_numbers", [])
            )

            st.write(
                "**दोहराए गए अंक:**",
                analysis.get("repeated_numbers", {})
            )

            # 3. PLANES ANALYSIS
            st.subheader("🌟 जीवन के विभिन्न तल")

            planes = analysis.get("planes", {})

            for key, plane in planes.items():

                st.markdown(f"### {plane['name']}")

                st.write("स्थिति:", plane["status"])

                st.write(plane["description"])

                st.write(plane["interpretation"])

                st.divider()

            # 4. MISSING NUMBER REMEDIES
            st.subheader("💎 अनुपस्थित अंकों के उपाय")

            for item in analysis.get("missing_remedies", []):

                st.markdown(f"### अंक {item['number']} — {item['quality']}")

                st.write("संबंधित ग्रह:", item["planet"])

                st.write("चुनौती:", item["challenge"])

                st.write("उपाय:", item["remedy"])

                st.write("मार्गदर्शन:", item["guidance"])

                st.divider()

            # 5. REPEATED NUMBER ANALYSIS
            st.subheader("🔱 दोहराए गए अंकों का विश्लेषण")

            for item in analysis.get("repeated_insights", []):

                st.markdown(
                    f"### अंक {item['number']} ({item['count']} बार)"
                )

                st.write("गुण:", item["quality"])

                st.write("सकारात्मक पक्ष:", item["strength"])

                st.write("संतुलन:", item["balance"])

                st.write("मार्गदर्शन:", item["guidance"])

                st.divider()

        else:
            st.error("विश्लेषण डेटा सही प्रारूप में उपलब्ध नहीं है।")

        # 6. ADDITIONAL REPORT
        if result.get("report"):
            st.subheader("📜 विस्तृत रिपोर्ट")
            st.write(result["report"])

        if result.get("summary"):
            st.subheader("📌 संक्षिप्त जानकारी")
            st.write(result["summary"])

       
 
# REMEDIES ANALYSIS

elif menu == "💎 Remedies":

    st.title("💎 Personalized Remedies")
    st.write("मूलांक और भाग्यांक के आधार पर पारंपरिक उपाय")

    with st.form("remedies_form"):

        col1, col2 = st.columns(2)

        with col1:
            mulank = st.number_input(
                "मूलांक",
                min_value=1,
                max_value=9,
                value=6
            )

        with col2:
            bhagyank = st.number_input(
                "भाग्यांक",
                min_value=1,
                max_value=33,
                value=3
            )

        submit = st.form_submit_button("उपाय तैयार करें")

    if submit:

        result = get_remedies_analysis(
            int(mulank),
            int(bhagyank)
        )

        st.success("Remedies Report तैयार है!")

        st.subheader("मूलांक के उपाय")
        st.write(result["mulank_remedies"])

        st.subheader("भाग्यांक के उपाय")
        st.write(result["bhagyank_remedies"])

        st.subheader("संयुक्त उपाय")
        st.write(result["combined_remedies"])

# NAME NUMEROLOGY

elif menu == "🔤 Name Numerology":
    st.title(" 🔤 Name Numerology")
    st.write("नाम के आधार पर Pythagorean और Chaldean विश्लेषण")

    with st.form("name_numerology_form"):

        client_name = st.text_input(
            "पूरा नाम English में लिखें",
            key="name_numerology_input"
        )

        submit = st.form_submit_button(
            "Name Analysis करें"
        )

    if submit:

        if not client_name.strip():
            st.warning("कृपया Client का नाम लिखें।")

        else:

            result = get_name_numerology_analysis(
                client_name.strip()
            )

            st.success("Name Numerology Analysis तैयार है!")

            st.subheader("Pythagorean Analysis")
            st.write(result["pythagorean"])

            st.subheader("Chaldean Analysis")
            st.write(result["chaldean"])

            st.subheader("विस्तृत विश्लेषण")
            st.write(result["analysis"])

            st.subheader("Client Report")
            st.write(result["report"])

# COMPATIBILITY ANALYSIS

elif menu == " 🟡Compatibility":

    st.title(" Compatibility Analysis")
    st.write("दो व्यक्तियों के बीच अंक ज्योतिषीय अनुकूलता")

    with st.form("compatibility_form"):

        person1_name = st.text_input(
            "पहले व्यक्ति का नाम",
            key="person1_name"
        )

        person2_name = st.text_input(
            "दूसरे व्यक्ति का नाम",
            key="person2_name"
        )

        col1, col2 = st.columns(2)

        with col1:
            number1 = st.number_input(
                "पहले व्यक्ति का मूलांक",
                min_value=1,
                max_value=9,
                value=3
            )

        with col2:
            number2 = st.number_input(
                "दूसरे व्यक्ति का मूलांक",
                min_value=1,
                max_value=9,
                value=6
            )

        relationship = st.selectbox(
            "रिश्ते का प्रकार",
            [
                "love",
                "marriage",
                "friendship",
                "business",
                "partnership"
            ]
        )

        submit = st.form_submit_button(
            "Compatibility Analysis करें"
        )

    if submit:

        result = get_compatibility_analysis(
            int(number1),
            int(number2),
            relationship=relationship
        )

        st.success("Compatibility Analysis तैयार है!")

        st.subheader("Compatibility Score")
        st.write(result["score"])

        st.subheader("Personality Analysis")
        st.write(result["personalities"])

        st.subheader("Relationship Analysis")
        st.write(result["relationship_analysis"])

        st.subheader("Detailed Report")
        st.write(result["report"])

# COMPLETE CLIENT REPORT

elif menu == "📜 Complete Client Report":

    st.title("📜 Complete Client Report")
    st.write("ASTROVEDA — Comprehensive Numerology Report")

    with st.form("complete_report_form"):

        client_name = st.text_input(
            "Client का पूरा नाम",
            key="complete_client_name"
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            day = st.number_input(
                "जन्म दिन",
                min_value=1,
                max_value=31,
                value=15,
                key="complete_day"
            )

        with col2:
            month = st.number_input(
                "जन्म महीना",
                min_value=1,
                max_value=12,
                value=8,
                key="complete_month"
            )

        with col3:
            year = st.number_input(
                "जन्म वर्ष",
                min_value=1900,
                max_value=2100,
                value=1990,
                key="complete_year"
            )

        submit = st.form_submit_button(
            "Complete Report तैयार करें"
        )

    if submit:

        if not client_name.strip():
            st.warning("कृपया Client का नाम लिखें।")

        else:
            result = generate_complete_client_analysis(
                int(day),
                int(month),
                int(year),
                client_name.strip()
            )

            st.success("Complete Client Report तैयार है!")
                              
            st.markdown(
               "✨ASTROVEDA"
            )

            st.markdown(
               "व्यक्तिगत रिपोर्ट"
            )

            if isinstance(result, dict) and result.get("report"):
                st.markdown(result["report"])
            else:
                st.warning("रिपोर्ट उपलब्ध नहीं है।")



st.markdown(
    "<h1 style='text-align:center;'>✦ ASTROVEDA ✦</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='text-align:center;'>एस्ट्रोवेदा</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#D9B76E;'>"
    "ANCIENT WISDOM • PERSONAL INSIGHTS"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

st.markdown("## Welcome to ASTROVEDA")

st.write(
    "Explore the connection between numbers, "
    "planetary wisdom and your personal journey."
)


st.markdown("### Explore Our Services")

col1, col2 = st.columns(2)

with col1:
    st.info("🔢 Numerology")
    st.write("Discover your Mulank, Bhagyank and Name Number.")

with col2:
    st.info("🌌 Astrology")
    st.write("Explore traditional planetary and zodiac knowledge.")

col3, col4 = st.columns(2)

with col3:
    st.info("🔷 Lo Shu Grid")
    st.write("Explore number patterns and missing numbers.")

with col4:
    st.info("📄 Personal Reports")
    st.write("Generate downloadable personalized PDF reports.")

st.divider()

st.markdown("### Begin Your Journey")

# EXPLORE BUTTON

if st.button("✨ Explore ASTROVEDA"):
    st.success("Welcome! Your Astro-Numerology journey begins here.")

# DESIGN CSS

st.markdown("""
<style>

h1, h2, h3 {
    color: #D9B76E !important;
}

p, label, span {
    color: #F5EAD1;
}

div.stButton > button {
    background: linear-gradient(90deg, #B89142, #E5CC85) !important;
    color: #10182C !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: bold !important;
    width: 100%;
    min-height: 45px;
}

div.stButton > button:hover {
    background: #F0D995 !important;
    color: #10182C !important;
}

</style>
""", unsafe_allow_html=True)

st.divider()

st.caption(
    "ASTROVEDA | Numerology • Astrology • Personal Insights"
)

 
 