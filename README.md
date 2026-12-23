# Island Awakening Retreat Assistant

I built this assistant for Surf & Flow, an Island Awakening retreat in Sri Lanka from January 22 to 29, 2027. The idea came from planning the itinerary. At 10:30 on January 23, guests who chose surfing have Surf Pickup, while guests who opted out have Free Time. The assistant answers in Arabic or English and uses the guest's choice to look up the right activity.

## How it works

The LLM runs on Groq. The agent uses LangChain `@tool` functions to look up the itinerary or search a small bilingual retreat guide. For guide questions, it retrieves relevant sections using multilingual embeddings and cites the section it used when it can answer.

## How to run

1. [Open the notebook in Google Colab](https://colab.research.google.com/github/mfaljubeir/awakening-retreat-assistant/blob/main/Island_Awakening_Retreat_Assistant.ipynb).
2. In Colab, open **Secrets** (🔑). Add your Groq API key as `GROQ_API_KEY` and enable **Notebook access**.
3. Download [island_awakening_demo.py](./island_awakening_demo.py) from this repository and upload it to `/content` using Colab’s **Files** tab.
4. Select **Runtime → Run all**. The first run downloads the multilingual embedding model.
5. Scroll to the bottom to use the **Surf & Flow** chat. Try “What is this retreat about?” or “What’s on my schedule at 10:30 on January 23 if I skip surfing?”

## Evaluation

The latest run passed all five automated checks, compared with four of five before revising the instructions. The first run made an unnecessary guide lookup before asking about the guest's surfing preference. After the update, the agent asked for clarification directly. The cases also cover both itinerary choices, a meal answer with a guide citation, and a question the guide could not answer.

This project was developed as part of the Developing Generative AI Solutions (AE-203) training program at SDAIA Academy.

[SDAIA Academy GitHub](https://github.com/SDAIAAcademy)
