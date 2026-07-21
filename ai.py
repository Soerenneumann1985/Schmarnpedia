
import os

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=os.environ["api_key"]
)

topics = {

}


prompt = f"""
Du bist ein preisgekrönter Comedy-Autor.

Schreibe eine originelle und witzige Geschichte auf Deutsch.

Die Geschichte muss diese fünf Wikipedia-Themen kreativ miteinander verbinden:

- {topics[0]}
- {topics[1]}
- {topics[2]}
- {topics[3]}
- {topics[4]}

Vorgaben:
- Humorvoll und überraschend
- Natürliche Dialoge
- Alle Themen sind wichtig für die Handlung
- Ein klarer Anfang, Mittelteil und Schluss
- Abschluss mit einer witzigen Pointe
- Maximal 300 Wörter
"""

response = client.responses.create(
    model="gpt-5-nano",
    input=prompt
)

print(response.output_text)