"""
Repeated content for the Monuverse site, rendered by build.py.
Edit text here, then run `python3 build.py`.
Accuracy rule: only claims that match the app (see the project brief).
"""

# id, English name, city, Urdu name, image width, image height (of the 480px version)
MONUMENTS = [
    ("badshahi_mosque", "Badshahi Mosque", "Lahore", "بادشاہی مسجد", 480, 320),
    ("lahore_fort", "Lahore Fort", "Lahore", "شاہی قلعہ", 480, 351),
    ("wazir_khan_mosque", "Wazir Khan Mosque", "Lahore", "مسجد وزیر خان", 480, 319),
    ("shalimar_garden", "Shalimar Gardens", "Lahore", "شالامار باغ", 480, 235),
    ("minar_e_pakistan", "Minar-e-Pakistan", "Lahore", "مینارِ پاکستان", 480, 641),
    ("jahangir_tomb", "Jahangir's Tomb", "Lahore", "مقبرہ جہانگیر", 480, 257),
    ("noor_jahan_tomb", "Noor Jahan's Tomb", "Lahore", "مقبرہ نور جہاں", 480, 318),
    ("faisal_mosque", "Faisal Mosque", "Islamabad", "فیصل مسجد", 480, 302),
    ("mazar_e_quaid", "Mazar-e-Quaid", "Karachi", "مزارِ قائد", 480, 480),
    ("chaukhandi_tombs", "Chaukhandi Tombs", "Karachi", "چوکنڈی قبرستان", 480, 270),
    ("derawar_fort", "Derawar Fort", "Bahawalpur", "قلعہ دراوڑ", 480, 320),
    ("noor_mahal", "Noor Mahal", "Bahawalpur", "نور محل", 480, 361),
    ("baltit_fort", "Baltit Fort", "Hunza", "قلعہ بلتت", 480, 360),
    ("bahauddin_zakariya_tomb", "Bahauddin Zakariya's Tomb", "Multan", "مزار بہاء الدین زکریا", 480, 446),
    ("hiran_minar", "Hiran Minar", "Sheikhupura", "ہرن مینار", 480, 340),
]

CITIES = ["Lahore", "Islamabad", "Karachi", "Bahawalpur", "Hunza", "Multan", "Sheikhupura"]

# Feature rows for features.html.
# (anchor, icon, eyebrow, heading, lead, bullets, extra_html, screenshot file, screenshot caption, media style, floats)
FEATURES = [
    dict(id="recognition", icon="scan-eye", eyebrow="Recognition", title="Point the camera. Get the monument.",
         lead="Live camera scanning analyses the camera view every 2 seconds and recognises 15 Pakistani monuments.",
         bullets=["A deep-learning model (EfficientNet-B3), trained by the team.",
                  "Runs on the team's AWS cloud server, so scanning needs an internet connection.",
                  "Shows a confidence score, then opens the monument's page."],
         shot="scan.png", cap="Live scan with confidence score", navy=True,
         floats=[("tl", "scan", "Every 2 seconds", "Camera view analysed"), ("br", "check-circle", "Confidence score", "Then the monument page opens")]),
    dict(id="guide", icon="volume", eyebrow="AI talking guide", title="A guide that tells the story out loud",
         lead="An animated guide narrates the monument's history aloud with natural Amazon Polly voices. Its mouth moves in time with the speech, and it blinks.",
         bullets=["<strong>Android:</strong> a 3D character built in Unity.",
                  "<strong>Web:</strong> a 2D animated portrait.",
                  "Pick the guide's style, depth and voice to suit your visit."],
         shot="guide.png", cap="Your AI guide, ready to tell the story of Badshahi Mosque", navy=True, portrait=True,
         floats=[("br", "waveform", "Lip-sync", "Mouth follows Polly timing marks")]),
    dict(id="chatbot", icon="message", eyebrow="Monument chatbot", title="Ask follow-up questions, by text or voice",
         lead="After a scan, the monument chatbot answers follow-up questions about history, architecture and culture.",
         bullets=["Type your question or speak it.",
                  "Answers are grounded in the app's monument facts.",
                  "Play any answer as audio."],
         shot="chat.png", cap="Chatbot answering a question",
         floats=[("tl", "mic", "Text or voice", "Ask the way you like"), ("br", "volume", "Listen", "Answers play as audio")]),
    dict(id="styles", icon="sliders", eyebrow="Guide styles & voices", title="Make the guide your own",
         lead="Choose how the guide talks, how much it tells you and which voice it uses.",
         bullets=[], options=True,
         shot="guide-settings.png", cap="Guide style, depth and voice settings"),
    dict(id="explore", icon="compass", eyebrow="Explore Pakistan", title="Seven heritage cities to explore",
         lead="Browse Pakistan's heritage by city and open any monument's story, wherever you are.",
         bullets=[], cities=True,
         shot="explore.png", cap="Explore Pakistan city list", navy=True),
    dict(id="near-you", icon="navigation", eyebrow="Near You", title="See what's close by",
         lead="If you allow location, Near You shows the real name of the place you're in and lists the 2 nearest monuments with distances.",
         bullets=["Location is optional. Everything else works without it.",
                  "Distances to the 2 nearest monuments."],
         shot="near-you.png", cap="Near You with the 2 nearest monuments",
         floats=[("tl", "pin", "Your area", "Real place name shown")]),
    dict(id="map", icon="map", eyebrow="Explore map", title="Find any monument on the map",
         lead="Search any monument and open it in OpenStreetMap for the map and directions. Nearby also sorts monuments by distance from you.",
         bullets=["Distance filters in Nearby.", "Map and directions via OpenStreetMap."],
         shot="map.png", cap="Explore Map with OpenStreetMap links", navy=True),
    dict(id="offline", icon="book", eyebrow="Offline Packs", title="Read the history with no internet",
         lead="Offline Packs let you read every monument's history, facts and photos with no connection, grouped by province.",
         bullets=[], offline=True,
         shot="offline-packs.png", cap="Offline Packs grouped by province"),
    dict(id="quizzes", icon="award", eyebrow="Quizzes & badges", title="Test what you've learned",
         lead="Every monument has a heritage quiz of 3 questions. Answer well to earn points and badges.",
         bullets=["3 questions per monument.", "Earn points and badges."],
         shot="quiz.png", cap="Heritage quiz", navy=True,
         floats=[("tr", "award", "Badges", "Earned as you learn")]),
    dict(id="saved", icon="bookmark", eyebrow="Saved & history", title="Keep the monuments you love",
         lead="Bookmark monuments to come back to. Your visit history is kept in the cloud, and you can share a monument with friends.",
         bullets=["Save (bookmark) monuments.", "Visit history kept in the cloud.", "Share a monument with friends."],
         shot="saved.png", cap="Saved monuments and visit history"),
    dict(id="recommendations", icon="sparkles", eyebrow="Recommendations", title="Suggestions based on what you like",
         lead="Personalised recommendations based on the monuments you've saved and scanned.",
         bullets=[], shot="recommendations.png", cap="Personalised recommendations", navy=True),
    dict(id="reminders", icon="bell", eyebrow="Reminders", title="Never forget a planned visit",
         lead="Set visit reminders and get a notification on your Android phone.",
         bullets=["Android notifications.", "Notifications permission is optional."],
         shot="reminders.png", cap="Visit reminder notification"),
    dict(id="account", icon="shield", eyebrow="Account & security", title="Your account, kept secure",
         lead="Sign up with email and a verification code, or sign in with Google. Accounts are managed by AWS Cognito.",
         bullets=["Email sign-up with a verification code.", "Google sign-in.",
                  "Forgot password and change password.", "Secure account deletion."],
         shot="sign-in.png", cap="Sign-in screen", navy=True),
    dict(id="themes", icon="contrast", eyebrow="Light & dark themes", title="Easy on the eyes, day or night",
         lead="Switch between a light theme and a dark theme, just like this website.",
         bullets=[], themes=True, shot="dark-theme.png", cap="App in dark theme"),
]


# ---------------------------------------------------------------------------
# FILL THESE IN. Anything left as None shows as a dashed "TODO" placeholder on
# the site. Run `python3 build.py` after editing.
# ---------------------------------------------------------------------------
CONFIG = dict(
    # Public URL of this marketing site (used for canonical links, Open Graph and the QR code)
    site_url="https://monuverse-site.web.app",          # TODO: confirm after `firebase hosting:sites:create`
    webapp_url="https://monuverse-fyp.web.app",

    # Download page
    apk_url="https://github.com/iawais-10/monuverse-website/releases/download/v1.0.0/monuverse-1.0.0.apk",            # e.g. "https://github.com/OWNER/REPO/releases/download/v1.0.0/monuverse-1.0.0.apk"
    apk_sha256="551a53995c007c4e6ad0387da720b8bf9121d0f5e58f6f79d61bc25b3d79c121",         # output of: sha256sum monuverse-1.0.0.apk
    privacy_url=None,        # optional: link to a privacy policy

    # Team page
    repo_url=None,           # project repository (the app repo is private, so no public link)
    team=[
        dict(key="awais", name="Muhammad Awais Shahid", role="BS Software Engineering",
             github="https://github.com/iawais-10",
             linkedin="https://www.linkedin.com/in/awais-shahid-sales/"),
        dict(key="fizza", name="Fizza Irfan", role="BS Software Engineering",
             github="https://github.com/fizzairfan2310/",
             linkedin="https://www.linkedin.com/in/fizza-irfan-se/"),
    ],

    # Footer: monument photo credits, e.g. "Monument photos: Wikimedia Commons contributors (CC BY-SA 4.0)"
    photo_credits=None,
)
