from openai import OpenAI
from app.core.config import settings
from langfuse import Langfuse
from app.core.config import settings

langfuse = Langfuse(
    public_key=settings.LANGFUSE_PUBLIC_KEY,
    secret_key=settings.LANGFUSE_SECRET_KEY,
    host=settings.LANGFUSE_HOST
)

client = OpenAI(api_key=settings.OPENAI_API_KEY)

def analyze_api(api_text: str) -> dict:
    try:
        trace = langfuse.trace(
            name="api-analysis",
            input={"api_text": api_text}
        )

        prompt = f"""
        You are an API design expert.
        Analyze the following API and return:
        - REST score (1-10)
        - Security score (1-10)
        - Problems found
        - Suggestions

        API:
        {api_text}
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        output = response.choices[0].message.content
        parsed = json.loads(output)
        validated = AnalysisResult(**parsed)

        trace.update(
            output={"analysis": output}
        )

        return validated
    except Exception as e:
        print(e)
        return {
            "analysis": "Error analyzing API"
        }