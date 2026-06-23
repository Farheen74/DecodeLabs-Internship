from flask import Flask, render_template, request

app = Flask(__name__)

recommendations = {
    "technology": {
        "title": "Technology",
        "items": [
            {"name": "Artificial Intelligence", "emoji": "🤖"},
            {"name": "Machine Learning", "emoji": "📊"},
            {"name": "Web Development", "emoji": "💻"},
            {"name": "Cyber Security", "emoji": "🛡️"},
            {"name": "Cloud Computing", "emoji": "☁️"},
            {"name": "Data Science", "emoji": "🔬"}
        ]
    },
    "sports": {
        "title": "Sports",
        "items": [
            {"name": "Football", "emoji": "⚽"},
            {"name": "Cricket", "emoji": "🏏"},
            {"name": "Basketball", "emoji": "🏀"},
            {"name": "Tennis", "emoji": "🎾"},
            {"name": "Fitness Training", "emoji": "🏋️"},
            {"name": "Yoga & Wellness", "emoji": "🧘"},
            {"name": "Swimming", "emoji": "🏊"},
            {"name": "Boxing", "emoji": "🥊"},
            {"name": "Cycling", "emoji": "🚴"},
            {"name": "Hiking", "emoji": "⛰️"},
            {"name": "Golf", "emoji": "⛳"},
            {"name": "Volleyball", "emoji": "🏐"}
        ]
    },
    "music": {
        "title": "Music",
        "items": [
            {"name": "Spotify", "emoji": "🎧"},
            {"name": "Guitar Learning", "emoji": "🎸"},
            {"name": "Piano Lessons", "emoji": "🎹"},
            {"name": "Music Production", "emoji": "🎛️"},
            {"name": "Songwriting", "emoji": "✍️"},
            {"name": "Beat Making", "emoji": "🥁"},
            {"name": "Violin Mastery", "emoji": "🎻"},
            {"name": "Drum Techniques", "emoji": "🥁"},
            {"name": "Podcast Creation", "emoji": "🎙️"},
            {"name": "DJ Mixing", "emoji": "🎼"},
            {"name": "Rap & Vocals", "emoji": "🎤"},
            {"name": "Jazz Improvisation", "emoji": "🎺"}
        ]
    },
    "movies": {
        "title": "Movies",
        "items": [
            {"name": "Inception", "emoji": "🎬"},
            {"name": "Interstellar", "emoji": "🌌"},
            {"name": "Avengers", "emoji": "🦸"},
            {"name": "The Dark Knight", "emoji": "🦇"},
            {"name": "Sci-Fi Classics", "emoji": "🚀"},
            {"name": "Documentaries", "emoji": "🎥"},
            {"name": "Action Thrillers", "emoji": "💥"},
            {"name": "Horror Films", "emoji": "👻"},
            {"name": "Comedy Shows", "emoji": "😂"},
            {"name": "Romance Dramas", "emoji": "💕"},
            {"name": "Animated Favorites", "emoji": "🎞️"},
            {"name": "Crime Series", "emoji": "🔍"}
        ]
    },
    "books": {
        "title": "Books",
        "items": [
            {"name": "Atomic Habits", "emoji": "📘"},
            {"name": "Rich Dad Poor Dad", "emoji": "📗"},
            {"name": "Deep Work", "emoji": "📙"},
            {"name": "Think and Grow Rich", "emoji": "📖"},
            {"name": "Fiction Bestsellers", "emoji": "🧠"},
            {"name": "Self Improvement", "emoji": "🌱"},
            {"name": "The Alchemist", "emoji": "📚"},
            {"name": "1984 Classics", "emoji": "📕"},
            {"name": "Mindset Psychology", "emoji": "🧩"},
            {"name": "Business Strategy", "emoji": "💼"},
            {"name": "Adventure Novels", "emoji": "⚔️"},
            {"name": "Science Exploration", "emoji": "🔭"}
        ]
    }
}

keyword_map = {
    "technology": "technology",
    "tech": "technology",
    "ai": "technology",
    "artificial intelligence": "technology",
    "machine learning": "technology",
    "web development": "technology",
    "web": "technology",
    "coding": "technology",
    "programming": "technology",
    "sports": "sports",
    "football": "sports",
    "soccer": "sports",
    "cricket": "sports",
    "basketball": "sports",
    "tennis": "sports",
    "fitness": "sports",
    "swimming": "sports",
    "boxing": "sports",
    "cycling": "sports",
    "hiking": "sports",
    "golf": "sports",
    "volleyball": "sports",
    "music": "music",
    "guitar": "music",
    "piano": "music",
    "spotify": "music",
    "violin": "music",
    "drums": "music",
    "podcast": "music",
    "dj": "music",
    "rap": "music",
    "jazz": "music",
    "movie": "movies",
    "movies": "movies",
    "film": "movies",
    "films": "movies",
    "series": "movies",
    "action": "movies",
    "thriller": "movies",
    "horror": "movies",
    "comedy": "movies",
    "romance": "movies",
    "animated": "movies",
    "crime": "movies",
    "book": "books",
    "books": "books",
    "reading": "books",
    "habits": "books",
    "self improvement": "books",
    "fiction": "books",
    "novel": "books",
    "psychology": "books",
    "business": "books",
    "adventure": "books",
    "science": "books"
}

default_recommendations = [
    {"name": "Explore New Technologies", "emoji": "🚀"},
    {"name": "Read Books", "emoji": "📚"},
    {"name": "Watch Educational Videos", "emoji": "📺"},
    {"name": "Learn New Skills", "emoji": "🛠️"}
]

sample_interests = [
    "AI",
    "Web Development",
    "Football",
    "Guitar",
    "Inception",
    "Books"
]

@app.route('/', methods=['GET', 'POST'])
def home():
    result = []
    message = 'Discover recommendations that match your interests.'
    interest = ''

    if request.method == 'POST':
        interest = request.form.get('interest', '').strip()
        normalized = interest.lower()

        for keyword, category in keyword_map.items():
            if keyword in normalized:
                result = recommendations[category]['items']
                message = f"Smart picks for {recommendations[category]['title']}."
                break

        if not result:
            result = default_recommendations
            message = 'Here are some useful recommendations to get you started.'

    return render_template('index.html', result=result, message=message, interest=interest, sample_interests=sample_interests)

if __name__ == '__main__':
    app.run(debug=True)
