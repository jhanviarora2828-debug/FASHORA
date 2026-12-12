import streamlit as st
import os
import re

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="FASHORA",
    page_icon="👗",
    layout="wide"
)

# ---------------- FILE LOCATION ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>
    .main-title {
        font-size: 48px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }
    .subtitle {
        text-align: center;
        font-size: 20px;
        margin-bottom: 35px;
    }
    .feature-box {
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #dddddd;
        text-align: center;
        height: 180px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">👗 FASHORA</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Your AI-Powered Personal Fashion Stylist</div>',
    unsafe_allow_html=True
)

# ---------------- WELCOME ----------------
st.header("Welcome to FASHORA!")
st.write(
    "Discover fashion ideas and outfit combinations based on "
    "your preferred colours, clothing and occasions."
)

# ---------------- FEATURES ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-box">
        <h3>✨ Personal Style</h3>
        <p>Explore fashion ideas that match your preferences.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
        <h3>🤖 Smart Recommendations</h3>
        <p>Get colour combinations and outfit suggestions.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-box">
        <h3>👗 Outfit Ideas</h3>
        <p>Explore looks for college, casual days, parties and special occasions.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("### Start your fashion journey with FASHORA.")
st.markdown("---")

# ---------------- COLOUR COMBINATIONS ----------------
color_options = {
    "red": ["Black", "White", "Cream", "Beige", "Gold"],
    "blue": ["White", "Black", "Cream", "Grey", "Beige"],
    "green": ["White", "Cream", "Black", "Beige", "Gold"],
    "yellow": ["White", "Blue denim", "Black", "Brown", "Cream"],
    "pink": ["White", "Blue denim", "Cream", "Grey", "Beige"],
    "black": ["White", "Beige", "Grey", "Gold", "Blue denim"],
    "white": ["Black", "Pink", "Blue denim", "Beige", "Brown"],
    "purple": ["White", "Cream", "Grey", "Black", "Silver"],
    "maroon": ["Cream", "Gold", "Beige", "Black", "White"],
    "peach": ["White", "Cream", "Brown", "Beige", "Gold"],
    "orange": ["White", "Blue denim", "Cream", "Brown", "Black"],
    "brown": ["Cream", "White", "Beige", "Blue denim", "Gold"],
    "grey": ["Black", "White", "Pink", "Blue", "Lavender"],
    "cream": ["Brown", "Maroon", "Gold", "Olive", "Black"],
    "beige": ["White", "Brown", "Black", "Blue", "Maroon"],
    "navy blue": ["White", "Beige", "Pink", "Grey", "Gold"],
    "lavender": ["White", "Grey", "Cream", "Pink", "Silver"],
    "mustard": ["Black", "White", "Brown", "Cream", "Maroon"],
    "olive": ["Cream", "White", "Black", "Beige", "Brown"],
    "teal": ["White", "Cream", "Gold", "Black", "Beige"],
    "coral": ["White", "Beige", "Cream", "Blue", "Gold"],
    "wine": ["Cream", "Gold", "Black", "Beige", "White"],
    "chocolate": ["Cream", "White", "Beige", "Pink", "Gold"],
    "silver": ["Black", "White", "Blue", "Purple", "Pink"],
    "gold": ["Black", "Maroon", "White", "Green", "Cream"]
}

# ---------------- COLOUR ALIASES ----------------
color_aliases = {
    "baby pink": "pink",
    "light pink": "pink",
    "hot pink": "pink",
    "rose pink": "pink",
    "blush pink": "pink",
    "dusty pink": "pink",
    "dark pink": "pink",
    "pink": "pink",

    "sky blue": "blue",
    "light blue": "blue",
    "royal blue": "blue",
    "baby blue": "blue",
    "navy blue": "navy blue",
    "dark blue": "navy blue",
    "navy": "navy blue",
    "blue": "blue",

    "olive green": "olive",
    "mint green": "green",
    "sage green": "green",
    "emerald green": "green",
    "bottle green": "green",
    "forest green": "green",
    "sea green": "green",
    "dark green": "green",
    "light green": "green",
    "olive": "olive",
    "green": "green",

    "wine red": "wine",
    "burgundy": "wine",
    "maroon": "maroon",
    "wine": "wine",
    "crimson": "red",
    "cherry red": "red",
    "ruby": "red",
    "red": "red",

    "mustard yellow": "mustard",
    "lemon yellow": "yellow",
    "sunflower yellow": "yellow",
    "mustard": "mustard",
    "lemon": "yellow",
    "yellow": "yellow",

    "off white": "cream",
    "off-white": "cream",
    "ivory": "cream",
    "white": "white",
    "tan": "beige",
    "beige": "beige",
    "cream": "cream",

    "chocolate brown": "chocolate",
    "dark brown": "brown",
    "light brown": "brown",
    "chocolate": "chocolate",
    "brown": "brown",

    "lilac": "lavender",
    "light purple": "lavender",
    "mauve": "purple",
    "lavender": "lavender",
    "purple": "purple",

    "turquoise": "teal",
    "aqua": "teal",
    "teal": "teal",
    "coral": "coral",
    "orange": "orange",
    "silver": "silver",
    "gold": "gold",
    "grey": "grey",
    "gray": "grey",
    "black": "black",
    "peach": "peach"
}

# Which of your six main colour folders should be searched?
colour_folder_map = {
    "pink": "pink",
    "blue": "blue",
    "navy blue": "blue",
    "green": "green",
    "olive": "green",
    "red": "red",
    "maroon": "red",
    "wine": "red",
    "yellow": "yellow",
    "mustard": "yellow",
    "black": "black"
}

# ---------------- CLOTHING WORDS ----------------
clothing_groups = {
    "tops": [
        "top", "tops", "shirt", "shirts", "blouse",
        "crop top", "t shirt", "t-shirt"
    ],
    "jeans": [
        "jean", "jeans", "denim", "trouser", "trousers",
        "pants", "leggings", "shorts"
    ],
    "dresses": [
        "dress", "dresses", "gown", "frock", "maxi",
        "midi", "mini dress", "one piece", "jumpsuit"
    ],
    "suits": [
        "suit", "suits", "salwar", "kurti", "kurta",
        "anarkali", "sharara", "gharara", "churidar"
    ],
    "sarees": ["saree", "sarees", "sari", "saris"],
    "lehenga": ["lehenga", "lehengas"]
}

# ---------------- OCCASION WORDS ----------------
traditional_words = [
    "traditional", "ethnic", "indo western", "indian wear",
    "suit", "salwar", "saree", "sari", "lehenga",
    "kurti", "kurta", "anarkali", "sharara", "gharara"
]

party_words = [
    "party", "birthday", "club", "evening",
    "cocktail", "party wear"
]

casual_words = [
    "casual", "college", "daily wear", "everyday",
    "western wear"
]

# ---------------- HELPER FUNCTIONS ----------------
def clean_text(value):
    """Make words easier to compare."""
    value = value.lower().replace("_", " ").replace("-", " ")
    value = re.sub(r"[^a-z0-9 ]", " ", value)
    return " ".join(value.split())


def find_colour(query):
    """Identify the colour or shade typed by the user."""
    for alias in sorted(color_aliases, key=len, reverse=True):
        pattern = r"\b" + re.escape(alias) + r"\b"
        if re.search(pattern, query):
            return color_aliases[alias]
    return None


def find_clothing(query):
    """Identify the clothing type typed by the user."""
    for group, words in clothing_groups.items():
        for word in sorted(words, key=len, reverse=True):
            if re.search(r"\b" + re.escape(word) + r"\b", query):
                return group
    return None


def find_occasion(query):
    """Identify the occasion or style."""
    if any(word in query for word in traditional_words):
        return "traditional"
    if any(word in query for word in party_words):
        return "party"
    if any(word in query for word in casual_words):
        return "casual"
    if any(word in query for word in ["winter", "summer", "spring"]):
        return "season"
    return None


def get_all_images():
    """Read images from all folders inside the images folder."""
    found_images = []

    if not os.path.exists(IMAGE_DIR):
        return found_images

    valid_extensions = (".jpg", ".jpeg", ".png", ".webp")

    for root, folders, files in os.walk(IMAGE_DIR):
        for filename in files:
            if filename.lower().endswith(valid_extensions):
                full_path = os.path.join(root, filename)
                relative_path = os.path.relpath(full_path, IMAGE_DIR)
                found_images.append((full_path, clean_text(relative_path)))

    return found_images


def path_has_colour(path_text, colour):
    """Check colour names in both folder names and filenames."""
    folder_colour = colour_folder_map.get(colour)

    possible_names = [
        alias for alias, mapped_colour in color_aliases.items()
        if mapped_colour == colour
    ]

    if folder_colour:
        possible_names.append(folder_colour)

    return any(
        re.search(r"\b" + re.escape(clean_text(name)) + r"\b", path_text)
        for name in possible_names
    )


def path_has_clothing(path_text, clothing):
    """Check clothing names in folder names and filenames."""
    if not clothing:
        return True

    words = clothing_groups.get(clothing, [])
    return any(
        re.search(r"\b" + re.escape(clean_text(word)) + r"\b", path_text)
        for word in words
    )

# ---------------- SMART OUTFIT SEARCH ----------------

st.write("")
st.header("✨ Find Your Outfit")
st.write("Search by colour, clothing type or occasion.")

search_query = st.text_input(
    "What are you looking for?",
    placeholder="Example: green traditional suit"
)

if st.button("Find Matching Outfits"):

    query = clean_text(search_query)

    if not query:
        st.warning("Please enter a colour or outfit name.")

    else:
        detected_color = find_colour(query)
        detected_clothing = find_clothing(query)
        detected_occasion = find_occasion(query)

        st.subheader("✨ Your Fashion Recommendations")

        # COLOUR COMBINATIONS
        if detected_color:
            st.write(
                f"Colour combinations for your {detected_color.title()} outfit:"
            )

            combinations = color_options.get(
                detected_color,
                color_options.get(
                    colour_folder_map.get(detected_color, ""),
                    ["White", "Black", "Cream", "Beige", "Gold"]
                )
            )

            for match in combinations:
                st.write(f"👗 {detected_color.title()} + {match}")

        # READ ALL PHOTOS
        all_images = get_all_images()

        def is_traditional_photo(path):
            words = [
                "traditional", "ethnic", "suit", "suits",
                "salwar", "saree", "sarees", "sari",
                "lehenga", "lehenga", "kurti", "kurtis",
                "kurta", "anarkali", "sharara", "gharara",
                "dupatta", "churidar"
            ]
            return any(
                re.search(r"\b" + re.escape(word) + r"\b", path)
                for word in words
            )

        def is_party_photo(path):
            return any(
                word in path.split()
                for word in ["party", "birthday", "cocktail"]
            )

        def is_casual_photo(path):
            return any(
                word in path.split()
                for word in ["casual", "college", "daily"]
            )

        # FILTER BY COLOUR
        colour_photos = [
            item for item in all_images
            if not detected_color
            or path_has_colour(item[1], detected_color)
        ]

        # FILTER BY CLOTHING
        clothing_photos = [
            item for item in colour_photos
            if not detected_clothing
            or path_has_clothing(item[1], detected_clothing)
        ]

        # FILTER BY OCCASION
        if detected_occasion == "traditional":
            exact_photos = [
                item for item in colour_photos
                if is_traditional_photo(item[1])
            ]

        elif detected_occasion == "party":
            exact_photos = [
                item for item in clothing_photos
                if is_party_photo(item[1])
            ]

        elif detected_occasion == "casual":
            exact_photos = [
                item for item in clothing_photos
                if is_casual_photo(item[1])
            ]

        else:
            exact_photos = clothing_photos

        # SHOW PHOTOS
        displayed = set()

        def show_photos(title, photos, description):
            new_photos = [
                item for item in photos
                if item[0] not in displayed
            ]

            if new_photos:
                st.write(f"### {title}")
                st.caption(description)

                columns = st.columns(3)

                for i, (image_path, image_name) in enumerate(new_photos):
                    with columns[i % 3]:
                        st.image(
                            image_path,
                            caption=os.path.basename(image_path),
                            width="stretch"
                        )
                    displayed.add(image_path)

        if exact_photos:
            show_photos(
                "🎯 Best Matching Outfits",
                exact_photos,
                "These photos best match your search."
            )

        # SHOW RELATED PHOTOS AFTER EXACT PHOTOS
        related_photos = [
            item for item in colour_photos
            if item not in exact_photos
        ]

        if related_photos:
            show_photos(
                "✨ More Related Outfit Ideas",
                related_photos,
                "These are other outfit ideas in your selected colour."
            )

        # NO MATCHES
        if not displayed:
            st.warning(
                "No matching photos were found. "
                "Try another colour, clothing type or occasion."
            )

        st.caption(
            "FASHORA matches photos using their folder names "
            "and filenames."
        )


# ---------------- OUTFIT GALLERY ----------------
st.markdown("---")
st.header("🖼️ FASHORA Outfit Gallery")
st.write("Explore all the outfit photos available in your collection.")

gallery_categories = {
    "Casual Outfits": "casual",
    "Dresses": "dresses",
    "Traditional Wear": "traditional",
    "Party Wear": "party"
}

for title, folder in gallery_categories.items():
    folder_path = os.path.join(IMAGE_DIR, folder)

    if os.path.exists(folder_path):
        image_files = []

        for root, folders, files in os.walk(folder_path):
            for filename in files:
                if filename.lower().endswith(
                    (".jpg", ".jpeg", ".png", ".webp")
                ):
                    image_files.append(os.path.join(root, filename))

        if image_files:
            with st.expander(f"{title} ({len(image_files)} photos)"):
                columns = st.columns(3)

                for i, image_path in enumerate(image_files):
                    with columns[i % 3]:
                        st.image(
                            image_path,
                            caption=os.path.basename(image_path),
                            use_container_width=True
                        )