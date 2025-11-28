from dotenv import load_dotenv
from openai import OpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()
client = OpenAI()

def split_text(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=300)
    return splitter.split_text(text)

def generate_notes(transcript):
    prompt = f"""
Convert the following transcript into structured study notes with headings and bullet points.

Transcript:
{transcript}
"""
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    ).choices[0].message.content


def generate_summary(transcript):
    prompt = f"""
Summarize the following YouTube transcript into a concise 8–12 sentence explanation.

Transcript:
{transcript}
"""
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    ).choices[0].message.content


def generate_quiz(transcript):
    prompt = f"""
Generate 10 multiple-choice questions (MCQs) with answer keys from this transcript.

Transcript:
{transcript}
"""
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    ).choices[0].message.content


def generate_flashcards(transcript):
    prompt = f"""
Generate 15 flashcards in this format:

Q: ...
A: ...

Transcript:
{transcript}
"""
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    ).choices[0].message.content
