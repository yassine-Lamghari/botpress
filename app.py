import streamlit as st
import streamlit.components.v1 as components

# Configuration de la page
st.set_page_config(
    page_title="Clinique Avicenne - Fès",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé
st.markdown("""
<style>
    /* Style général */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* En-tête */
    .header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 10px;
        color: black;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Cartes de services */
    .service-card {
        background: black;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
        transition: transform 0.3s ease;
    }
    
    .service-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }
    
    /* Info boxes */
    .info-box {
        background: black;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #3276EA;
        margin-bottom: 1rem;
    }
    
    /* Boutons personnalisés */
    .stButton>button {
        background: linear-gradient(90deg, #3276EA 0%, #5a9cf8 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 8px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 12px rgba(50, 118, 234, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://files.bpcontent.cloud/2025/12/06/08/20251206085714-P676C30U.png", width=150)
    st.title("🏥 Clinique Avicenne")
    st.markdown("---")
    
    menu = st.radio(
        "Navigation",
        ["🏠 Accueil", "🩺 Services", "⏰ Horaires", "💬 Assistant Virtuel", "📞 Contact"],
        index=0
    )
    
    st.markdown("---")
    st.markdown("### Urgences 24/7")
    st.info("☎️ +212 535 00 00 00")

# En-tête principal
st.markdown("""
<div class="header">
    <h1>🏥 Clinique Avicenne</h1>
    <h3>Fès - Maroc</h3>
    <p>Votre santé, notre priorité depuis plus de 20 ans</p>
</div>
""", unsafe_allow_html=True)

# Page Accueil
if menu == "🏠 Accueil":
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="service-card">
            <h3>📍 Notre Localisation</h3>
            <p>Avenue Hassan II<br>Fès 30000, Maroc</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="service-card">
            <h3>☎️ Contact</h3>
            <p>Tél: +212 535 00 00 00<br>Email: contact@avicenne-fes.ma</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="service-card">
            <h3>🕐 Horaires</h3>
            <p>Lun-Ven: 8h-20h<br>Urgences: 24/7</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🌟 Bienvenue")
    st.write("""
    La Clinique Avicenne de Fès est un établissement médical moderne qui offre des soins 
    de haute qualité dans un environnement confortable et sécurisé. Notre équipe de 
    professionnels qualifiés est dévouée à votre bien-être.
    """)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💬 Parler à l'assistant", use_container_width=True):
            st.session_state.menu = "💬 Assistant Virtuel"
            st.rerun()
    
    with col2:
        st.button("📅 Prendre RDV", use_container_width=True)

# Page Services
elif menu == "🩺 Services":
    st.subheader("Nos Services Médicaux")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="service-card">
            <h3>❤️ Cardiologie</h3>
            <p>Diagnostic et traitement des maladies cardiovasculaires avec équipements de pointe.</p>
            <ul>
                <li>Échocardiographie</li>
                <li>ECG et Holter</li>
                <li>Test d'effort</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <h3>📊 Radiologie</h3>
            <p>Imagerie médicale avancée pour un diagnostic précis.</p>
            <ul>
                <li>Scanner</li>
                <li>IRM</li>
                <li>Échographie</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="service-card">
            <h3>🩺 Médecine Générale</h3>
            <p>Consultations et suivis médicaux personnalisés.</p>
            <ul>
                <li>Consultations</li>
                <li>Bilans de santé</li>
                <li>Médecine préventive</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <h3>👶 Pédiatrie</h3>
            <p>Soins spécialisés pour les enfants et adolescents.</p>
            <ul>
                <li>Consultations pédiatriques</li>
                <li>Vaccinations</li>
                <li>Suivi de croissance</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# Page Horaires
elif menu == "⏰ Horaires":
    st.subheader("Horaires d'Ouverture")
    
    horaires = [
        ("Lundi - Vendredi", "8h00 - 20h00", "🟢"),
        ("Samedi", "9h00 - 18h00", "🟢"),
        ("Dimanche", "10h00 - 16h00", "🟡"),
        ("Urgences", "24h/24 - 7j/7", "🔴"),
    ]
    
    for jour, heures, icone in horaires:
        st.markdown(f"""
        <div class="info-box">
            <strong>{icone} {jour}</strong><br>
            {heures}
        </div>
        """, unsafe_allow_html=True)
    
    st.info("💡 Pour les urgences, appelez le +212 535 00 00 00")

# Page Assistant Virtuel
elif menu == "💬 Assistant Virtuel":
    st.subheader("Assistant Virtuel - Avicenne Bot")
    st.write("Posez vos questions à notre assistant intelligent disponible 24/7")
    
    # Intégration du chatbot Botpress
    chatbot_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://cdn.botpress.cloud/webchat/v3.3/inject.js"></script>
        <style>
            body {
                margin: 0;
                padding: 0;
                height: 100vh;
            }
            #webchat {
                width: 100%;
                height: 700px;
            }
            #webchat .bpWebchat {
                position: unset !important;
                width: 100% !important;
                height: 100% !important;
                max-height: 100% !important;
                max-width: 100% !important;
            }
            #webchat .bpFab {
                display: none !important;
            }
        </style>
    </head>
    <body>
        <div id="webchat"></div>
        <script>
            window.botpress.on("webchat:ready", () => {
                window.botpress.open();
            });
            window.botpress.init({
                "botId": "d22937e5-17e6-4b3f-862f-57e36af1d93f",
                "configuration": {
                    "version": "v2",
                    "botName": "avicenne bot",
                    "botAvatar": "https://files.bpcontent.cloud/2025/12/06/08/20251206085714-P676C30U.png",
                    "website": {},
                    "email": {},
                    "phone": {},
                    "termsOfService": {},
                    "privacyPolicy": {},
                    "color": "#3276EA",
                    "variant": "solid",
                    "headerVariant": "solid",
                    "themeMode": "dark",
                    "fontFamily": "inter",
                    "radius": 4,
                    "feedbackEnabled": false,
                    "footer": "[⚡ by Botpress](https://botpress.com/?from=webchat)",
                    "soundEnabled": false,
                    "proactiveMessageEnabled": false,
                    "proactiveBubbleMessage": "Hi! 👋 Need help?",
                    "proactiveBubbleTriggerType": "afterDelay",
                    "proactiveBubbleDelayTime": 10
                },
                "clientId": "b4fd4e20-a8bb-46d0-872e-03d162eb17bc",
                "selector": "#webchat"
            });
        </script>
    </body>
    </html>
    """
    
    components.html(chatbot_html, height=720, scrolling=False)

# Page Contact
elif menu == "📞 Contact":
    st.subheader("Contactez-nous")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="service-card">
            <h3>📍 Adresse</h3>
            <p>Avenue Hassan II<br>Fès 30000<br>Maroc</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <h3>📞 Téléphone</h3>
            <p>Standard: +212 535 00 00 00<br>Urgences: +212 535 00 00 00</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <h3>📧 Email</h3>
            <p>contact@avicenne-fes.ma<br>info@avicenne-fes.ma</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### Envoyez-nous un message")
        with st.form("contact_form"):
            nom = st.text_input("Nom complet")
            email = st.text_input("Email")
            telephone = st.text_input("Téléphone")
            message = st.text_area("Message", height=150)
            
            submit = st.form_submit_button("📨 Envoyer")
            
            if submit:
                if nom and email and message:
                    st.success("✅ Message envoyé avec succès! Nous vous répondrons dans les plus brefs délais.")
                else:
                    st.error("❌ Veuillez remplir tous les champs obligatoires.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; color: #666;">
    <p><strong>Clinique Avicenne - Fès</strong></p>
    <p>© 2024 Tous droits réservés | Votre santé, notre priorité</p>
</div>
""", unsafe_allow_html=True)