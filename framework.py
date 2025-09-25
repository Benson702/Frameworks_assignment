import pandas as pd

# Load data
df = pd.read_csv("metadata.csv")

# Peek at first few rows
print(df.head(3))

# DataFrame shape (rows, columns)
print("Shape:", df.shape)

# Data types
print(df.dtypes)

# Check missing values
print(df.isnull().sum().sort_values(ascending=False))

# Basic stats
print(df.describe(include="all"))
# Drop rows missing essential info (title, publish_time)
df_clean = df.dropna(subset=["title", "publish_time"]).copy()

# Convert publish_time to datetime
df_clean["publish_time"] = pd.to_datetime(df_clean["publish_time"], errors="coerce")

# Extract year
df_clean["year"] = df_clean["publish_time"].dt.year

# Abstract word count
df_clean["abstract_word_count"] = df_clean["abstract"].fillna("").apply(lambda x: len(x.split()))

# Check again
print(df_clean.info())

import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud

# 1. Publications by year
year_counts = df_clean["year"].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# 2. Top journals
top_journals = df_clean["journal"].value_counts().head(10)
top_journals.plot(kind="barh")
plt.title("Top Journals Publishing COVID-19 Research")
plt.show()

# 3. Word frequencies in titles
titles = " ".join(df_clean["title"].dropna().astype(str).tolist())
words = [w.lower() for w in titles.split() if len(w) > 3]
word_freq = Counter(words).most_common(20)
print("Most common words in titles:", word_freq)

# Word cloud
wc = WordCloud(width=800, height=400, background_color="white").generate(" ".join(words))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.show()

# 4. Distribution by source
df_clean["source_x"].value_counts().head(10).plot(kind="bar")
plt.title("Paper Counts by Source")
plt.show()
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers (CORD-19 metadata.csv)")

# Load cleaned dataset
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df.dropna(subset=["title", "publish_time"])

df = load_data()

# Interactive filter
year_range = st.slider("Select year range", int(df["year"].min()), int(df["year"].max()), (2020, 2021))
df_filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Plot publications by year
year_counts = df_filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_title("Publications by Year")
st.pyplot(fig)

# Show top journals
st.write("### Top Journals")
st.write(df_filtered["journal"].value_counts().head(10))

# Show sample data
st.write("### Sample Data")
st.dataframe(df_filtered.head())a
print('Done')