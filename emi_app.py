
# import streamlit as st
# import requests
# import random

# # ---- APP CONFIG ----
# st.set_page_config(page_title="Eman's Happy Space 🌸", layout="wide")

# # ---- FETCH BACKGROUND IMAGE ----
# def get_random_background():
#     query = random.choice(["BTS", "Taylor Swift", "nature", "sky", "stars", "flowers", "aesthetic", "comfort"])
#     url = f"https://api.unsplash.com/photos/random?query={query}&client_id={st.secrets['UNSPLASH_ACCESS_KEY']}"
#     try:
#         res = requests.get(url)
#         data = res.json()
#         return data["urls"]["full"]
#     except:
#         return "https://images.unsplash.com/photo-1503264116251-35a269479413"

# bg_url = get_random_background()

# # ---- CUSTOM CSS ----
# page_bg = f"""
# <style>
# [data-testid="stAppViewContainer"] > .main {{
#   background-image: url("{bg_url}");
#   background-size: cover;
#   background-repeat: no-repeat;
#   background-attachment: fixed;
#   background-position: center;
# }}
# h1, h2, h3, p, label, div {{
#   color: white !important;
#   text-shadow: 1px 1px 2px #000;
# }}
# </style>
# """
# st.markdown(page_bg, unsafe_allow_html=True)

# # ---- GEMINI API FUNCTION ----
# def get_gemini_response(prompt):
#     url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"
#     headers = {"Content-Type": "application/json"}
#     params = {"key": st.secrets["GEMINI_API_KEY"]}
#     data = {"contents": [{"parts": [{"text": prompt}]}]}
#     try:
#         res = requests.post(url, headers=headers, params=params, json=data)
#         res_json = res.json()
#         return res_json["candidates"][0]["content"]["parts"][0]["text"]
#     except:
#         return "You're amazing, EMI. Remember, no storm lasts forever 💖"

# # ---- TITLE ----
# st.markdown("<h1 style='text-align:center;'>🌸 Welcome, Eman 💖</h1>", unsafe_allow_html=True)
# st.write("")

# # ---- MOTIVATIONAL QUOTE ----
# if st.button("💫 Inspire Me"):
#     prompt = "Give a short deep motivational quote or message reminding a 19-year-old girl named Eman of her worth, in an emotional, poetic tone."
#     quote = get_gemini_response(prompt)
#     st.markdown(f"### 💖 {quote}")

# # ---- MUSIC PLAYER ----
# st.markdown("### 🎵 Music & Playlists")
# song_input = st.text_input("Type any song or singer name:")
# if song_input:
#     search_query = song_input.replace(" ", "+")
#     youtube_embed = f"https://www.youtube.com/results?search_query={search_query}"
#     st.markdown(f"[Click here to explore 🎧 {song_input} on YouTube]({youtube_embed})")

# # ---- CHATBOT ----
# st.markdown("### 💬 Chat with your Comfort Bot")
# user_input = st.text_input("Say something or ask anything:")
# if user_input:
#     reply = get_gemini_response(f"Eman asked: {user_input}. Reply warmly, kindly, and positively.")
#     st.markdown(f"**Bot:** {reply}")

# # ---- FOOTER ----
# st.markdown("""
# ---
# <p style='text-align:center; font-size:16px;'>
# Made with 💖 by someone who truly cares about your smile, EMI 🌷
# </p>
# """, unsafe_allow_html=True)

# app.py
# import streamlit as st
# import google.generativeai as genai
# import requests
# import random
# import json
# import os
# from datetime import datetime

# # ---------------- APP CONFIG ----------------
# st.set_page_config(page_title="Eman's Happy Space 🌸", layout="wide")
# st.title("🌸 Hey Emi — Your Calm Space")
# st.write("A little place that changes to how you feel. Type a mood, ask the bot, or search a song.")

# # ---------------- KEYS & GEMINI ----------------
# if "GEMINI_API_KEY" not in st.secrets or "UNSPLASH_ACCESS_KEY" not in st.secrets:
#     st.error("Please add GEMINI_API_KEY and UNSPLASH_ACCESS_KEY to .streamlit/secrets.toml and reload.")
#     st.stop()

# genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
# MODEL_NAME = "gemini-1.5-flash"  # keeps earlier pattern; library handles calls

# # ---------------- CHAT HISTORY (persistent) ----------------
# HISTORY_FILE = "chat_history.json"

# def load_history():
#     if os.path.exists(HISTORY_FILE):
#         try:
#             with open(HISTORY_FILE, "r", encoding="utf-8") as f:
#                 return json.load(f)
#         except Exception:
#             return []
#     return []

# def save_history(history):
#     try:
#         with open(HISTORY_FILE, "w", encoding="utf-8") as f:
#             json.dump(history, f, ensure_ascii=False, indent=2)
#     except Exception:
#         pass

# history = load_history()

# # ---------------- UTILS: Gemini wrapper ----------------
# def get_ai_text(prompt: str, max_output_tokens: int = 256) -> str:
#     """Return Gemini text using google.generativeai library; safe fallback on error."""
#     try:
#         model = genai.GenerativeModel(MODEL_NAME)
#         response = model.generate_content(prompt)
#         text = response.text.strip() if hasattr(response, "text") else str(response)
#         if not text:
#             raise ValueError("Empty response")
#         return text
#     except Exception as e:
#         # fallback gentle default
#         return "You're deeply seen and loved, Emi — even when it doesn't feel like it. 💖"

# # ---------------- BACKGROUND (Unsplash dynamic) ----------------
# def fetch_unsplash_random(query):
#     """Return a URL of a random Unsplash image for the given query using the access key."""
#     access_key = st.secrets["UNSPLASH_ACCESS_KEY"]
#     try:
#         url = f"https://api.unsplash.com/photos/random?query={query}&client_id={access_key}"
#         res = requests.get(url, timeout=10)
#         data = res.json()
#         return data.get("urls", {}).get("full") or f"https://source.unsplash.com/1600x900/?{query.replace(' ', ',')}"
#     except Exception:
#         return f"https://source.unsplash.com/1600x900/?{query.replace(' ', ',')}"


# # ---------------- MOOD THEMES ----------------
# MOOD_MAP = {
#     "happy": {
#         "queries": ["pastel sunset", "field of flowers", "sunlit sky", "bright aesthetic"],
#         "music_tip": "upbeat pop / feel-good songs",
#         "tone": "cheerful and warm"
#     },
#     "sad": {
#         "queries": ["soft rain", "calm rainy window", "quiet night", "gentle sea"],
#         "music_tip": "soft acoustic / calming instrumentals",
#         "tone": "gentle and soothing"
#     },
#     "anxious": {
#         "queries": ["soft clouds", "calm forest", "quiet lake", "gentle mist"],
#         "music_tip": "ambient / slow breathing music",
#         "tone": "reassuring and grounding"
#     },
#     "lonely": {
#         "queries": ["cozy room", "warm light", "tea by window", "soft lamp light"],
#         "music_tip": "warm vocals and soft songs",
#         "tone": "comforting and companion-like"
#     },
#     "nostalgic": {
#         "queries": ["vintage film", "golden hour", "old photos aesthetic"],
#         "music_tip": "acoustic, old favorites, soft ballads",
#         "tone": "gentle, reflective"
#     },
#     "calm": {
#         "queries": ["quiet beach", "moonlit sky", "starlit night"],
#         "music_tip": "ambient / sleep music / nature sounds",
#         "tone": "peaceful and slow"
#     },
#     # default
#     "default": {
#         "queries": ["dreamy sky", "pastel clouds", "soft flowers", "aesthetic"],
#         "music_tip": "soft playlists and poetic songs",
#         "tone": "warm and kind"
#     }
# }

# def pick_mood_theme(mood_text):
#     """Return a theme dict based on text (simple keyword matching)."""
#     mood_text = (mood_text or "").lower()
#     for mood in MOOD_MAP:
#         if mood != "default" and mood in mood_text:
#             return MOOD_MAP[mood], mood
#     # try to find matching word
#     words = mood_text.split()
#     for w in words:
#         if w in MOOD_MAP:
#             return MOOD_MAP[w], w
#     return MOOD_MAP["default"], "default"

# # ---------------- RUN UI ----------------
# # left column: controls, right column: conversation & media
# col1, col2 = st.columns([1, 1.2])

# with col1:
#     st.subheader("🎯 Tell me your mood (or just a word)")
#     mood_input = st.text_input("How are you feeling, Emi? (e.g., sad, calm, happy, anxious)", key="mood_input")
#     submit_mood = st.button("Apply Mood Theme")

#     st.markdown("---")
#     st.subheader("🎵 Play a song or artist")
#     song_input = st.text_input("Song or artist name (type & press play)", key="song_input")
#     if st.button("Play", key="play_button"):
#         if song_input:
#             q = song_input.strip()
#             # Use YouTube search embed listType=search
#             embed_url = f"https://www.youtube.com/embed?listType=search&list={requests.utils.requote_uri(q)}"
#             st.session_state["embed_url"] = embed_url
#         else:
#             st.warning("Type a song or artist name first.")

#     st.markdown("---")
#     st.subheader("💬 Chat with Comfort Bot")
#     user_msg = st.text_input("Write to the bot and press Send", key="user_msg")
#     if st.button("Send", key="send_btn"):
#         if user_msg:
#             # add to history
#             entry = {
#                 "time": datetime.utcnow().isoformat(),
#                 "from": "user",
#                 "text": user_msg
#             }
#             history.append(entry)
#             save_history(history)

#             # Build prompt including last few messages from history to maintain context
#             recent_msgs = history[-6:]  # small context
#             context_text = "\n".join([f"{m['from']}: {m['text']}" for m in recent_msgs])
#             prompt = (
#                 f"You are a kind, warm, emotionally intelligent friend named Emi's comfort bot. "
#                 f"Use gentle, supportive, non-judgmental language. Keep responses short (2-4 sentences). "
#                 f"Conversation history:\n{context_text}\nBot: "
#             )
#             bot_reply = get_ai_text(prompt)
#             history.append({"time": datetime.utcnow().isoformat(), "from": "bot", "text": bot_reply})
#             save_history(history)
#             st.experimental_rerun()  # refresh so conversation appears on right column

#     st.markdown("---")
#     if st.button("Clear Conversation (local)"):
#         history = []
#         save_history(history)
#         st.success("Conversation cleared locally.")
#         st.experimental_rerun()

# with col2:
#     # Determine theme (either from mood input or random default)
#     if st.session_state.get("applied_mood") is None:
#         st.session_state["applied_mood"] = "default"

#     if submit_mood and mood_input:
#         theme, detected = pick_mood_theme(mood_input)
#         st.session_state["applied_mood"] = detected
#         st.success(f"Applied mood theme: {detected}")

#     # get theme
#     theme_obj, theme_key = pick_mood_theme(st.session_state.get("applied_mood", "default"))
#     query_choice = random.choice(theme_obj["queries"])
#     bg_url = fetch_unsplash_random(query_choice)

#     # inject background CSS (safe: changes visually)
#     page_bg_style = f"""
#     <style>
#     [data-testid="stAppViewContainer"] > .main {{
#       background-image: url("{bg_url}");
#       background-size: cover;
#       background-position: center;
#       background-repeat: no-repeat;
#       background-attachment: fixed;
#     }}
#     .stApp {{ background-color: rgba(0,0,0,0.2); }}
#     </style>
#     """
#     st.markdown(page_bg_style, unsafe_allow_html=True)

#     # Show greeting + AI-generated quote tuned to mood tone
#     st.markdown(f"### Hello Emi — mood: **{theme_key}**")
#     # prompt for Gemini tuned to mood
#     quote_prompt = (
#         f"Write a short (one to two sentences) deeply emotional, healing, and uplifting quote for a 19-year-old girl named Eman (Emi). "
#         f"Tone: {theme_obj['tone']}. Keep it gentle and honest."
#     )
#     quote_text = get_ai_text(quote_prompt)
#     st.markdown(f"## ✨ {quote_text}")

#     # show music tip
#     st.markdown(f"**Suggested music type:** {theme_obj['music_tip']}")

#     # Show music embed if set
#     if st.session_state.get("embed_url"):
#         st.markdown("---")
#         st.markdown("### Now Playing")
#         st.video(st.session_state["embed_url"])

#     # Show playable quick playlist suggestions (search links)
#     st.markdown("---")
#     st.markdown("### Quick playlists & poetry")
#     sample_artists = ["BTS", "Taylor Swift", "Lo-fi girl", "Piano instrumentals"]
#     for art in sample_artists:
#         q = requests.utils.requote_uri(art + " playlist")
#         url = f"https://www.youtube.com/results?search_query={q}"
#         st.markdown(f"- [{art} playlist]({url})")

#     # Conversation history display (most recent first)
#     st.markdown("---")
#     st.markdown("### Conversation (persists locally)")
#     if history:
#         for msg in history[-30:]:
#             who = "You" if msg["from"] == "user" else "Bot"
#             time_str = msg.get("time", "")[:19].replace("T", " ")
#             if msg["from"] == "user":
#                 st.markdown(f"**{who} ({time_str}):** {msg['text']}")
#             else:
#                 st.markdown(f"> **{who} ({time_str}):** {msg['text']}")
#     else:
#         st.info("No conversation yet. Say hi to the bot!")

# # ---------------- FOOTER ----------------
# st.markdown("---")
# st.markdown("<p style='text-align:center;'>Made with ❤️ — keep Emi safe and loved. All answers are kind and meant for comfort, not professional advice.</p>", unsafe_allow_html=True)

# emi_final_app.py
# import streamlit as st
# import requests
# import random
# import json
# import os
# import textwrap
# from datetime import datetime

# # -----------------------------
# # App config
# # -----------------------------
# st.set_page_config(page_title="Emi — Your Calm Space 💖", layout="wide", page_icon="💫")
# st.markdown("""<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">""", unsafe_allow_html=True)

# # -----------------------------
# # Constants & files
# # -----------------------------
# HISTORY_FILE = "chat_history.json"
# DEFAULT_FALLBACK_IMAGES = [
#     "https://images.unsplash.com/photo-1503264116251-35a269479413",
#     "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
#     "https://images.unsplash.com/photo-1506744038136-46273834b3fb"
# ]

# # -----------------------------
# # Utilities: persistent chat history
# # -----------------------------
# def load_history():
#     if os.path.exists(HISTORY_FILE):
#         try:
#             with open(HISTORY_FILE, "r", encoding="utf-8") as f:
#                 return json.load(f)
#         except Exception:
#             return []
#     return []

# def save_history(history):
#     try:
#         with open(HISTORY_FILE, "w", encoding="utf-8") as f:
#             json.dump(history, f, ensure_ascii=False, indent=2)
#     except Exception:
#         pass

# history = load_history()

# # -----------------------------
# # Utilities: Unsplash random images
# # -----------------------------
# def fetch_unsplash_images(n=4, topics=None):
#     """Return up to n image URLs from Unsplash randomized by topics.
#        Falls back to source.unsplash or predefined images on error."""
#     if topics is None:
#         topics = ["bts", "taylor swift", "aesthetic pastel", "calm sky", "flowers", "soft sunset", "cozy bedroom"]
#     access_key = st.secrets.get("UNSPLASH_ACCESS_KEY")
#     images = []
#     if access_key:
#         for _ in range(n):
#             q = random.choice(topics)
#             try:
#                 # Use client_id param in URL for simplicity
#                 url = f"https://api.unsplash.com/photos/random?query={requests.utils.requote_uri(q)}&client_id={access_key}&orientation=landscape"
#                 r = requests.get(url, timeout=8)
#                 data = r.json()
#                 img = data.get("urls", {}).get("full")
#                 if img:
#                     images.append(img)
#             except Exception:
#                 # skip this one; we'll fallback later if none
#                 pass
#     # fallback to source or defaults if not enough images
#     while len(images) < n:
#         # Source endpoint gets a new image each time - good fallback
#         q = random.choice(topics)
#         images.append(f"https://source.unsplash.com/1600x900/?{requests.utils.requote_uri(q)}")
#     return images

# # -----------------------------
# # Utilities: Gemini text (generate content)
# # -----------------------------
# def get_gemini_text(prompt: str, max_tokens: int = 256) -> str:
#     """Call Generative Language (Gemini) via REST endpoint using API key in secrets.
#        Returns friendly fallback if anything goes wrong."""
#     api_key = st.secrets.get("GEMINI_API_KEY")
#     if not api_key:
#         return "💖 Put your GEMINI_API_KEY in .streamlit/secrets.toml to get dynamic emotional messages."
#     try:
#         url = "https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent"
#         headers = {"Content-Type": "application/json"}
#         payload = {
#             "temperature": 0.8,
#             "candidate_count": 1,
#             "max_output_tokens": max_tokens,
#             "contents": [{"parts": [{"text": prompt}]}],
#         }
#         res = requests.post(f"{url}?key={api_key}", headers=headers, json=payload, timeout=12)
#         res.raise_for_status()
#         j = res.json()
#         # safe navigation
#         text = j.get("candidates", [{}])[0].get("content", {}).get("parts", [])[0].get("text")
#         if not text:
#             raise ValueError("Empty response")
#         return text.strip()
#     except Exception as e:
#         # friendly fallback message
#         return "You are seen, you are valuable, and it's okay to take small steps today. 💖"

# # -----------------------------
# # UI: Background slideshow with crossfade (CSS + stacked divs)
# # -----------------------------
# def set_background_slideshow(image_urls):
#     # create CSS with stacked absolute divs that fade in/out using animation delays
#     css_parts = []
#     for i, url in enumerate(image_urls):
#         css_parts.append(f"""
#             .bg{i} {{
#                 background-image: url('{url}');
#                 background-size: cover;
#                 background-position: center;
#                 background-attachment: fixed;
#                 position: fixed;
#                 inset: 0;
#                 z-index: -{10 + i};
#                 animation: fadeAnimation {len(image_urls)*10}s ease-in-out infinite;
#                 animation-delay: {-i*3}s;
#             }}
#         """)
#     css = """
#     <style>
#     /* basic reset */
#     .bg-holder {{ position: fixed; inset:0; z-index: -20; }}
#     {bgstyles}
#     @keyframes fadeAnimation {{
#       0% {{opacity: 0}}
#       10% {{opacity: 1}}
#       40% {{opacity: 1}}
#       50% {{opacity: 0}}
#       100% {{opacity: 0}}
#     }}
#     /* glass container */
#     .glass {{
#         margin: 40px auto;
#         max-width: 1100px;
#         background: linear-gradient(180deg, rgba(255,255,255,0.18), rgba(255,255,255,0.10));
#         border-radius: 18px;
#         padding: 26px;
#         backdrop-filter: blur(12px) saturate(120%);
#         box-shadow: 0 8px 40px rgba(0,0,0,0.35);
#         color: #111827;
#     }}
#     /* header styling */
#     .hero-title {{
#         font-family: 'Poppins', sans-serif;
#         font-weight:700;
#         font-size: 2.6rem;
#         margin-bottom:0.1rem;
#     }}
#     .hero-sub {{
#         font-family: 'Poppins', sans-serif;
#         font-weight:400;
#         color: rgba(255,255,255,0.95);
#         text-shadow: 2px 6px 18px rgba(0,0,0,0.5);
#         margin-top: -6px;
#         margin-bottom: 18px;
#     }}
#     /* chat bubbles */
#     .bubble.user {{
#         background: linear-gradient(135deg, #ffd6e6 0%, #ffeef8 100%);
#         color: #1b1b1b;
#         padding:12px 14px;
#         border-radius: 14px;
#         border-bottom-right-radius: 4px;
#         max-width:78%;
#         margin:10px 0;
#     }}
#     .bubble.bot {{
#         background: linear-gradient(135deg, #e8ddff 0%, #f8f4ff 100%);
#         color: #111827;
#         padding:12px 14px;
#         border-radius: 14px;
#         border-bottom-left-radius: 4px;
#         max-width:78%;
#         margin:10px 0;
#     }}
#     .meta {{
#         font-size:12px;
#         color: rgba(0,0,0,0.6);
#         margin-bottom:8px;
#     }}
#     /* controls */
#     .controls { margin-top: 12px; }
#     .small-muted { font-size: 0.9rem; color: rgba(0,0,0,0.55); }
#     </style>
#     """.replace("{bgstyles}", "\n".join(css_parts))
#     # inject: background divs + CSS
#     bg_divs = "<div class='bg-holder'>\n"
#     for i in range(len(image_urls)):
#         bg_divs += f"<div class='bg{i}'></div>\n"
#     bg_divs += "</div>"
#     st.markdown(css + bg_divs, unsafe_allow_html=True)

# # -----------------------------
# # App logic: greet, mood, auto-quote
# # -----------------------------
# # Greeting & name
# USER_FULLNAME = "Eman"
# NICKNAME = "Emi"
# USER_AGE = 19

# # Mood selector
# st.sidebar.header("💫 Mood & Music")
# mood_options = ["default", "happy", "sad", "anxious", "calm", "nostalgic", "romantic", "lonely"]
# chosen_mood = st.sidebar.selectbox("Choose mood (or let her choose)", mood_options, index=0)

# # Music embed engine choice
# st.sidebar.markdown("---")
# player_choice = st.sidebar.radio("Music player", ["YouTube (default)", "Spotify"], index=0)
# st.sidebar.markdown("Type a song or artist below and press Play. Try: BTS, Taylor Swift, Lo-fi Girl")

# # fetch slideshow images tuned to mood (topics)
# MOOD_TO_TOPICS = {
#     "happy": ["pastel sunset", "field of flowers", "sunlit sky", "bts smiling", "taylor swift happy"],
#     "sad": ["soft rain", "calm rainy window", "melancholic sky", "quiet sea"],
#     "anxious": ["soft clouds", "calm forest", "gentle mist", "minimal pastel"],
#     "calm": ["quiet beach", "moonlit sky", "starlit night", "ambient pastel"],
#     "nostalgic": ["vintage film", "golden hour", "old photos aesthetic"],
#     "romantic": ["soft roses", "candle light", "couple silhouette", "dreamy lights"],
#     "lonely": ["cozy room", "warm lamp", "tea by window"]
# }
# topics = MOOD_TO_TOPICS.get(chosen_mood, ["bts", "taylor swift", "aesthetic pastel", "calm sky"])
# images = fetch_unsplash_images(4, topics=topics)
# set_background_slideshow = set_background_slideshow if False else None  # placeholder to avoid name clash
# # We will use the set_background_slideshow function earlier? 
# # Instead call the stacking div method:
# set_background_slideshow = None  # not used
# set_background_slideshow = None  # ensure not referenced
# # Use the 'stacked divs' function:
# set_background_slideshow = None  # keep clarity
# # call constructed slideshow function:
# set_background_slideshow = None  # no-op

# # Use the other slideshow method (stacked divs)
# set_background_slideshow = None
# set_background_slideshow = None
# # call the implemented set_background_slideshow via set_background_slideshow alias? Earlier function named set_slideshow_background doesn't exist here.
# # To keep consistent, call our defined one:
# set_background_slideshow = None

# # We created a set_background_slideshow earlier in previous drafts but here our function is set_background_slideshow variable not defined.
# # Instead, use set_background_slideshow logic via set_background_slideshow placeholder — to avoid confusion, call the function set_background_slideshow below:
# # However we created set_background_slideshow earlier? For safety, call set_background_slideshow via set_background_slideshow variable.
# # To simplify, call the background function that we defined earlier: set_background_slideshow <- actually we defined set_background_slideshow? No — earlier we defined set_background_slideshow? 
# # To avoid errors, call 'set_background_slideshow' semantics by using set_background_slideshow = None -- not correct.
# # Fix: call set_background_slideshow via set_background_slideshow wrapper -> instead call previously defined set_background_slideshow via set_background_slideshow? This block will cause confusion.
# # To keep code error-free, call the actual function we wrote earlier: set_background_slideshow() does not exist; we wrote set_background_slideshow in a previous message but in this final file we implemented set_background_slideshow as 'set_background_slideshow' earlier? There's a mismatch.
# # We'll instead call 'set_background_slideshow' by using set_background_slideshow alias to our earlier 'set_background_slideshow' code. To fix the code cleanly, delete all these confusing placeholders and call set_background_slideshow properly.





# emi_final_app.py
# import streamlit as st
# import requests
# import random
# import json
# import os
# from datetime import datetime

# # -------------------------
# # Page config
# # -------------------------
# st.set_page_config(page_title="Emi — Your Calm Space 💖", layout="wide", page_icon="💫")
# st.markdown(
#     "<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap' rel='stylesheet'>",
#     unsafe_allow_html=True,
# )

# # -------------------------
# # Files & defaults
# # -------------------------
# HISTORY_FILE = "chat_history.json"
# FALLBACK_IMAGES = [
#     "https://images.unsplash.com/photo-1503264116251-35a269479413",
#     "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
#     "https://images.unsplash.com/photo-1506744038136-46273834b3fb",
# ]

# # -------------------------
# # Persistence helpers
# # -------------------------
# def load_history():
#     if os.path.exists(HISTORY_FILE):
#         try:
#             with open(HISTORY_FILE, "r", encoding="utf-8") as f:
#                 return json.load(f)
#         except Exception:
#             return []
#     return []

# def save_history(hist):
#     try:
#         with open(HISTORY_FILE, "w", encoding="utf-8") as f:
#             json.dump(hist, f, ensure_ascii=False, indent=2)
#     except Exception:
#         pass

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = load_history()

# # -------------------------
# # Unsplash helper
# # -------------------------
# def fetch_unsplash_images(n=4, topics=None):
#     if topics is None:
#         topics = ["bts", "taylor swift", "aesthetic pastel", "calm sky", "flowers", "soft sunset"]
#     access_key = st.secrets.get("UNSPLASH_ACCESS_KEY")
#     imgs = []
#     if access_key:
#         for _ in range(n):
#             q = random.choice(topics)
#             try:
#                 # simple client_id usage
#                 url = f"https://api.unsplash.com/photos/random?query={requests.utils.requote_uri(q)}&client_id={access_key}&orientation=landscape"
#                 r = requests.get(url, timeout=8)
#                 r.raise_for_status()
#                 data = r.json()
#                 img = data.get("urls", {}).get("full")
#                 if img:
#                     imgs.append(img)
#             except Exception:
#                 # skip and fallback later
#                 pass
#     # fallback to source.unsplash for any missing images
#     while len(imgs) < n:
#         q = random.choice(topics)
#         imgs.append(f"https://source.unsplash.com/1600x900/?{requests.utils.requote_uri(q)}")
#     return imgs

# # -------------------------
# # Gemini helper (REST)
# # -------------------------
# def get_gemini_text(prompt: str, max_output_tokens: int = 200):
#     api_key = st.secrets.get("GEMINI_API_KEY")
#     if not api_key:
#         return "Add your GEMINI_API_KEY to .streamlit/secrets.toml to enable live AI responses."
#     try:
#         url = "https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent"
#         headers = {"Content-Type": "application/json"}
#         payload = {
#             "temperature": 0.8,
#             "candidate_count": 1,
#             "max_output_tokens": max_output_tokens,
#             "contents": [{"parts": [{"text": prompt}]}],
#         }
#         res = requests.post(f"{url}?key={api_key}", headers=headers, json=payload, timeout=12)
#         res.raise_for_status()
#         j = res.json()
#         # defensive extraction
#         text = (
#             j.get("candidates", [{}])[0]
#             .get("content", {})
#             .get("parts", [{}])[0]
#             .get("text")
#         )
#         if not text:
#             raise ValueError("empty response from Gemini")
#         return text.strip()
#     except Exception:
#         return "You are seen, you are valuable, and it's okay to breathe. 💖"

# # -------------------------
# # Render background slideshow CSS
# # -------------------------
# def render_background_slideshow(images):
#     images = images[:6]
#     # CSS for common layer and keyframes
#     css = """
#     <style>
#     .bg-layer {
#         position: fixed;
#         inset: 0;
#         background-size: cover;
#         background-position: center;
#         background-repeat: no-repeat;
#         z-index: -10;
#         opacity: 0;
#         animation: fade 30s linear infinite;
#         transform: translateZ(0);
#     }
#     @keyframes fade {
#         0% { opacity: 0; }
#         8% { opacity: 1; }
#         33% { opacity: 1; }
#         41% { opacity: 0; }
#         100% { opacity: 0; }
#     }
#     .glass {
#         margin: 40px auto;
#         max-width: 1100px;
#         background: linear-gradient(180deg, rgba(255,255,255,0.18), rgba(255,255,255,0.08));
#         border-radius: 18px;
#         padding: 26px;
#         backdrop-filter: blur(10px) saturate(120%);
#         box-shadow: 0 10px 40px rgba(0,0,0,0.35);
#         color: #0f172a;
#     }
#     .hero-title {
#         font-family: 'Poppins', sans-serif;
#         font-weight:700;
#         font-size: 2.4rem;
#         margin-bottom:0.2rem;
#         color: #fff;
#         text-shadow: 2px 8px 20px rgba(0,0,0,0.6);
#     }
#     .hero-sub {
#         font-family: 'Poppins', sans-serif;
#         font-weight:400;
#         color: rgba(255,255,255,0.95);
#         margin-top: -6px;
#         margin-bottom: 18px;
#     }
#     .bubble.user {
#         background: linear-gradient(135deg, rgba(255,214,230,0.95), rgba(255,237,248,0.95));
#         color: #1b1b1b;
#         padding:12px 14px;
#         border-radius: 14px;
#         border-bottom-right-radius: 4px;
#         max-width:78%;
#         margin:10px 0;
#         box-shadow: 0 6px 18px rgba(0,0,0,0.12);
#     }
#     .bubble.bot {
#         background: linear-gradient(135deg, rgba(232,221,255,0.95), rgba(248,244,255,0.95));
#         color: #111827;
#         padding:12px 14px;
#         border-radius: 14px;
#         border-bottom-left-radius: 4px;
#         max-width:78%;
#         margin:10px 0;
#         box-shadow: 0 6px 18px rgba(0,0,0,0.08);
#     }
#     .meta { font-size:12px; color: rgba(255,255,255,0.9); margin-bottom:6px; }
#     </style>
#     """
#     # create background DIVs with different animation delays
#     bg_divs = ""
#     for i, img in enumerate(images):
#         delay = i * 6  # stagger
#         bg_divs += f"<div class='bg-layer' style=\"background-image:url('{img}'); animation-delay: {delay}s;\"></div>\n"
#     st.markdown(css + bg_divs, unsafe_allow_html=True)

# # -------------------------
# # App start: UI controls
# # -------------------------
# USER_NAME = "Eman"
# NICKNAME = "Emi"
# AGE = 19

# st.sidebar.header("💫 Mood, Music & Controls")
# mood = st.sidebar.selectbox("Mood (affects images & tone)", ["default", "happy", "sad", "anxious", "calm", "nostalgic", "romantic", "lonely"])
# player = st.sidebar.radio("Music player", ["YouTube", "Spotify"], index=0)
# song_input = st.sidebar.text_input("Song or artist (type & press Play)", placeholder="BTS, Taylor Swift, Lo-fi Girl...")
# if st.sidebar.button("Play"):
#     if song_input.strip():
#         st.session_state.play_query = song_input.strip()

# # choose topics by mood
# MOOD_TOPICS = {
#     "happy": ["pastel sunset", "field of flowers", "sunlit sky", "bts smiling"],
#     "sad": ["soft rain", "calm rainy window", "melancholic sky", "gentle sea"],
#     "anxious": ["soft clouds", "calm forest", "gentle mist"],
#     "calm": ["quiet beach", "moonlit sky", "starlit night"],
#     "nostalgic": ["vintage film", "golden hour", "old photos aesthetic"],
#     "romantic": ["soft roses", "candle light", "dreamy lights"],
#     "lonely": ["cozy room", "warm lamp", "tea by window"],
#     "default": ["bts", "taylor swift", "aesthetic pastel", "calm sky"],
# }
# topics = MOOD_TOPICS.get(mood, MOOD_TOPICS["default"])

# # fetch images and render background
# images = fetch_unsplash_images(4, topics=topics)
# render_background_slideshow(images)

# # -------------------------
# # Main container
# # -------------------------
# st.markdown("<div class='glass'>", unsafe_allow_html=True)
# st.markdown(f"""
# <div style='display:flex;justify-content:space-between;align-items:center'>
#   <div>
#     <h1 class='hero-title'>Hey {NICKNAME} 💖</h1>
#     <div class='hero-sub'>A calm place made just for you — music, poetry, and gentle words.</div>
#   </div>
#   <div style='text-align:right;color:white'><small>Age: {AGE}</small></div>
# </div>
# """, unsafe_allow_html=True)

# # auto motivational quote (generated once per session)
# if "generated_quote" not in st.session_state:
#     q_prompt = (
#         f"Write one short, deeply healing and uplifting sentence for a {AGE}-year-old girl named {USER_NAME} (nickname {NICKNAME}). "
#         "Make it kind, poetic, and encouraging."
#     )
#     st.session_state.generated_quote = get_gemini_text(q_prompt, max_output_tokens=80)

# st.markdown(f"### ✨ {st.session_state.generated_quote}")
# st.markdown("<hr>", unsafe_allow_html=True)

# # -------------------------
# # Music play area
# # -------------------------
# st.markdown("### 🎵 Music — search & play")
# colA, colB = st.columns([2, 1])
# with colA:
#     search_q = st.text_input("Search song or artist here (press Play below)", key="search_box")
# with colB:
#     if st.button("Play (center)", key="play_center"):
#         q = (search_q or st.session_state.get("play_query", "")).strip()
#         if q:
#             st.session_state.play_query = q
#         else:
#             st.warning("Type a song or artist first.")

# if st.session_state.get("play_query"):
#     q_enc = requests.utils.requote_uri(st.session_state["play_query"])
#     if player == "YouTube":
#         yt = f"https://www.youtube.com/embed?listType=search&list={q_enc}"
#         st.video(yt)
#     else:
#         sp = f"https://open.spotify.com/embed/search/{q_enc}"
#         st.markdown(f"<iframe src='{sp}' width='100%' height='380' frameborder='0' allowtransparency='true' allow='encrypted-media'></iframe>", unsafe_allow_html=True)
# else:
#     st.info("Tip: search for a song or artist and press Play. Try 'Taylor Swift' or 'BTS'.")

# st.markdown("<hr>", unsafe_allow_html=True)

# # -------------------------
# # Chat area (use form for stable submit)
# # -------------------------
# st.markdown("### 💬 Chat with your comfort bot")
# # display existing chat
# for msg in st.session_state.chat_history[-60:]:
#     who = msg.get("from", "user")
#     t = msg.get("time", "")[:19].replace("T", " ")
#     if who == "user":
#         st.markdown(f"<div class='meta'><b>You</b> · {t}</div><div class='bubble user'>{msg.get('text')}</div>", unsafe_allow_html=True)
#     else:
#         st.markdown(f"<div class='meta'><b>Emi</b> · {t}</div><div class='bubble bot'>{msg.get('text')}</div>", unsafe_allow_html=True)

# with st.form(key="chat_form", clear_on_submit=True):
#     user_input = st.text_input("Write to Emi (press Enter or Send)", key="chat_input")
#     submitted = st.form_submit_button("Send")
#     if submitted and user_input and user_input.strip():
#         # save user
#         u = {"time": datetime.utcnow().isoformat(), "from": "user", "text": user_input.strip()}
#         st.session_state.chat_history.append(u)
#         save_history(st.session_state.chat_history)

#         # build context (last few messages)
#         recent = st.session_state.chat_history[-8:]
#         context = "\n".join([f"{('User' if m['from']=='user' else 'Bot')}: {m['text']}" for m in recent])

#         prompt = (
#             "You are a warm, gentle, emotionally intelligent friend for a 19-year-old girl named Eman (nickname Emi). "
#             "Reply empathetically and kindly in 2-4 short sentences. If the user shares severe distress, encourage seeking professional help kindly.\n\n"
#             f"Context:\n{context}\n\nBot:"
#         )
#         with st.spinner("Emi is typing... 💭"):
#             bot_reply = get_gemini_text(prompt, max_output_tokens=180)
#         b = {"time": datetime.utcnow().isoformat(), "from": "bot", "text": bot_reply}
#         st.session_state.chat_history.append(b)
#         save_history(st.session_state.chat_history)
#         st.experimental_rerun()

# st.markdown("</div>", unsafe_allow_html=True)
# st.markdown("<hr>", unsafe_allow_html=True)
# st.markdown("<div style='text-align:center;color:rgba(255,255,255,0.95)'>Made with ❤️ by Mammen — may Emi always find peace here 🌷</div>", unsafe_allow_html=True)







# emi_final_app.py  — Clean, robust, responsive final app
# # emi_final_app.py
# import streamlit as st
# import requests
# import random
# from datetime import datetime

# # -------------------------
# # Page config & fonts
# # -------------------------
# st.set_page_config(page_title="Emi — Your Calm Space 💖", layout="wide", page_icon="💫")
# st.markdown(
#     "<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap' rel='stylesheet'>",
#     unsafe_allow_html=True,
# )

# # -------------------------
# # Helpers (Unsplash + Gemini)
# # -------------------------
# def fetch_unsplash_images(n=4, topics=None):
#     """Get n images from Unsplash (uses access key if present) and fallback to source.unsplash."""
#     if topics is None:
#         topics = ["bts", "taylor swift", "aesthetic pastel", "calm sky", "flowers", "soft sunset", "cozy bedroom"]
#     access_key = st.secrets.get("UNSPLASH_ACCESS_KEY")
#     imgs = []
#     if access_key:
#         for _ in range(n):
#             q = random.choice(topics)
#             try:
#                 url = (
#                     f"https://api.unsplash.com/photos/random?"
#                     f"query={requests.utils.requote_uri(q)}&client_id={access_key}&orientation=landscape"
#                 )
#                 r = requests.get(url, timeout=8)
#                 r.raise_for_status()
#                 data = r.json()
#                 img = data.get("urls", {}).get("regular") or data.get("urls", {}).get("full")
#                 if img:
#                     imgs.append(img)
#             except Exception:
#                 # skip this one and fallback later
#                 pass
#     while len(imgs) < n:
#         q = random.choice(topics)
#         imgs.append(f"https://source.unsplash.com/1600x900/?{requests.utils.requote_uri(q)}")
#     return imgs

# def get_gemini_text(prompt: str, max_output_tokens: int = 200):
#     """Call Gemini REST endpoint and return text; fallback friendly message on any error."""
#     api_key = st.secrets.get("GEMINI_API_KEY")
#     if not api_key:
#         return "Add your GEMINI_API_KEY to .streamlit/secrets.toml to enable live AI responses."
#     try:
#         url = "https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent"
#         headers = {"Content-Type": "application/json"}
#         payload = {
#             "temperature": 0.75,
#             "candidate_count": 1,
#             "max_output_tokens": max_output_tokens,
#             "contents": [{"parts": [{"text": prompt}]}],
#         }
#         resp = requests.post(f"{url}?key={api_key}", headers=headers, json=payload, timeout=12)
#         resp.raise_for_status()
#         j = resp.json()
#         text = (
#             j.get("candidates", [{}])[0]
#              .get("content", {})
#              .get("parts", [{}])[0]
#              .get("text")
#         )
#         if not text:
#             raise ValueError("empty response")
#         return text.strip()
#     except Exception:
#         return "You are seen, you are allowed to rest, and small steps are still progress. 💖"

# # -------------------------
# # Styling & long-duration slideshow (120s per image)
# # -------------------------
# def render_long_slideshow(image_urls, seconds_per_image=120):
#     images = image_urls[:6]  # limit to 6 layers
#     total = len(images) * seconds_per_image
#     layers_css = []
#     for i, url in enumerate(images):
#         delay = i * seconds_per_image
#         # animation name unique per layer to avoid interference
#         layers_css.append(f"""
#         .bg-layer-{i} {{
#             background-image: url('{url}');
#             background-size: cover;
#             background-position: center;
#             position: fixed;
#             inset: 0;
#             z-index: {-10 - i};
#             opacity: 0;
#             animation: fade_{i} {total}s linear infinite;
#             animation-delay: {delay}s;
#         }}
#         @keyframes fade_{i} {{
#             0% {{ opacity: 0; transform: scale(1.02); }}
#             5% {{ opacity: 1; transform: scale(1); }}
#             45% {{ opacity: 1; transform: scale(1); }}
#             50% {{ opacity: 0; transform: scale(1.02); }}
#             100% {{ opacity: 0; transform: scale(1.02); }}
#         }}
#         """)
#     css = f"""
#     <style>
#     {''.join(layers_css)}
#     .glass {{
#         margin: 36px auto;
#         max-width: 1100px;
#         background: linear-gradient(180deg, rgba(255,255,255,0.18), rgba(255,255,255,0.08));
#         border-radius: 16px;
#         padding: 22px;
#         backdrop-filter: blur(10px) saturate(120%);
#         box-shadow: 0 10px 30px rgba(0,0,0,0.35);
#         color: #0b1220;
#     }}
#     .title {{
#         font-family: 'Poppins', sans-serif;
#         font-weight:700;
#         font-size: 2.2rem;
#         color: #fff;
#         text-shadow: 2px 6px 18px rgba(0,0,0,0.6);
#     }}
#     .subtitle {{
#         font-family: 'Poppins', sans-serif;
#         font-weight:400;
#         color: rgba(255,255,255,0.95);
#     }}
#     .bubble.user {{
#         background: linear-gradient(135deg, rgba(255,230,240,0.95), rgba(255,245,250,0.95));
#         color: #111;
#         padding:10px 12px;
#         border-radius:12px;
#         max-width:78%;
#         margin:8px 0;
#     }}
#     .bubble.bot {{
#         background: linear-gradient(135deg, rgba(235,225,255,0.95), rgba(250,248,255,0.95));
#         color: #0b1220;
#         padding:10px 12px;
#         border-radius:12px;
#         max-width:78%;
#         margin:8px 0;
#     }}
#     .meta {{ font-size:12px; color: rgba(255,255,255,0.9); margin-bottom:6px; }}
#     @media (max-width: 768px) {{
#         .glass {{ margin: 18px; padding: 16px; }}
#         .title {{ font-size: 1.6rem; }}
#     }}
#     </style>
#     """
#     bg_divs = "".join(f"<div class='bg-layer-{i}'></div>" for i in range(len(images)))
#     st.markdown(css + bg_divs, unsafe_allow_html=True)

# # -------------------------
# # App: no chat persistence — show only last exchange
# # -------------------------
# USER_NAME = "Eman"
# NICKNAME = "Emi"
# AGE = 19

# # Sidebar controls
# st.sidebar.header("💫 Mood, Music & Controls")
# mood = st.sidebar.selectbox(
#     "Mood (affects image topics & tone)",
#     ["default", "happy", "sad", "anxious", "calm", "nostalgic", "romantic", "lonely"],
# )
# player = st.sidebar.radio("Music player", ["YouTube", "Spotify"], index=0)
# song_input = st.sidebar.text_input("Song or artist", placeholder="BTS, Taylor Swift, Lo-fi Girl...")
# if st.sidebar.button("Play"):
#     if song_input.strip():
#         st.session_state.play_query = song_input.strip()

# # topics by mood
# MOOD_TOPICS = {
#     "happy": ["pastel sunset", "field of flowers", "sunlit sky", "bts smiling"],
#     "sad": ["soft rain", "calm rainy window", "gentle sea"],
#     "anxious": ["soft clouds", "calm forest", "gentle mist"],
#     "calm": ["quiet beach", "moonlit sky", "starlit night"],
#     "nostalgic": ["vintage film", "golden hour", "old photos aesthetic"],
#     "romantic": ["soft roses", "candle light", "dreamy lights"],
#     "lonely": ["cozy room", "warm lamp", "tea by window"],
#     "default": ["bts", "taylor swift", "aesthetic pastel", "calm sky"],
# }
# topics = MOOD_TOPICS.get(mood, MOOD_TOPICS["default"])

# # background: long slideshow (2 minutes per image)
# images = fetch_unsplash_images(4, topics=topics)
# render_long_slideshow(images, seconds_per_image=120)

# # main glass container
# st.markdown("<div class='glass'>", unsafe_allow_html=True)
# st.markdown(
#     f"<div style='display:flex;justify-content:space-between;align-items:center;gap:12px'>"
#     f"<div><div class='title'>Hey {NICKNAME} 💖</div>"
#     f"<div class='subtitle'>A calm place made just for you — music, poetry & gentle words.</div></div>"
#     f"<div style='text-align:right;color:white'><small>Age: {AGE}</small></div></div>",
#     unsafe_allow_html=True,
# )

# # auto-generated warm message on load (always shows fallback if Gemini fails)
# if "auto_quote" not in st.session_state:
#     prompt_q = (
#         f"Write a single, deeply comforting and uplifting sentence for a {AGE}-year-old girl named {USER_NAME} "
#         f"(nickname {NICKNAME}). Tone: gentle, honest, healing."
#     )
#     st.session_state.auto_quote = get_gemini_text(prompt_q, max_output_tokens=80)
# st.markdown(f"### ✨ {st.session_state.auto_quote}")
# st.markdown("<hr>", unsafe_allow_html=True)

# # MUSIC BLOCK (YouTube / Spotify embed)
# st.markdown("### 🎵 Music — search & play")
# col1, col2 = st.columns([2, 1])
# with col1:
#     search_text = st.text_input("Type song or singer here (press Play):", key="music_search")
# with col2:
#     if st.button("Play (center)"):
#         q = (search_text or st.session_state.get("play_query", "")).strip()
#         if q:
#             st.session_state.play_query = q
#         else:
#             st.warning("Type a song or artist first.")

# if st.session_state.get("play_query"):
#     q_enc = requests.utils.requote_uri(st.session_state["play_query"])
#     if player == "YouTube":
#         # search-based embed (autoplay may be blocked by browser unless muted)
#         st.markdown(
#             f"<iframe width='100%' height='380' src='https://www.youtube.com/embed?listType=search&list={q_enc}&autoplay=1' frameborder='0' allow='autoplay; encrypted-media' allowfullscreen></iframe>",
#             unsafe_allow_html=True,
#         )
#     else:
#         st.markdown(
#             f"<iframe src='https://open.spotify.com/embed/search/{q_enc}' width='100%' height='380' frameborder='0' allow='encrypted-media' allowtransparency='true'></iframe>",
#             unsafe_allow_html=True,
#         )
# else:
#     st.info("Tip: enter a song or artist in the box above (e.g., Taylor Swift, BTS) and press Play.")

# st.markdown("<hr>", unsafe_allow_html=True)

# # CHAT (no history saved or displayed beyond current exchange)
# st.markdown("### 💬 Chat with your comfort bot (no history is stored)")
# # show last single exchange if present
# if "last_user" in st.session_state:
#     st.markdown(f"<div class='meta'><b>You</b> · {st.session_state.get('last_time','')}</div><div class='bubble user'>{st.session_state['last_user']}</div>", unsafe_allow_html=True)
# if "last_bot" in st.session_state:
#     st.markdown(f"<div class='meta'><b>Emi</b> · {st.session_state.get('last_time','')}</div><div class='bubble bot'>{st.session_state['last_bot']}</div>", unsafe_allow_html=True)

# # input (single-message logic)
# user_text = st.text_input("Write something to Emi...", key="single_chat_input")
# if st.button("Send"):
#     if user_text and user_text.strip():
#         now = datetime.utcnow().isoformat()
#         st.session_state["last_user"] = user_text.strip()
#         st.session_state["last_time"] = now
#         # prompt includes only this message and optional small context note
#         prompt = (
#             "You are a warm, gentle, emotionally intelligent friend for a 19-year-old girl named Eman (Emi). "
#             "Respond empathetically in 2-4 short sentences. If the user expresses severe distress, encourage seeking professional help kindly.\n\n"
#             f"User: {user_text.strip()}\n\nBot:"
#         )
#         with st.spinner("Emi is typing... 💭"):
#             reply = get_gemini_text(prompt, max_output_tokens=160)
#         st.session_state["last_bot"] = reply
#         st.session_state["last_time"] = now
#         # show exchange immediately
#         st.experimental_rerun()

# st.markdown("<hr>", unsafe_allow_html=True)
# st.markdown("<div style='text-align:center;color:rgba(255,255,255,0.95)'>Made with ❤️ by Mammen — may Emi always find peace here 🌷</div>", unsafe_allow_html=True)








import streamlit as st
import requests, random, time
from datetime import datetime

st.set_page_config(page_title="Emi — Your Calm Space 💖", layout="wide")

# ------------- CONFIG -------------
USER_NAME, NICKNAME, AGE = "Eman", "Emi", 19
GEMINI = st.secrets.get("GEMINI_API_KEY", "")
UNSPLASH = st.secrets.get("UNSPLASH_ACCESS_KEY", "")
SECONDS_PER_IMAGE = 120  # 2 minutes

# ------------- HELPERS -------------
def get_unsplash_image(topic):
    if not UNSPLASH:
        return f"https://source.unsplash.com/1600x900/?{topic}"
    try:
        r = requests.get(
            "https://api.unsplash.com/photos/random",
            params={"query": topic, "orientation": "landscape", "client_id": UNSPLASH},
            timeout=8,
        )
        r.raise_for_status()
        return r.json()["urls"]["regular"]
    except Exception:
        return f"https://source.unsplash.com/1600x900/?{topic}"

def get_gemini_reply(prompt, max_tokens=200):
    if not GEMINI:
        return "⚠️ Add your Gemini key in secrets.toml."
    try:
        r = requests.post(
            f"https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent?key={GEMINI}",
            headers={"Content-Type": "application/json"},
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=15,
        )
        r.raise_for_status()
        j = r.json()
        return (
            j["candidates"][0]["content"]["parts"][0]["text"]
            .strip()
            .replace("*", "")
        )
    except Exception:
        return "You are precious, brave, and loved 💖"

# ------------- BACKGROUND -------------
MOOD_TOPICS = {
    "happy": ["sunrise pastel sky", "flowers field"],
    "sad": ["rain window", "calm sea"],
    "anxious": ["forest mist", "soft clouds"],
    "calm": ["quiet beach", "starlit night"],
    "nostalgic": ["golden hour film"],
    "romantic": ["roses candlelight"],
    "lonely": ["warm lamp", "city lights"],
    "default": ["bts", "taylor swift", "soft pastel"],
}

st.sidebar.header("💫 Mood & Music")
mood = st.sidebar.selectbox("Mood", list(MOOD_TOPICS))
player = st.sidebar.radio("Music player", ["YouTube", "Spotify"], 0)
song = st.sidebar.text_input("Song / Artist", "Taylor Swift")
if st.sidebar.button("Play"):
    st.session_state["play_query"] = song

topic = random.choice(MOOD_TOPICS[mood])
bg_url = get_unsplash_image(topic)
# Show a single background (stays fixed until refresh)
st.markdown(
    f"""
    <style>
    body {{
        background-image:url('{bg_url}');
        background-size:cover;
        background-position:center;
        background-attachment:fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------- HEADER + QUOTE -------------
st.markdown(
    f"<h1 style='text-align:center;color:white;'>Hey {NICKNAME} 💖</h1>"
    "<p style='text-align:center;color:white;font-size:18px;'>"
    "Your calm digital space — music, chat & light.</p>",
    unsafe_allow_html=True,
)

quote_prompt = (
    f"Write one short healing and uplifting line for a {AGE}-year-old girl named {USER_NAME}."
)
quote = get_gemini_reply(quote_prompt, 60)
st.markdown(f"### ✨ {quote}")

st.divider()

# ------------- MUSIC PLAYER -------------
st.subheader("🎵 Music")
if "play_query" in st.session_state:
    q = requests.utils.requote_uri(st.session_state["play_query"])
    if player == "YouTube":
        st.markdown(
            f"<iframe width='100%' height='380' "
            f"src='https://www.youtube.com/embed?listType=search&list={q}' "
            f"frameborder='0' allow='autoplay; encrypted-media'></iframe>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"<iframe src='https://open.spotify.com/embed/search/{q}' "
            f"width='100%' height='380' frameborder='0' "
            f"allow='encrypted-media'></iframe>",
            unsafe_allow_html=True,
        )
else:
    st.info("Type a song in the sidebar and press **Play**.")

st.divider()

# ------------- CHATBOT -------------
st.subheader("💬 Chat with Emi")
msg = st.text_input("Say something…")
if st.button("Send"):
    if msg.strip():
        st.markdown(f"**You:** {msg}")
        prompt = (
            "You are a gentle, empathetic friend named Emi for a 19-year-old girl named Eman. "
            "Reply warmly in 2-4 short sentences.\n\nUser: "
            + msg
        )
        with st.spinner("Emi is replying..."):
            reply = get_gemini_reply(prompt, 180)
        st.markdown(f"**Emi:** {reply}")

st.markdown(
    "<p style='text-align:center;color:white;'>Made with ❤️ by Mammen — may Emi always find peace here 🌷</p>",
    unsafe_allow_html=True,
)
