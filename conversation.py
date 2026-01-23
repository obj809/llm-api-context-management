# conversation.py

GENERIC_TRIP_CONVERSATION = [
    {"role": "user", "content": "I want to plan a holiday trip to Japan."},
    {"role": "assistant", "content": "When do you want to travel, and how many days will the trip last?"},

    {"role": "user", "content": "I want to travel in late April for 8 days."},
    {"role": "assistant", "content": "Is this your first time visiting Japan?"},

    {"role": "user", "content": "Yes, this will be my first trip to Japan."},
    {"role": "assistant", "content": "Do you have a maximum flight duration you want to stay under?"},

    {"role": "user", "content": "Yes, I want flights that are under 10 hours."},
    {"role": "assistant", "content": "Which cities or regions in Japan do you want to visit?"},

    {"role": "user", "content": "I want to visit Tokyo and Kyoto."},
    {"role": "assistant", "content": "Do you want to split your time between these cities?"},

    {"role": "user", "content": "Yes, I want to visit both cities during the trip."},
    {"role": "assistant", "content": "How would you describe your daily travel pace?"},

    {"role": "user", "content": "I want a relaxed pace with one planned activity per day."},
    {"role": "assistant", "content": "Are there any specific activities you want to include?"},

    {"role": "user", "content": "I want to visit temples, try local Japanese food, and take one day trip from Tokyo."},
    {"role": "assistant", "content": "Will you use public transportation like trains and subways to get around?"},

    {"role": "user", "content": "Yes, I plan to use trains and subways."},
    {"role": "assistant", "content": "Thanks. All necessary details have been confirmed."},
]
