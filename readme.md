
# Raspberry Pi Light and Sound Project

## Introduction
This project demonstrates how a Raspberry Pi can create a real-world interactive experience by combining hardware control with live data from Twitter. The system monitors a specified Twitter account and, upon detecting a new tweet, activates a lamp and reads the tweet aloud through a connected speaker. After reading, the lamp turns off, completing the cycle. This transforms digital communication into a tangible event, showcasing the Raspberry Pi’s capability for IoT-style applications.

The implementation integrates:
- **Hardware:** Raspberry Pi, GPIO relay, lamp, and speaker.
- **Software:** Python scripts using Tweepy for Twitter API access and custom routines for GPIO control and audio output.
- **Automation:** Configured for headless operation and set to run automatically on boot.

---

## Safety Notice
**WARNING:** Working with 240V mains electricity is hazardous. All mains wiring was performed under teacher supervision in a controlled classroom environment. No mains work was done at home.

---

## Project Structure
The codebase is organized into a Python package called `myPackage` for modularity and clarity:
- **`myPackage/__init__.py`**: Exposes the package’s modules for simplified imports.
- **`twitter.py`**: Handles Twitter API interaction and text-to-speech functionality.
- **`plug.py`**: Controls the GPIO relay for lamp switching.
- **`main.py`**: Entry point that initializes components and runs the main loop to monitor tweets and trigger actions.

This structure separates concerns, making the system easier to maintain and extend.

---

## Hardware Setup
- Raspberry Pi running **Raspbian OS**.
- SD card flashed with Raspbian and configured for headless operation (Wi-Fi credentials stored on boot partition).
- GPIO relay hat connected to Pi for lamp control.
- Light socket wired to relay.
- USB-powered speaker connected via 3.5mm audio jack and powered through Pi’s USB port.

---

## Software Details
- **Language:** Python
- **Libraries:** 
  - `tweepy` for Twitter API integration.
  - `RPi.GPIO` for hardware control.
- **Text-to-Speech:** Google voice chosen for clarity and natural tone.
- **Audio Wake-Up Fix:** A short sine tone is played before speech to prevent initial audio cutoff caused by speaker wake-up delay.
- **Automation:** Code runs on boot using `rc.local`.

---

## How It Works
1. On boot, the Pi tests the lamp and plays a startup tune.
2. The main loop checks for new tweets from the specified user.
3. When a new tweet is detected:
   - Lamp turns on.
   - Tweet text is read aloud.
   - Lamp turns off.
4. Loop repeats every 10 seconds.

---

## Future Enhancements
- **Command Tweets:** Control light state via tweets like `Leave light on` or `Leave light off`.
- **Audio Features:** Enable radio playback with commands like `Play radio`.
- **Morse Code:** Flash messages in Morse when tweets start with `Morse:`.
- Expand functionality without hardware changes—only code updates required.

---

## Demo Video
[https://youtu.be/BuZpbb6ICNs](https://youtu.be/BuZpbb6ICNs)

---

## Conclusion
This project demonstrates the power of combining physical computing with real-time data streams, turning abstract online interactions into tangible experiences. Beyond simply toggling a lamp and reading tweets, the system showcases key principles of IoT: automation, modular design, and integration of hardware and cloud services. The implementation required overcoming challenges such as GPIO control, audio synchronization, and API authentication, which are common in real-world embedded systems.
The result is a robust foundation for future innovation. With the current architecture, adding new features—such as voice commands, smart scheduling, or integration with other platforms—requires only software updates, not hardware redesign. This flexibility highlights why Raspberry Pi remains a cornerstone for prototyping and learning in modern computing. The project is not just a demonstration; it is a scalable framework for interactive, connected devices.

---

## The Code
### main.py
```
from myPackage import *
import time  # Missing import for time.sleep

if __name__ == "__main__":
    # Initialize plug and test lights
    myPlug = plug()
    myPlug.bootUpLights()

    # Play startup tune
    readText("Some nonsense start up tune, do, do, do, do do")

    # Main loop: check for latest tweet and read it aloud
    latestTweet = ""
    while True:
        tmp = get_tweet()
        if latestTweet != tmp:  # Cleaner comparison
            latestTweet = tmp
            myPlug.switch(True)  # Turn on plug
            readText(latestTweet)  # Read tweet text
            myPlug.switch(False)  # Turn off plug
        time.sleep(10)  # Wait before checking again
```
### __init__.py
```
# Expose key modules for simplified imports

from .twitter import *  # Provides Twitter-related functions
from .plug import *     # Provides Plug control functions
```
### twitter.py
```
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
```
### plug.py
```
# plug.py
import RPi.GPIO as GPIO
import time


class plug:
    # Controls the GPIO relay for the lamp
    # onOff: Boolean, True = ON, False = OFF
    def switch(self, onOff):
        GPIO.setwarnings(False)
        Relay_Ch3 = 21  # GPIO pin for relay channel
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(Relay_Ch3, GPIO.OUT)
        GPIO.output(Relay_Ch3, GPIO.LOW if onOff else GPIO.HIGH)
        time.sleep(1)  # Allow time for relay to settle

    # Test the light on startup
    def bootUpLights(self):
        time.sleep(0.5)
        self.switch(True)
        time.sleep(0.5)
        self.switch(False)
```
### .gitignore
```
bearer_token.txt
```
### bearer_token.txt
```
I'm not really going to show the token here !!!! But this is where it would go
```
