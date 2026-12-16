
import os
import json
import re
import streamlit as st
import pandas as pd
from groq import Groq

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Product Catalogue Description Writer",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Product Catalogue Description Writer")
st.write("Generate AI-powered product titles, descriptions and SEO keywords.")

REQUIRED_COLUMNS = [
    "product_id", "category", "brand", "material",
    "color", "size", "price", "features"
]

MODEL = "openai/gpt-oss-20b"

# ---------------- API CONNECTION ----------------

def get_api_key():
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return os.getenv("GROQ_API_KEY")


# ---------------- PROMPT ----------------


def create_prompt(product, tone):
    product_data = {
        column: str(product[column])
        for column in REQUIRED_COLUMNS
    }

    return f"""
You are an expert e-commerce product copywriter.

Create high-quality product catalogue content.

Writing tone: {tone}

Product information:
{json.dumps(product_data, ensure_ascii=False)}

STRICT REQUIREMENTS:

1. Write an attractive product title with a maximum of 70 characters.
2. Write a product description between 60 and 90 words.
3. Generate exactly 5 relevant SEO search keywords.
4. Use only the product information provided above.
5. Never invent product specifications, certifications, materials,
   performance details, or benefits.
6. Do not assume information that is not provided.
7. Avoid repetitive sentences and unnecessary words.
8. Use natural, grammatically correct language.
9. Make the description easy for customers to understand.
10. Follow the selected writing tone consistently.
11. Return valid JSON only, without Markdown or extra explanations.

Required JSON structure:
{{
    "title": "Product title",
    "description": "Product description",
    "keywords": [
        "keyword1",
        "keyword2",
        "keyword3",
        "keyword4",
        "keyword5"
    ]
}}
"""

# ---------------- VALIDATION ----------------

def count_words(text):
    return len(text.split())


def validate_output(result, product):
    errors = []

    title = result.get("title", "")
    description = result.get("description", "")
    keywords = result.get("keywords", [])

    if not isinstance(title, str) or not title.strip():
        errors.append("Invalid or empty title.")
    elif len(title) > 70:
        errors.append("Title exceeds 70 characters.")

    if not isinstance(description, str) or not description.strip():
        errors.append("Invalid or empty description.")
    else:
        words = count_words(description)
        if words < 60 or words > 90:
            errors.append(f"Description has {words} words; required 60–90.")

    if not isinstance(keywords, list) or len(keywords) != 5:
        errors.append("Exactly 5 keywords are required.")
    elif not all(isinstance(k, str) and k.strip() for k in keywords):
        errors.append("One or more keywords are empty or invalid.")

    # Check that generated numbers are present in the source product.
    source_text = " ".join(str(product[c]) for c in REQUIRED_COLUMNS)
    generated_text = f"{title} {description} {' '.join(keywords) if isinstance(keywords, list) else ''}"

    source_numbers = set(re.findall(r"\d+(?:\.\d+)?", source_text))
    generated_numbers = set(re.findall(r"\d+(?:\.\d+)?", generated_text))

    unsupported_numbers = generated_numbers - source_numbers

    if unsupported_numbers:
        errors.append(
            "Possible unsupported numbers: " +
            ", ".join(sorted(unsupported_numbers))
        )

    return errors


# ---------------- AI GENERATION ----------------

def generate_content(client, product, tone):
    prompt = create_prompt(product, tone)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "Return only valid JSON. Do not use Markdown."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_completion_tokens=700
    )

    answer = response.choices[0].message.content.strip()

    answer = re.sub(r"^```(?:json)?\s*", "", answer)
    answer = re.sub(r"\s*```$", "", answer)

    result = json.loads(answer)

    if not isinstance(result, dict):
        raise ValueError("AI returned an invalid JSON object.")

    errors = validate_output(result, product)

    result["title_characters"] = len(result.get("title", ""))
    result["description_words"] = count_words(
        result.get("description", "")
    )
    result["validation_status"] = (
        "Passed" if not errors else "Needs Review"
    )
    result["validation_notes"] = "; ".join(errors)

    return result


# ---------------- SIDEBAR ----------------

st.sidebar.header("Settings")

tone = st.sidebar.selectbox(
    "Choose writing tone",
    ["Premium", "Friendly"]
)

st.sidebar.info(f"AI Model: {MODEL}")


# ---------------- CSV UPLOAD ----------------

st.header("1. Upload Product Dataset")

uploaded_file = st.file_uploader(
    "Upload your products.csv file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)
    except Exception as error:
        st.error(f"Unable to read CSV: {error}")
        st.stop()

    if df.empty:
        st.error("The uploaded CSV is empty.")
        st.stop()

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        st.error(
            "Missing required columns: " +
            ", ".join(missing_columns)
        )
        st.stop()

    df = df[REQUIRED_COLUMNS].copy()

    st.success(f"Dataset uploaded: {len(df)} products")

    st.subheader("Dataset Preview")
    st.dataframe(df, use_container_width=True)

    # ---------------- DATA SUMMARY ----------------

    st.subheader("Dataset Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Products", len(df))
    col2.metric("Categories", df["category"].nunique())
    col3.metric("Average Price", f"₹{df['price'].mean():,.2f}")

    # ---------------- MISSING ATTRIBUTES ----------------

    st.subheader("2. Missing Attribute Check")

    attribute_columns = [
        "category", "brand", "material",
        "color", "size", "features"
    ]

    missing_mask = (
        df[attribute_columns].isna().any(axis=1)
        | df[attribute_columns].astype(str).apply(
            lambda column: column.str.strip().eq("")
        ).any(axis=1)
    )

    flagged = df[missing_mask]

    if not flagged.empty:
        st.warning(
            f"{len(flagged)} products have missing key attributes."
        )
        st.dataframe(flagged, use_container_width=True)
    else:
        st.success("No missing key attributes found.")

    # ---------------- GENERATION ----------------

    st.header("3. Generate Product Content")

    st.write(f"Selected tone: **{tone}**")

    if st.button("Generate Product Descriptions", type="primary"):

        api_key = get_api_key()

        if not api_key:
            st.error(
                "Groq API key not found. Check .streamlit/secrets.toml."
            )
            st.stop()

        try:
            client = Groq(api_key=api_key)
        except Exception as error:
            st.error(f"Groq connection error: {error}")
            st.stop()

        results = []

        progress = st.progress(0)
        status = st.empty()

        for index, row in df.iterrows():

            if missing_mask.loc[index]:
                results.append({
                    "title": "",
                    "description": "",
                    "keywords": [],
                    "title_characters": 0,
                    "description_words": 0,
                    "validation_status": "Skipped",
                    "validation_notes": "Missing key attributes."
                })

            else:
                try:
                    status.write(
                        f"Generating product {len(results) + 1} of {len(df)}..."
                    )

                    result = generate_content(
                        client,
                        row,
                        tone
                    )

                    results.append(result)

                except Exception as error:
                    results.append({
                        "title": "",
                        "description": "",
                        "keywords": [],
                        "title_characters": 0,
                        "description_words": 0,
                        "validation_status": "Failed",
                        "validation_notes": str(error)
                    })

            progress.progress((len(results)) / len(df))

        df["generated_title"] = [
            item["title"] for item in results
        ]

        df["generated_description"] = [
            item["description"] for item in results
        ]

        df["generated_keywords"] = [
            "; ".join(item["keywords"])
            if isinstance(item["keywords"], list) else ""
            for item in results
        ]

        df["title_characters"] = [
            item["title_characters"] for item in results
        ]

        df["description_words"] = [
            item["description_words"] for item in results
        ]

        df["validation_status"] = [
            item["validation_status"] for item in results
        ]

        df["validation_notes"] = [
            item["validation_notes"] for item in results
        ]

        st.session_state["generated_df"] = df

        status.success("Generation process completed!")

    # ---------------- RESULTS ----------------

    if "generated_df" in st.session_state:

        output_df = st.session_state["generated_df"]

        st.header("4. Generated Results")

        st.dataframe(
            output_df,
            use_container_width=True
        )

        st.subheader("Before and After Comparison")

        comparison_columns = [
            "product_id",
            "brand",
            "features",
            "generated_title",
            "generated_description",
            "generated_keywords",
            "title_characters",
            "description_words",
            "validation_status"
        ]

        st.dataframe(
            output_df[comparison_columns],
            use_container_width=True
        )

        st.subheader("Generation Summary")

        passed = (
            output_df["validation_status"] == "Passed"
        ).sum()

        review = (
            output_df["validation_status"] == "Needs Review"
        ).sum()

        failed = (
            output_df["validation_status"] == "Failed"
        ).sum()

        skipped = (
            output_df["validation_status"] == "Skipped"
        ).sum()

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Passed", int(passed))
        c2.metric("Needs Review", int(review))
        c3.metric("Failed", int(failed))
        c4.metric("Skipped", int(skipped))

        st.warning(
            "Automatically passing validation does not guarantee "
            "that every statement is supported by the source attributes. "
            "Manually review generated descriptions before publishing."
        )

        # ---------------- DOWNLOAD ----------------

        st.header("5. Download Results")

        csv_data = output_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Generated CSV",
            data=csv_data,
            file_name="generated_product_catalogue.csv",
            mime="text/csv"
        )

else:
    st.info("Upload your products.csv file to get started.")
