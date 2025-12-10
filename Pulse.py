import random
import time

# A mix of positive and negative reviews to simulate a live stream
stream_data = [
    "I love this product",
    "This is the worst service ever",
    "Absolutely fantastic experience",
    "I am very disappointed",
    "I hate this bad service",
    "The best day of my life",
    "Totally useless app",
    "Can't wait to use this again"
]
# A function to give us one random tweet
def get_random_tweet():
    return random.choice(stream_data)