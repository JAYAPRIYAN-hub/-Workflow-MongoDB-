# Product Catalogue Description Writer

## 1. Project Overview

Product Catalogue Description Writer is an AI-powered application that automatically generates product titles, descriptions and SEO keywords from product attributes.

It helps e-commerce businesses create consistent and attractive product catalogue content.

## 2. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- GPT-OSS 20B model

## 3. Dataset Details

Dataset filename: `products.csv`

Dataset location: `data/products.csv`

Required columns:
- product_id
- category
- brand
- material
- color
- size
- price
- features

The dataset contains 60 sample product records across multiple categories.

## 4. Main Features

- Upload product CSV files.
- Validate required dataset columns.
- Identify missing product attributes.
- Generate AI product titles.
- Generate product descriptions.
- Generate 5 SEO keywords per product.
- Select Premium or Friendly writing tone.
- Display title character counts and description word counts.
- Validate generated content.
- Download generated results as CSV.

## 5. AI Workflow

1. User uploads a product CSV file.
2. The application validates the dataset.
3. Missing product attributes are identified.
4. Product information is sent to the Groq API.
5. The AI generates titles, descriptions and keywords.
6. Python validates the generated output.
7. Results are displayed in Streamlit.
8. The user downloads the generated CSV file.

## 6. Installation

Install the required packages:

```bash
py -m pip install -r requirements.txt
```

Run the application:

```bash
py -m streamlit run app.py
```

## 7. API Configuration

Create `.streamlit/secrets.toml` and add your Groq API key:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never upload your actual API key to GitHub.

## 8. Testing

The application should be tested with at least 10 products.

Check:
- Title length: maximum 70 characters.
- Description length: 60–90 words.
- Exactly 5 SEO keywords.
- Unsupported product claims.
- Missing product attributes.
- Premium and Friendly writing tones.

Add your actual test results in `test-log.md`.

## 9. Prompt Improvement

An improved prompt was introduced to encourage natural descriptions, reduce repetition and prevent unsupported product claims.

Record the actual before-and-after testing results in `test-log.md`.

## 10. Responsible AI

- Use only the product information provided.
- Avoid unsupported product claims.
- Review generated descriptions manually.
- Do not use confidential or personal information.
- Keep the API key private.

## 11. Project Structure

```text
Product_Catalogue_Writer/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── test-log.md
├── test_groq.py
│
├── data/
│   └── products.csv
│
├── prompts/
│   └── prompts.md
│
└── .streamlit/
    └── secrets.toml
```

## 12. Project Links

GitHub Repository: Add your GitHub link here.

Live Application: Add your Streamlit Cloud link here.
