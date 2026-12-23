# Island Awakening Retreat Assistant

I built this assistant for Surf & Flow, an Island Awakening retreat in Sri Lanka from January 22 to 29, 2027. The idea came from planning the itinerary. At 10:30 on January 23, guests who chose surfing have Surf Pickup, while guests who opted out have Free Time. The assistant answers in Arabic or English and uses the guest's choice to look up the right activity.

## How it works

The LLM runs on Groq. The agent uses LangChain `@tool` functions to look up the itinerary or search a small bilingual retreat guide. For guide questions, it retrieves relevant sections using multilingual embeddings and cites the section it used when it can answer.

## Run in Colab

1. Download `Island_Awakening_Retreat_Assistant.ipynb` and open it in Google Colab.
2. In **Secrets**, add a Groq API key as `GROQ_API_KEY` and enable **Notebook access**.
3. Upload `island_awakening_demo.py` to `/content` through the Colab **Files** tab.
4. Run the notebook from top to bottom. The first run downloads the embedding model.
5. Open the chat output at the bottom and try “What is this retreat about?” or “I opted out of surfing. What's on my schedule at 10:30 on January 23?”

## Evaluation

The latest run passed all five automated checks, compared with four of five before revising the instructions. The first run made an unnecessary guide lookup before asking about the guest's surfing preference. After the update, the agent asked for clarification directly. The cases also cover both itinerary choices, a meal answer with a guide citation, and a question the guide could not answer.

This project was developed as part of the Developing Generative AI Solutions (AE-203) training program at SDAIA Academy.

[SDAIA Academy GitHub](https://github.com/SDAIAAcademy)
