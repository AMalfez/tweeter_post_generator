from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

class TweetPost(BaseModel):
    """This is the structured output for generated content"""
    content: str = Field(..., description="The content in tweeter post.")

model = init_chat_model("google_genai:gemini-2.5-flash-lite")

model_with_structure = model.with_structured_output(TweetPost)