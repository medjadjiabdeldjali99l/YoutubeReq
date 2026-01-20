# # from googleapiclient.discovery import build
# # import pandas as pd

# # API_KEY = "AIzaSyAIcNUHpnNu_0eDkSGyHFSjZO5Nzwlw2os"
# # youtube = build("youtube", "v3", developerKey=API_KEY)

# # # SEARCH_CONFIG = {
# # #     "4eme_CEM": [
# # #         "math 4eme cem",
# # #         "رياضيات الرابعة متوسط"
# # #         "math bem"
# # #     ],
# # #     "3eme_Lycee": [
# # #         "math 3eme lycee",
# # #         "رياضيات الثالثة ثانوي",
# # #         "math bac"
# # #     ]
# # # }


# # SEARCH_CONFIG = {
# #     # 🟢 CEM
# #     "1ere_CEM": [
# #         "رياضيات الأولى متوسط",
# #         "رياضيات السنة الأولى متوسط الجزائر"
# #     ],
# #     "2eme_CEM": [
# #         "رياضيات الثانية متوسط",
# #         "رياضيات السنة الثانية متوسط الجزائر"
# #     ],
# #     "3eme_CEM": [
# #         "رياضيات الثالثة متوسط",
# #         "رياضيات السنة الثالثة متوسط الجزائر"
# #     ],
# #     "4eme_CEM": [
# #         "رياضيات الرابعة متوسط",
# #         "رياضيات شهادة التعليم المتوسط",
# #         "رياضيات BEM الجزائر"
# #     ],

# #     # 🔵 LYCEE
# #     "1ere_Lycee": [
# #         "رياضيات الأولى ثانوي",
# #         "رياضيات السنة الأولى ثانوي الجزائر"
# #     ],
# #     "2eme_Lycee": [
# #         "رياضيات الثانية ثانوي",
# #         "رياضيات السنة الثانية ثانوي الجزائر"
# #     ],
# #     "3eme_Lycee": [
# #         "رياضيات الثالثة ثانوي",
# #         "رياضيات شهادة البكالوريا الجزائر",
# #         "رياضيات BAC الجزائر"
# #     ]
# # }


# # def search_channels(query, max_results=10):
# #     request = youtube.search().list(
# #         q=query,
# #         part="snippet",
# #         type="channel",
# #         maxResults=max_results
# #     )
# #     response = request.execute()

# #     channel_ids = []
# #     for item in response["items"]:
# #         channel_ids.append(item["snippet"]["channelId"])

# #     return list(set(channel_ids))

# # def get_channel_stats(channel_id):
# #     request = youtube.channels().list(
# #         part="snippet,statistics",
# #         id=channel_id
# #     )
# #     response = request.execute()

# #     if not response["items"]:
# #         return None

# #     item = response["items"][0]
# #     stats = item["statistics"]

# #     return {
# #         "channel_id": channel_id,
# #         "channel_name": item["snippet"]["title"],
# #         "subscribers": int(stats.get("subscriberCount", 0)),
# #         "views": int(stats.get("viewCount", 0)),
# #         "videos": int(stats.get("videoCount", 0))
# #     }

# # data = []

# # for year, queries in SEARCH_CONFIG.items():
# #     found_channels = set()

# #     for q in queries:
# #         found_channels.update(search_channels(q))

# #     for channel_id in found_channels:
# #         stats = get_channel_stats(channel_id)
# #         if stats:
# #             stats["year"] = year
# #             data.append(stats)

# # df = pd.DataFrame(data)

# # # 🔢 SCORE
# # df["score"] = (
# #     df["views"] * 0.4 +
# #     df["subscribers"] * 0.4 +
# #     df["videos"] * 0.2
# # )


# # # # 🔝 CLASSEMENT
# # # df = df.sort_values(["year", "score"], ascending=[True, False])


# # # 🔝 CLASSEMENT + LIMITATION À 10 CHAÎNES PAR NIVEAU
# # df = (
# #     df.sort_values(["year", "score"], ascending=[True, False])
# #       .groupby("year")
# #       .head(10)
# # )


# # # 💾 EXPORT
# # df.to_excel("classement_chaines_math_auto.xlsx", index=False)

# # print("✅ Classement automatique généré")





# #1 video ala fois 

# # from googleapiclient.discovery import build
# # import pandas as pd

# # API_KEY = "AIzaSyAIcNUHpnNu_0eDkSGyHFSjZO5Nzwlw2os"
# # youtube = build("youtube", "v3", developerKey=API_KEY)

# # # 🔹 Cours + niveau
# # COURSES = {
# #     "4eme_CEM": [
# #         "الجمع والطرح",
# #         "الكسور",
# #         "المعادلات البسيطة"
# #     ],
# #     "3eme_Lycee": [
# #         "الدوال",
# #         "المعادلات التربيعية"
# #     ]
# # }

# # # 🔹 Recherche vidéos
# # def search_videos(query, max_results=10):
# #     request = youtube.search().list(
# #         q=query,
# #         part="snippet",
# #         type="video",
# #         maxResults=max_results,
# #         relevanceLanguage="ar",
# #         regionCode="DZ"
# #     )
# #     response = request.execute()
# #     return [item["id"]["videoId"] for item in response["items"]]

# # # 🔹 Stats vidéo + chaîne
# # def get_video_stats(video_id):
# #     request = youtube.videos().list(
# #         part="snippet,statistics",
# #         id=video_id
# #     )
# #     response = request.execute()
# #     if not response["items"]:
# #         return None
# #     item = response["items"][0]
# #     stats = item["statistics"]
# #     snippet = item["snippet"]

# #     return {
# #         "video_id": video_id,
# #         "video_title": snippet["title"],
# #         "channel_id": snippet["channelId"],
# #         "channel_name": snippet["channelTitle"],
# #         "views": int(stats.get("viewCount", 0)),
# #         "likes": int(stats.get("likeCount", 0)) if "likeCount" in stats else 0
# #     }

# # data = []

# # # 🔹 Boucle principale
# # for level, courses in COURSES.items():
# #     for course in courses:
# #         video_ids = search_videos(f"{course} {level}", max_results=20)
# #         best_score = 0
# #         best_video = None
# #         for vid in video_ids:
# #             stats = get_video_stats(vid)
# #             if stats:
# #                 stats["score"] = stats["views"]*0.6 + stats["likes"]*0.4
# #                 if stats["score"] > best_score:  # on garde la meilleure vidéo par cours
# #                     best_score = stats["score"]
# #                     best_video = stats
# #         if best_video:
# #             best_video["cours"] = course
# #             best_video["niveau"] = level
# #             data.append(best_video)

# # df = pd.DataFrame(data)

# # # 🔹 Export Excel
# # df = df[["niveau", "cours", "video_title", "channel_name", "views", "likes", "score"]]
# # df.to_excel("recommandation_videos_par_cours.xlsx", index=False)

# # print("✅ Recommandation vidéos par cours générée !")










# from googleapiclient.discovery import build
# import pandas as pd


# API_KEY = "AIzaSyAIcNUHpnNu_0eDkSGyHFSjZO5Nzwlw2os"










# # youtube = build("youtube", "v3", developerKey=API_KEY)

# # # 🔹 Cours + niveau
# # COURSES = {
# #     # CEM
# #     "1ere_CEM": ["الجمع والطرح", "الكسور", "المعادلات البسيطة"],
# #     "2eme_CEM": ["المعادلات", "الهندسة", "النسب"],
# #     "3eme_CEM": ["الدوال", "الجبر", "الإحصاء"],
# #     "4eme_CEM": ["المعادلات الخطية", "BEM الرياضيات", "التناسب"],

# #     # Lycée
# #     "1ere_Lycee": ["الدوال", "الهندسة التحليلية", "الاحتمالات"],
# #     "2eme_Lycee": ["المعادلات التربيعية", "التكامل", "المصفوفات"],
# #     "3eme_Lycee": ["المعادلات التفاضلية", "التكاملات", "الدوال اللوغاريتمية"] 
# # }

# # # 🔹 Recherche vidéos
# # def search_videos(query, max_results=20):
# #     request = youtube.search().list(
# #         q=query,
# #         part="snippet",
# #         type="video",
# #         maxResults=max_results,
# #         relevanceLanguage="ar",
# #         regionCode="DZ"
# #     )
# #     response = request.execute()
# #     return [item["id"]["videoId"] for item in response["items"]]

# # # 🔹 Stats vidéo + chaîne
# # def get_video_stats(video_id):
# #     request = youtube.videos().list(
# #         part="snippet,statistics",
# #         id=video_id
# #     )
# #     response = request.execute()
# #     if not response["items"]:
# #         return None
# #     item = response["items"][0]
# #     stats = item["statistics"]
# #     snippet = item["snippet"]

# #     return {
# #         "video_id": video_id,
# #         "video_title": snippet["title"],
# #         "channel_id": snippet["channelId"],
# #         "channel_name": snippet["channelTitle"],
# #         "views": int(stats.get("viewCount", 0)),
# #         "likes": int(stats.get("likeCount", 0)) if "likeCount" in stats else 0
# #     }

# # data = []

# # # 🔹 Boucle principale (3 meilleures vidéos par cours)
# # for level, courses in COURSES.items():
# #     for course in courses:
# #         video_ids = search_videos(f"{course} {level}", max_results=10)
# #         video_stats_list = []
# #         for vid in video_ids:
# #             stats = get_video_stats(vid)
# #             if stats:
# #                 stats["score"] = stats["views"]*0.6 + stats["likes"]*0.4
# #                 video_stats_list.append(stats)
        
# #         # Trier par score et garder top 3
# #         top_videos = sorted(video_stats_list, key=lambda x: x["score"], reverse=True)[:3]
# #         for video in top_videos:
# #             video["cours"] = course
# #             video["niveau"] = level
# #             data.append(video)

# # df = pd.DataFrame(data)

# # # 🔹 Export Excel
# # df = df[["niveau", "cours", "video_title", "channel_name", "views", "likes", "score"]]
# # df.to_excel("recommandation_videos_par_cours.xlsx", index=False)

# # print("✅ Recommandation vidéos par cours générée avec 3 vidéos par cours !")
























# #chatgpt 3 video a la fois 

# # youtube = build("youtube", "v3", developerKey=API_KEY)

# # # 🔹 Cours + niveau
# # COURSES = {
# #     # CEM
# #     "1ere_CEM": ["الجمع والطرح", "الكسور", "المعادلات البسيطة"],
# #     "2eme_CEM": ["المعادلات", "الهندسة", "النسب"],
# #     "3eme_CEM": ["الدوال", "الجبر", "الإحصاء"],
# #     "4eme_CEM": ["المعادلات الخطية", "BEM الرياضيات", "التناسب"],

# #     # Lycée
# #     "1ere_Lycee": ["الدوال", "الهندسة التحليلية", "الاحتمالات"],
# #     "2eme_Lycee": ["المعادلات التربيعية", "التكامل", "المصفوفات"],
# #     "3eme_Lycee": ["المعادلات التفاضلية", "التكاملات", "الدوال اللوغاريتمية"] 
# # }

# # # 🔹 Recherche vidéos (on fait confiance à YouTube)
# # def search_videos(query, max_results=3):
# #     request = youtube.search().list(
# #         q=query,
# #         part="snippet",
# #         type="video",
# #         maxResults=max_results,
# #         relevanceLanguage="ar",
# #         regionCode="DZ"
# #     )
# #     response = request.execute()
# #     return [item["id"]["videoId"] for item in response["items"]]

# # # 🔹 Stats vidéo + chaîne
# # def get_video_stats(video_id):
# #     request = youtube.videos().list(
# #         part="snippet,statistics",
# #         id=video_id
# #     )
# #     response = request.execute()
# #     if not response["items"]:
# #         return None

# #     item = response["items"][0]
# #     snippet = item["snippet"]
# #     stats = item["statistics"]

# #     return {
# #         "video_id": video_id,
# #         "video_title": snippet["title"],
# #         "channel_id": snippet["channelId"],
# #         "channel_name": snippet["channelTitle"],
# #         "views": int(stats.get("viewCount", 0)),
# #         "likes": int(stats.get("likeCount", 0)) if "likeCount" in stats else 0
# #     }

# # data = []

# # # 🔹 Boucle principale (TOP 3 selon YouTube)
# # for level, courses in COURSES.items():
# #     for course in courses:
# #         video_ids = search_videos(f"{course} {level}", max_results=3)
# #         for vid in video_ids:
# #             stats = get_video_stats(vid)
# #             if stats:
# #                 stats["cours"] = course
# #                 stats["niveau"] = level
# #                 data.append(stats)

# # df = pd.DataFrame(data)

# # # 🔹 Export Excel
# # df = df[["niveau", "cours", "video_title", "channel_name", "views", "likes"]]
# # df.to_excel("recommandation_videos_par_cours.xlsx", index=False)

# # print("✅ Recommandation vidéos par cours générée (algorithme YouTube uniquement)")





# # Initialiser l'API YouTube
# youtube = build("youtube", "v3", developerKey=API_KEY)

# # 🔹 Cours + niveau
# COURSES = {
#     # CEM
#     "1ere_CEM": ["الجمع والطرح", "الكسور", "المعادلات البسيطة"],
#     "2eme_CEM": ["المعادلات", "الهندسة", "النسب"],
#     "3eme_CEM": ["الدوال", "الجبر", "الإحصاء"],
#     "4eme_CEM": ["المعادلات الخطية", "BEM الرياضيات", "التناسب"],

#     # Lycée
#     "1ere_Lycee": ["الدوال", "الهندسة التحليلية", "الاحتمالات"],
#     "2eme_Lycee": ["المعادلات التربيعية", "التكامل", "المصفوفات"],
#     "3eme_Lycee": ["المعادلات التفاضلية", "التكاملات", "الدوال اللوغاريتمية"] 
# }

# # 🔹 Recherche vidéos
# def search_videos(query, max_results=3):  # Changé à 3 pour avoir exactement 3 vidéos
#     request = youtube.search().list(
#         q=query,
#         part="snippet",
#         type="video",
#         maxResults=max_results,
#         relevanceLanguage="ar",
#         regionCode="DZ"
#     )
#     response = request.execute()
#     return [item["id"]["videoId"] for item in response["items"]]

# # 🔹 Stats vidéo + chaîne
# def get_video_stats(video_id):
#     request = youtube.videos().list(
#         part="snippet,statistics",
#         id=video_id
#     )
#     response = request.execute()
#     if not response["items"]:
#         return None
#     item = response["items"][0]
#     stats = item["statistics"]
#     snippet = item["snippet"]

#     return {
#         "video_id": video_id,
#         "video_title": snippet["title"],
#         "channel_id": snippet["channelId"],
#         "channel_name": snippet["channelTitle"],
#         "views": int(stats.get("viewCount", 0)),
#         "likes": int(stats.get("likeCount", 0)) if "likeCount" in stats else 0
#     }

# data = []

# # 🔹 Boucle principale (3 vidéos par cours)
# for level, courses in COURSES.items():
#     for course in courses:
#         print(f"Recherche pour: {course} - {level}")
        
#         # Rechercher 3 vidéos directement
#         video_ids = search_videos(f"{course} {level}", max_results=3)
        
#         # Récupérer les statistiques pour chaque vidéo
#         for idx, vid in enumerate(video_ids):
#             stats = get_video_stats(vid)
#             if stats:
#                 # Ajouter les informations du cours et du niveau
#                 stats["cours"] = course
#                 stats["niveau"] = level
#                 stats["position"] = idx + 1  # 1ère, 2ème, 3ème vidéo
#                 data.append(stats)
        
#         # Petite pause pour éviter les limites de quota
#         import time
#         time.sleep(0.1)

# # Créer le DataFrame
# df = pd.DataFrame(data)

# # 🔹 Réorganiser les colonnes
# df = df[["niveau", "cours", "position", "video_title", "channel_name", "views", "likes", "video_id", "channel_id"]]

# # 🔹 Export Excel
# df.to_excel("recommandation_videos_par_cours.xlsx", index=False)

# print(f"✅ Export terminé ! {len(df)} vidéos sauvegardées dans 'recommandation_videos_par_cours.xlsx'")




# from googleapiclient.discovery import build
# import pandas as pd
# import time
# import json
# import os
# from datetime import datetime

# # Configuration
# CACHE_FILE = "youtube_cache.json"

# # Initialiser l'API
# API_KEY = "AIzaSyAIcNUHpnNu_0eDkSGyHFSjZO5Nzwlw2os"
# youtube = build("youtube", "v3", developerKey=API_KEY)

# # 🔹 Cours + niveau
# COURSES = {
#     "1ere_CEM": ["الجمع والطرح", "الكسور", "المعادلات البسيطة"],
#     "2eme_CEM": ["المعادلات", "الهندسة", "النسب"],
#     "3eme_CEM": ["الدوال", "الجبر", "الإحصاء"],
#     "4eme_CEM": ["المعادلات الخطية", "BEM الرياضيات", "التناسب"],
#     "1ere_Lycee": ["الدوال", "الهندسة التحليلية", "الاحتمالات"],
#     "2eme_Lycee": ["المعادلات التربيعية", "التكامل", "المصفوفات"],
#     "3eme_Lycee": ["المعادلات التفاضلية", "التكاملات", "الدوال اللوغاريتمية"]
# }

# def load_cache():
#     """Charger le cache depuis le fichier"""
#     if os.path.exists(CACHE_FILE):
#         with open(CACHE_FILE, 'r', encoding='utf-8') as f:
#             return json.load(f)
#     return {}

# def save_cache(cache):
#     """Sauvegarder le cache"""
#     with open(CACHE_FILE, 'w', encoding='utf-8') as f:
#         json.dump(cache, f, ensure_ascii=False, indent=2)

# def search_videos(query, max_results=3):
#     """Rechercher des vidéos avec cache"""
#     cache = load_cache()
#     cache_key = f"search_{query}_{max_results}"
    
#     # Vérifier le cache
#     if cache_key in cache:
#         print(f"Cache hit pour: {query}")
#         return cache[cache_key]
    
#     try:
#         request = youtube.search().list(
#             q=query,
#             part="snippet",
#             type="video",
#             maxResults=max_results,
#             relevanceLanguage="ar",
#             regionCode="DZ"
#         )
#         response = request.execute()
#         video_ids = [item["id"]["videoId"] for item in response["items"]]
        
#         # Mettre en cache
#         cache[cache_key] = video_ids
#         save_cache(cache)
        
#         return video_ids
#     except Exception as e:
#         print(f"Erreur recherche: {e}")
#         return []

# def get_video_stats_batch(video_ids):
#     """Récupérer les stats en batch (économie de quota)"""
#     if not video_ids:
#         return []
    
#     try:
#         ids_string = ",".join(video_ids)
#         request = youtube.videos().list(
#             part="snippet,statistics",
#             id=ids_string
#         )
#         response = request.execute()
        
#         videos_data = []
#         for item in response.get("items", []):
#             # videos_data.append({
#             #     "video_id": item["id"],
#             #     "video_title": item["snippet"]["title"],
#             #     "channel_id": item["snippet"]["channelId"],
#             #     "channel_name": item["snippet"]["channelTitle"],
#             #     "views": int(item["statistics"].get("viewCount", 0)),
#             #     "likes": int(item["statistics"].get("likeCount", 0)) if "likeCount" in item["statistics"] else 0,
#             #     "thumbnail": item["snippet"]["thumbnails"]["default"]["url"]
#             # })
#             video_id = item["id"]
#             videos_data.append({
#                 "video_id": video_id,
#                 "video_url": f"https://www.youtube.com/watch?v={video_id}",  # ✅ AJOUT
#                 "video_title": item["snippet"]["title"],
#                 "channel_id": item["snippet"]["channelId"],
#                 "channel_name": item["snippet"]["channelTitle"],
#                 "views": int(item["statistics"].get("viewCount", 0)),
#                 "likes": int(item["statistics"].get("likeCount", 0)) if "likeCount" in item["statistics"] else 0,
#                 "thumbnail": item["snippet"]["thumbnails"]["default"]["url"]
#             })
#         return videos_data
#     except Exception as e:
#         print(f"Erreur stats batch: {e}")
#         return []

# def get_videos_for_course(course, niveau):
#     """Obtenir les vidéos pour un cours spécifique"""
#     cache = load_cache()
#     cache_key = f"course_{course}_{niveau}"
    
#     # Vérifier le cache
#     if cache_key in cache:
#         return cache[cache_key]
    
#     # Rechercher les vidéos
#     query = f"{course} {niveau} رياضيات"
#     video_ids = search_videos(query, 3)
    
#     if not video_ids:
#         return []
    
#     # Récupérer les statistiques
#     videos_data = get_video_stats_batch(video_ids)
    
#     # Ajouter les métadonnées du cours
#     for video in videos_data:
#         video["cours"] = course
#         video["niveau"] = niveau
    
#     # Mettre en cache
#     cache[cache_key] = videos_data
#     save_cache(cache)
    
#     return videos_data

# def get_all_videos():
#     """Récupérer toutes les vidéos (pour export)"""
#     all_data = []
    
#     for niveau, courses in COURSES.items():
#         for course in courses:
#             videos = get_videos_for_course(course, niveau)
#             all_data.extend(videos)
#             time.sleep(1)  # Pause pour éviter le quota
    
#     return all_data





import os
import json
import time
import math
from datetime import datetime, timezone
from googleapiclient.discovery import build

# =========================
# CONFIG
# =========================
API_KEY = "AIzaSyAIcNUHpnNu_0eDkSGyHFSjZO5Nzwlw2os"

CACHE_FILE = "youtube_cache.json"

youtube = build("youtube", "v3", developerKey=API_KEY)

# =========================
# COURS PAR NIVEAU
# =========================
COURSES = {
    "1ere_CEM": ["الجمع والطرح", "الكسور", "المعادلات البسيطة"],
    "2eme_CEM": ["المعادلات", "الهندسة", "النسب"],
    "3eme_CEM": ["الدوال", "الجبر", "الإحصاء"],
    "4eme_CEM": ["المعادلات الخطية", "BEM الرياضيات", "التناسب"],
    "1ere_Lycee": ["الدوال", "الهندسة التحليلية", "الاحتمالات"],
    "2eme_Lycee": ["المعادلات التربيعية", "التكامل", "المصفوفات"],
    "3eme_Lycee": ["المعادلات التفاضلية", "التكاملات", "الدوال اللوغاريتمية"]
}

# =========================
# CACHE
# =========================
def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def make_json_safe(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    elif isinstance(obj, dict):
        return {k: make_json_safe(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [make_json_safe(v) for v in obj]
    else:
        return obj

def save_cache(cache):
    safe_cache = make_json_safe(cache)
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(safe_cache, f, ensure_ascii=False, indent=2)


# =========================
# SEARCH VIDEOS
# =========================
def search_videos(query, max_results=6):
    cache = load_cache()
    cache_key = f"search_{query}_{max_results}"

    if cache_key in cache:
        print(f"Cache hit: {query}")
        return cache[cache_key]

    try:
        request = youtube.search().list(
            q=query,
            part="snippet",
            type="video",
            maxResults=max_results,
            relevanceLanguage="ar",
            regionCode="DZ",
            order="relevance"
        )
        response = request.execute()

        video_ids = [item["id"]["videoId"] for item in response["items"]]

        cache[cache_key] = video_ids
        save_cache(cache)

        return video_ids
    except Exception as e:
        print(f"Erreur recherche: {e}")
        return []

# =========================
# VIDEO STATS (BATCH)
# =========================
def get_video_stats_batch(video_ids):
    if not video_ids:
        return []

    try:
        request = youtube.videos().list(
            part="snippet,statistics",
            id=",".join(video_ids)
        )
        response = request.execute()

        videos_data = []
        for item in response.get("items", []):
            published_at = item["snippet"]["publishedAt"]
            published_date = datetime.fromisoformat(
                published_at.replace("Z", "+00:00")
            )

            videos_data.append({
                "video_id": item["id"],
                "video_url": f"https://www.youtube.com/watch?v={item['id']}",
                "video_title": item["snippet"]["title"],
                "channel_id": item["snippet"]["channelId"],
                "channel_name": item["snippet"]["channelTitle"],
                "views": int(item["statistics"].get("viewCount", 0)),
                "likes": int(item["statistics"].get("likeCount", 0)) if "likeCount" in item["statistics"] else 0,
                "published_at": published_date,
                "thumbnail": item["snippet"]["thumbnails"]["default"]["url"]
            })

        return videos_data
    except Exception as e:
        print(f"Erreur stats batch: {e}")
        return []

# =========================
# SCORE
# =========================
def compute_video_score(video):
    from datetime import datetime, timezone
    import math

    now = datetime.now(timezone.utc)

    # 🔹 Récupération de published_at
    published_at = video.get("published_at")
    if isinstance(published_at, str):
        try:
            published_at = datetime.fromisoformat(published_at.replace("Z", "+00:00"))
        except Exception:
            # Si la string est corrompue, on donne un score minimal
            return 0
    elif not isinstance(published_at, datetime):
        # Cas ultra rare ou corrompu
        return 0

    # 🔹 Calcul de l'âge de la vidéo en jours
    age_days = (now - published_at).days

    # 🔹 Score de récence
    if age_days <= 180:
        recency_score = 1.0
    elif age_days <= 365:
        recency_score = 0.7
    elif age_days <= 730:
        recency_score = 0.4
    else:
        recency_score = 0.1

    # 🔹 Score des likes (logarithme pour lisser les gros nombres)
    likes_score = math.log(video.get("likes", 0) + 1)

    # 🔹 Score final
    return round(likes_score + recency_score, 3)


# =========================
# VIDEOS PAR COURS
# =========================
def get_videos_for_course(course, niveau):
    cache = load_cache()
    cache_key = f"course_{course}_{niveau}"

    if cache_key in cache:
        return cache[cache_key]

    query = f"{course} {niveau} رياضيات"
    video_ids = search_videos(query, max_results=6)

    videos_data = get_video_stats_batch(video_ids)

    for video in videos_data:
        video["score"] = compute_video_score(video)
        video["cours"] = course
        video["niveau"] = niveau

    videos_data.sort(key=lambda v: v["score"], reverse=True)
    videos_data = videos_data[:3]

    cache[cache_key] = videos_data
    save_cache(cache)

    return videos_data

# =========================
# ALL VIDEOS
# =========================
def get_all_videos():
    all_videos = []

    for niveau, courses in COURSES.items():
        for course in courses:
            print(f"Traitement: {niveau} - {course}")
            videos = get_videos_for_course(course, niveau)
            all_videos.extend(videos)
            time.sleep(1)

    return all_videos

# =========================
# MAIN
# =========================
if __name__ == "__main__":
    data = get_all_videos()

    with open("youtube_math_videos.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"\n✅ {len(data)} vidéos sauvegardées dans youtube_math_videos.json")
