from tweeter_client import init_tweeter
import time

client = init_tweeter()

def test():
    """This is to test the working whether everything is correct by fetching user profile"""
    # user = client.get_me()
    response = client.create_tweet(text="This Tweet was Tweeted using Tweepy and Twitter API v2!")
    print(f"https://twitter.com/user/status/{response.data['id']}")
    # print(user)

def get_me():
    """This is to fetch my data"""
    user = client.get_me()    
    return user.data

def post_text_only_tweet(text):
    """This is to post the tweet with {text}"""
    try:
        time.sleep(2)
        res = client.create_tweet(text=text)
        print(f"https://twitter.com/user/status/{res.data['id']}\n")
        if res.data['id']:
            return True
        else:
            return False
    except Exception as e:
        print(e)
        raise Exception("An error occured in posting tweet!")

if __name__ == "__main__":
    post_text_only_tweet("AI is evolving beyond just big models! 🤯 Get ready for smaller, smarter, and more affordable AI that'll be everywhere. What's your prediction for AI in the next decade? 👇 #AI #FutureOfTech")