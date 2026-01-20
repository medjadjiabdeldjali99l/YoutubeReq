import streamlit as st
import pandas as pd
from backend import get_videos_for_course, get_all_videos, COURSES
import plotly.express as px

# Configuration de la page
st.set_page_config(
    page_title="Tutoriels YouTube Mathématiques Algérie",
    page_icon="📚",
    layout="wide"
)

# CSS personnalisé
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
    }
    .video-card {
        border: 1px solid #ddd;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        background-color: #f9f9f9;
    }
    .course-title {
        color: #2E86C1;
        font-size: 1.5em;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Titre
st.title("📚 Tutoriels YouTube - Mathématiques Algériennes")
st.markdown("""
    <div style='background-color: #E8F4F8; padding: 20px; border-radius: 10px; margin: 20px 0;'>
    <h3 style='color: #2C3E50;'>🎯 Objectif</h3>
    <p>Trouvez les meilleures vidéos YouTube pour chaque cours de mathématiques selon le programme algérien (CEM & Lycée).</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2991/2991148.png", width=100)
    st.title("Navigation")
    
    menu = st.selectbox(
        "Choisir une option:",
        ["🏠 Accueil", "📖 Par Cours", "📊 Statistiques", "📥 Exporter les Données"]
    )
    
    st.markdown("---")
    st.markdown("### 📋 Filtres")
    niveau_selected = st.selectbox(
        "Niveau scolaire:",
        ["Tous"] + list(COURSES.keys())
    )
    
    st.markdown("---")
    st.markdown("### ℹ️ À propos")
    st.info("""
        Cette application utilise l'API YouTube pour trouver
        les vidéos éducatives en arabe adaptées au programme
        algérien de mathématiques.
    """)

# Page Accueil
if menu == "🏠 Accueil":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("Bienvenue !")
        st.markdown("""
            ### Comment utiliser cette application :
            
            1. **Par Cours** : Sélectionnez un cours spécifique pour voir les vidéos recommandées
            2. **Statistiques** : Visualisez les données des vidéos collectées
            3. **Exporter** : Téléchargez toutes les données en format Excel
            
            ### 📈 Données disponibles :
            - **7 niveaux** scolaires (CEM + Lycée)
            - **21 cours** de mathématiques
            - **3 vidéos recommandées** par cours
            - **Total : 63 vidéos** sélectionnées
        """)
    
    with col2:
        st.header("Niveaux disponibles")
        for niveau in COURSES.keys():
            with st.expander(f"📘 {niveau}"):
                for cours in COURSES[niveau]:
                    st.write(f"• {cours}")

# Page Par Cours
elif menu == "📖 Par Cours":
    st.header("Rechercher par Cours")
    
    # Sélection du niveau
    niveau = st.selectbox("Sélectionnez le niveau:", list(COURSES.keys()))
    
    if niveau:
        # Sélection du cours
        cours = st.selectbox("Sélectionnez le cours:", COURSES[niveau])
        
        if st.button("🔍 Rechercher les vidéos", type="primary"):
            with st.spinner(f"Recherche des vidéos pour {cours}..."):
                videos = get_videos_for_course(cours, niveau)
                
                if videos:
                    st.success(f"✅ {len(videos)} vidéos trouvées !")
                    
                    for idx, video in enumerate(videos, 1):
                        with st.container():
                            col1, col2 = st.columns([1, 3])
                            
                            with col1:
                                st.image(video["thumbnail"], width=120)
                            
                            with col2:
                                st.markdown(f"""
                                <div class='video-card'>
                                    <h4>🎬 {video['video_title']}</h4>
                                    <p><strong>Chaîne:</strong> {video['channel_name']}</p>
                                    <p><strong>Vues:</strong> {video['views']:,} 👁️</p>
                                    <p><strong>Likes:</strong> {video['likes']:,} 👍</p>
                                    <a href="https://youtube.com/watch?v={video['video_id']}" target="_blank">
                                        <button style="background-color: #FF0000; color: white; padding: 8px 15px; border: none; border-radius: 5px; cursor: pointer;">
                                            ▶️ Regarder sur YouTube
                                        </button>
                                    </a>
                                </div>
                                """, unsafe_allow_html=True)
                else:
                    st.warning("Aucune vidéo trouvée pour ce cours.")

# Page Statistiques
elif menu == "📊 Statistiques":
    st.header("📈 Statistiques des Vidéos")
    
    if st.button("🔄 Charger toutes les données", type="primary"):
        with st.spinner("Collecte des données en cours..."):
            all_videos = get_all_videos()
            
            if all_videos:
                df = pd.DataFrame(all_videos)
                
                # Métriques
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Total Vidéos", len(df))
                with col2:
                    st.metric("Total Vues", f"{df['views'].sum():,}")
                with col3:
                    st.metric("Total Likes", f"{df['likes'].sum():,}")
                with col4:
                    st.metric("Cours couverts", df['cours'].nunique())
                
                # Graphique 1: Vues par niveau
                fig1 = px.bar(
                    df.groupby('niveau')['views'].sum().reset_index(),
                    x='niveau',
                    y='views',
                    title='Total des vues par niveau',
                    color='niveau'
                )
                st.plotly_chart(fig1, use_container_width=True)
                
                # Graphique 2: Top 10 chaînes
                top_channels = df.groupby('channel_name').agg({
                    'video_id': 'count',
                    'views': 'sum'
                }).nlargest(10, 'video_id').reset_index()
                
                fig2 = px.bar(
                    top_channels,
                    x='channel_name',
                    y='video_id',
                    title='Top 10 chaînes par nombre de vidéos',
                    hover_data=['views']
                )
                st.plotly_chart(fig2, use_container_width=True)
                
                # Tableau des données
                st.subheader("📋 Tableau des données")
                st.dataframe(df[['niveau', 'cours', 'video_title', 'channel_name', 'views', 'likes']])
            else:
                st.error("Erreur lors de la collecte des données.")

# Page Export
elif menu == "📥 Exporter les Données":
    st.header("📥 Exporter les Données")
    
    st.info("""
    Cette fonctionnalité collecte toutes les données depuis YouTube.
    ⚠️ **Attention** : Cela utilise votre quota API (environ 2,100 points).
    """)
    
    if st.button("🚀 Exporter toutes les données vers Excel", type="primary"):
        with st.spinner("Export en cours... Cela peut prendre quelques minutes"):
            all_videos = get_all_videos()
            
            if all_videos:
                df = pd.DataFrame(all_videos)
                
                # Réorganiser les colonnes
                df = df[['niveau', 'cours', 'video_title', 'channel_name', 
                        'views', 'likes', 'video_id', 'channel_id', 'thumbnail']]
                
                # Générer le fichier Excel
                excel_file = "youtube_tutoriels_maths.xlsx"
                df.to_excel(excel_file, index=False)
                
                # Téléchargement
                with open(excel_file, "rb") as f:
                    st.download_button(
                        label="📥 Télécharger le fichier Excel",
                        data=f,
                        file_name=excel_file,
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                
                st.success(f"✅ {len(df)} vidéos exportées avec succès !")
                st.dataframe(df.head(10))
            else:
                st.error("Erreur lors de l'export des données.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>📚 Application développée pour les élèves algériens - Tutoriels YouTube Mathématiques</p>
    <p>⚠️ Les données sont mises en cache pour économiser le quota API</p>
</div>
""", unsafe_allow_html=True)