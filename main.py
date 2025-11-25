from post_generator import post_generator
from tweeter_utils import post_text_only_tweet
import time

def main(url):
    try:
        text = post_generator(url)
        p = post_text_only_tweet(text)
        if p:
            print("Posted successfully\n")
        else:
            print("Post failed\n")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main("https://www.ibm.com/think/insights/artificial-intelligence-future")