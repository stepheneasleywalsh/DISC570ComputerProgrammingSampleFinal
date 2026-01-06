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
