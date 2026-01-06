# twitter.py
import tweepy
import os


# Splits larger texts into smaller chunks (each under 100 characters)
def splitLargeMessage(message):
    messages = []
    shortMessage = ""
    if len(message) < 100:
        return [message]
    for word in message.split(" "):
        shortMessage += word + " "
        if len(shortMessage) >= 100:
            # Remove trailing word and whitespace before appending
            shortMessage = shortMessage.rstrip(" ")
            messages.append(shortMessage)
            shortMessage = ""
    if shortMessage:  # Append any remaining text
        messages.append(shortMessage)
    return messages


# Reads out the text via Google voice (best quality)
def readText(message):
    os.system('speaker-test -t sine -f 1 -c 2 -s 1')  # Start tone
    for smallMessage in splitLargeMessage(message):
        os.system(f'/home/pi/speech.sh "{smallMessage}"')  # Use f-string for clarity
    os.system('speaker-test -t sine -f 1 -c 2 -s 1')  # End tone


# Gets the most recent tweet from a specified user (default: S_Easley_Walsh)
def get_tweet(user="S_Easley_Walsh"):
    with open("bearer_token.txt", "r") as f:
        bearer_token = f.read().strip()
    client = tweepy.Client(bearer_token)
    query = f'from:{user}'
    tweets = client.search_recent_tweets(query=query, tweet_fields=['context_annotations', 'created_at'],
                                         max_results=100)
    if tweets.data:
        return tweets.data[0].text  # Return first tweet text
    return None
