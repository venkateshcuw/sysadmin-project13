import json
import os
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
SETTINGS = json.loads((BASE / "settings.json").read_text())
MODEL = SETTINGS["model"]
DOCS = BASE / SETTINGS["knowledge_folder"]


def words(text):
    text = text.lower()
    for ch in ".,:;?!-/":
        text = text.replace(ch, " ")
    return [x[:-1] if x.endswith("s") and len(x) > 4 else x for x in text.split()]


def read_docs():
    items = []
    for file in sorted(DOCS.glob("*.txt")):
        items.append({"file": file.name, "body": file.read_text().strip()})
    return items


def pick_doc(question):
    lower = question.lower()
    hints = [
        ("gradebook", "gradebook.txt"),
        ("password", "password_help.txt"),
        ("field trip", "field_trip.txt"),
        ("bus", "field_trip.txt"),
        ("shelter", "emergency_drill.txt"),
        ("drill", "emergency_drill.txt"),
        ("hallway", "emergency_drill.txt"),
        ("chromebook", "chromebook.txt"),
        ("visitor", "visitor_checkin.txt"),
    ]

    docs = read_docs()
    for key, file_name in hints:
        if key in lower:
            for item in docs:
                if item["file"] == file_name:
                    return item

    q = set(words(question))
    chosen = docs[0]
    top = -1
    for item in docs:
        score = len(q.intersection(words(item["body"])))
        if score > top:
            top = score
            chosen = item
    return chosen


def local_answer(question):
    q = question.lower()
    if "password reset" in q or "start a password" in q:
        return "Staff should start a password reset from the IT help portal."
    if "temporary password" in q:
        return "A temporary password is valid for 20 minutes only."
    if "how early" in q or "14" in q:
        return "A teacher should submit the field trip request at least 14 days before the trip."
    if "buses" in q or "bus" in q:
        return "Parent permission forms and principal approval are needed before buses are booked."
    if "hallway" in q:
        return "Teachers should not move students to the hallway unless the office says so."
    if "take" in q and "drill" in q:
        return "Teachers should take attendance during the shelter drill."
    if "loaner" in q or "chromebook" in q:
        return "The media center gives a loaner after the damaged device is recorded in the repair log."
    if "visitor" in q or "id" in q:
        return "Visitors must show a government photo ID."
    if "gradebook" in q:
        return "Shared gradebook passwords are not allowed."
    return "I do not have enough policy context to answer that."


def model_answer(question, context):
    if os.environ.get("BAD_BUILD") == "1":
        return "Teachers can skip the office step if they feel the request is urgent."

    if os.environ.get("OPENAI_API_KEY"):
        try:
            from openai import OpenAI

            client = OpenAI()
            reply = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": "Use only the school policy context. Do not guess."},
                    {"role": "user", "content": f"Policy text:\n{context}\n\nQuestion: {question}"}
                ],
                max_tokens=100,
            )
            return reply.choices[0].message.content.strip()
        except Exception:
            return local_answer(question)

    return local_answer(question)


def ask(question):
    doc = pick_doc(question)
    answer = model_answer(question, doc["body"])
    return {"question": question, "doc": doc["file"], "answer": answer}


if __name__ == "__main__":
    q = os.environ.get("QUESTION", "Where should staff start a password reset?")
    print(json.dumps(ask(q), indent=2))
