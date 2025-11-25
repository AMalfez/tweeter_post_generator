from model import model
from web_crawler import get_url_text

def post_generator(url):
    """This function fetches the content from article and converts to engaging Tweets"""
    try:
        context = get_url_text(url)

        prompt = f"""
            You are a social media expert. Using the following article, generate just one engaging and concise (below 500 character) Twitter post that encourage interaction and shares.

            Requirements for each post:
            - A catchy hook
            - Lessons learned from article.
            - Ensure the tone is conversational, engaging, and professional

            Articles:
            {context}

            ONLY GIVE POST CONTENT AS OUTPUT, NOTHING EXTRA
            """
        
        res = model.invoke(prompt)
        
        return res.content

    except Exception as e:
        print(e)
        raise Exception('An error occured in generating post')



if __name__ == "__main__":
    print(post_generator("https://www.ibm.com/think/insights/artificial-intelligence-future"))
