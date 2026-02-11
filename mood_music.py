import webbrowser
import urllib.parse

# Your song library
song_library = {
    "telugu": {
        "happy": ["'Bujji Thalli' - Thandel", "'Neevalle' - Sid Sriram", "'Hridayam Lopala' - Kingdom"],
        "sad": ["'Yemi Cheyamanduve' - Sakhi", "'Pasi Manase' - Kaantha"],
        "energetic": ["'Dabidi Dibidi' - Thaman S", "'Ramuloo Ramulaa' - Ala Vaikunthapurramuloo"]
    },
    "hindi": {
        "happy": ["'Sooraj Dooba Hain' - Roy", "'Gallan Goodiyaan' - Dil Dhadakne Do"],
        "sad": ["'Channa Mereya' - Ae Dil Hai Mushkil", "'Agar Tum Saath Ho' - Tamasha"],
        "energetic": ["'Malhari' - Bajirao Mastani", "'Zingaat' - Dhadak"]
    },
    "tamil": {
        "happy": ["'Jolly O Gymkhana' - Beast", "'Kutti Story' - Master"],
        "sad": ["'Po Nee Po' - 3", "'Kanave Kanave' - David"],
        "energetic": ["'Pathala Pathala' - Vikram", "'Rakita Rakita' - Jagame Thandhiram"]
    },
    "english": {
        "happy": ["'Happy' - Pharrell Williams", "'Walking on Sunshine' - Katrina"],
        "sad": ["'Someone Like You' - Adele", "'Fix You' - Coldplay"],
        "energetic": ["'Blinding Lights' - The Weeknd", "'Eye of the Tiger' - Survivor"]
    }
}

# The Loop starts here
while True:
    print("\n" + "="*30)
    print("      🎧 MOOD DJ MENU 🎧      ")
    print("="*30)
    print("Available: Telugu, Hindi, Tamil, English")
    print("(Type 'exit' to close the program)")
    
    selected_lang = input("\nWhich language do you want? ").lower()

    # 1. Check for Exit
    if selected_lang == 'exit':
        print("Goodbye! Enjoy your music. 🎵")
        break

    # 2. Check if Language exists
    if selected_lang in song_library:
        print(f"Moods: Happy, Sad, Energetic")
        selected_mood = input(f"How are you feeling? ").lower()
        
        if selected_mood in song_library[selected_lang]:
            songs = song_library[selected_lang][selected_mood]
            
            print(f"\n--- {selected_lang.title()} {selected_mood.title()} Songs ---")
            for i, song in enumerate(songs, 1):
                print(f"{i}. {song}")

            # 3. Choose the song
            user_choice = input("\nType the name (or part of the name) of the song to play: ").lower()
            
            found_song = None
            for song in songs:
                if user_choice in song.lower():
                    found_song = song
                    break
            
            if found_song:
                print(f"🚀 Opening YouTube for: {found_song}")
                # We add "song" to the search query to get the music video specifically
                query = urllib.parse.quote(f"{found_song} official song")
                url = f"https://www.youtube.com/results?search_query={query}"
                webbrowser.open(url)
            else:
                print("❌ Song not found. Try again!")
        else:
            print("❌ Invalid mood.")
    else:
        print("❌ Language not supported.")