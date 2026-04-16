# AI Data Assistant — LLM-powered Query & Insight Generator

## Overview
This project is a lightweight prototype of an AI-enabled data assistant that converts natural-language questions into structured analytical answers.

It was built to explore how LLMs can sit on top of traditional analytics workflows and make tabular data more accessible through plain-English interaction.

## What it does
The assistant:
1. loads structured CSV data
2. applies predefined analytical logic using Python and pandas
3. returns a structured analytical result
4. optionally uses the OpenAI API to generate a concise business-friendly summary

## Example questions
- What are the top 5 categories by revenue?
- Which region has the highest average order value?
- Summarize this dataset

## Tech stack
- Python
- pandas
- OpenAI API
- CSV-based tabular data

## Architecture
User Question → Python Logic → Structured Result → OpenAI Summary → Final Response

## Why I built this
My background is in data analytics and reporting, and I wanted to build a simple AI-enabled workflow that connects structured data analysis with LLM-based summarisation.

This project helped me explore:
- prompt engineering
- workflow automation
- natural-language-to-insight interaction
- modular design for data assistants

## How to run
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
````

3. Add your API key to a `.env` file or export it as an environment variable
4. Run:

   ```bash
   python app.py
   ```

## Future improvements

* add SQL database connectivity
* support more dynamic query routing
* add function-calling / tool schema support
* expose the workflow as a simple API
* add evaluation test cases for response accuracy

## Author

Akansha Sharma