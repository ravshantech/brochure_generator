import os
import requests
import json
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from openai import OpenAI

# 1. Setup
load_dotenv(override=True)
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable not set")

client = OpenAI(api_key=api_key)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

# --- TOOL 1: THE SCRAPER ---

def fetch_website_content(url):
    print(f"Reading: {url}")
    try:
        response = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(response.text, 'html.parser')
        title = soup.title.string if soup.title else 'No Title Found'
        
        if soup.body:
            for irrelevant in soup.body(['script', 'style', 'nav', 'img', 'input', 'footer', 'header', 'noscript']):
                irrelevant.decompose()
            text = soup.body.get_text(separator='\n', strip=True)
        else:
            text = ""
        return (title + "\n\n" + text)[:3000]
    except Exception as e:
        print(f"Error reading {url}: {e}")
        return ""

def fetch_website_links(url):
    try:
        response = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(response.text, 'html.parser')
        links = [link.get('href') for link in soup.find_all('a') if link.get('href')]
        return list(set(links))
    except Exception as e:
        print(f"Error fetching links from {url}: {e}")
        return []

# --- TOOL 2: THE ROUTER ---

def select_relevant_links(url, all_links):
    print(f"Analyzing {len(all_links)} links...")
    link_list_str = "\n".join(all_links[:60])

    system_prompt = """
    You are a helpful assistant. 
    Select 2 links from the provided list that are most relevant for a company brochure (About Us, Careers, Investors).
    Format your response as a JSON object with a 'links' list.
    Example: { "links": [{"url": "https://site.com/about", "type": "about"}] }
    IMPORTANT: If links are relative (e.g., /about), keep them as is.
    """

    user_prompt = f"Base URL: {url}\n\nLinks found:\n{link_list_str}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        response_format={"type": "json_object"}
    )
    
    try:
        result = json.loads(response.choices[0].message.content)
        return result.get('links', [])
    except:
        return []

# --- TOOL 3: THE WRITER & TRANSLATOR ---

def stream_gpt_response(system_prompt, user_prompt):
    """
    Helper function to stream response to console and return full text.
    """
    stream = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        stream=True
    )
    
    full_response = ""
    for chunk in stream:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            print(content, end="", flush=True)
            full_response += content
    print("\n") # Newline after stream finishes
    return full_response

def create_brochure(company_name, url):
    # 1. Scrape
    home_content = fetch_website_content(url)
    all_links = fetch_website_links(url)
    relevant_links = select_relevant_links(url, all_links)
    
    combined_content = f"## LANDING PAGE:\n{home_content}\n\n"
    
    for link_obj in relevant_links:
        link_url = link_obj['url']
        if link_url.startswith('/'):
            link_url = url.rstrip('/') + link_url
        print(f"Found relevant page ({link_obj['type']}): {link_url}")
        sub_content = fetch_website_content(link_url)
        combined_content += f"## {link_obj['type'].upper()} PAGE:\n{sub_content}\n\n"

    # 2. Generate English Brochure
    print("\n" + "="*50)
    print("GENERATING ENGLISH BROCHURE...")
    print("="*50 + "\n")
    
    english_sys_prompt = "You are a marketing expert. Write a professional brochure in Markdown."
    english_user_prompt = f"Company: {company_name}\n\nContent:\n{combined_content}"
    
    english_brochure = stream_gpt_response(english_sys_prompt, english_user_prompt)

    # 3. Translate to Uzbek
    print("\n" + "="*50)
    print("TRANSLATING TO UZBEK...")
    print("="*50 + "\n")

    uzbek_sys_prompt = """
    You are a professional translator. 
    Translate the following Markdown content into Uzbek.
    IMPORTANT: Maintain all Markdown formatting (headers ##, bolding **, lists -) exactly as they are.
    """
    
    uzbek_brochure = stream_gpt_response(uzbek_sys_prompt, english_brochure)
    
    return english_brochure, uzbek_brochure

# --- EXECUTION ---
if __name__ == "__main__":
    english, uzbek = create_brochure("Hugging Face", "https://huggingface.co")
    
    # Save both versions
    with open("brochure_en.md", "w", encoding="utf-8") as f:
        f.write(english)
        
    with open("brochure_uz.md", "w", encoding="utf-8") as f:
        f.write(uzbek)
        
    print(f"\nSaved brochures to 'brochure_en.md' and 'brochure_uz.md'")