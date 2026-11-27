import streamlit as st
import json, random
from datetime import date

st.set_page_config(page_title="Roblox Shorts Factory", page_icon="🎮", layout="centered")
st.title("🎮 Roblox Shorts Factory")
st.caption("Roblox uslubidagi 30 soniyalik Shorts uchun hikoya va ishlab chiqarish rejasi")

themes = {
    "Horror": [
        ("The Last Roblox Player", "Tun yarmida serverda yolg‘iz qolgan o‘yinchi ortidan kimdir yurib keladi."),
        ("The Locked School", "Roblox maktabining eshiklari yopiladi va sirli ovoz o‘quvchini chaqiradi.")
    ],
    "Survival": [
        ("100 Days on One Island", "O‘yinchi kichik orolda resurs yig‘ib, xavfli tunlardan omon qolishi kerak."),
        ("The Rising Lava", "Lava ko‘tarilmoqda; do‘stlar balandlikka chiqish uchun vaqt bilan poygalashadi.")
    ],
    "Drama": [
        ("The Fake Friend", "Yangi do‘st aslida yashirincha jamoaning buyumlarini olib ketayotgan bo‘ladi."),
        ("The Noob's Secret", "Hamma masxara qilgan noob kutilmaganda jamoani qutqaradi.")
    ],
    "Funny": [
        ("The World's Worst Obby", "Qahramon eng oson obbyda ham yiqilaveradi, ammo oxirida tasodifan g‘olib bo‘ladi."),
        ("The Giant Chicken", "Serverga ulkan tovuq kirib keladi va hammani kulgili quvishga tushadi.")
    ]
}
st.info("Bu boshlang‘ich MVP: hikoya, sahnalar, ovoz matni va subtitr rejasini tuzadi. Hozircha video/ovozni o‘zi render qilmaydi.")
theme = st.selectbox("Hikoya yo‘nalishi", ["Avtomatik", *themes.keys()])
count = st.selectbox("Nechta Shorts g‘oyasi?", [1, 3], index=1)
lang = st.selectbox("Hikoya tili", ["O‘zbekcha", "English"])
if st.button("✨ Hikoyalarni yaratish", type="primary", use_container_width=True):
    keys = list(themes) if theme == "Avtomatik" else [theme]
    output = []
    for i in range(count):
        k = random.choice(keys)
        title, premise = random.choice(themes[k])
        scenes = [
            ("0–5s", "Kuchli hook: xavf yoki kutilmagan voqeani darhol ko‘rsat."),
            ("5–10s", "Qahramon vaziyatni tushunadi va maqsadni aytadi."),
            ("10–15s", "Birinchi urinish muvaffaqiyatsiz tugaydi."),
            ("15–20s", "Xavf kuchayadi; tezkor kamera va keskin harakat."),
            ("20–25s", "Kutilmagan burilish sodir bo‘ladi."),
            ("25–30s", "Yakun va keyingi qismga qiziqtiradigan savol.")
        ]
        voice = f"{premise} Oxirigacha ko‘r: hammasi kutilmaganda o‘zgaradi!"
        output.append({"title": title, "category": k, "premise": premise,
                       "duration_seconds": 30, "format": "9:16 vertical",
                       "scenes": [{"time": t, "direction": d,
                                   "visual_prompt": f"Roblox game aesthetic, {d}, cinematic lighting, vertical 9:16"}
                                  for t,d in scenes],
                       "narration": voice,
                       "hashtags": ["#Roblox", "#Shorts", "#RobloxStory", "#Gaming"]})
    st.session_state["output"] = output

if "output" in st.session_state:
    for n, item in enumerate(st.session_state["output"], 1):
        st.subheader(f"{n}. {item['title']}")
        st.write(f"**Yo‘nalish:** {item['category']}  |  **Davomiyligi:** 30 soniya")
        st.write(item["premise"])
        st.write("**Ovoz uchun matn:**", item["narration"])
        with st.expander("6 ta sahna rejasi"):
            for s in item["scenes"]:
                st.write(f"**{s['time']}** — {s['direction']}")
                st.caption(s["visual_prompt"])
        st.code(" ".join(item["hashtags"]))
    data = json.dumps(st.session_state["output"], ensure_ascii=False, indent=2)
    st.download_button("⬇️ Rejani JSON qilib yuklab olish", data, "roblox_shorts_plan.json", "application/json")
