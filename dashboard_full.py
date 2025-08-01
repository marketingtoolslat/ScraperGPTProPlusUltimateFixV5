import gradio as gr
import requests

def scrape_url(url):
    try:
        response = requests.post("https://scrapergptproplus-ultimate-complete.onrender.com/scrape", json={"url": url})
        return response.json()
    except Exception as e:
        return {"error": str(e)}

iface = gr.Interface(fn=scrape_url, inputs="text", outputs="json", title="ScraperGPT Pro++", description="Extrae campañas de Facebook Ads por URL.")
iface.launch()