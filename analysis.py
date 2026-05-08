import pandas as pd
import matplotlib.pyplot as plt


# ==================================================
# LOAD DATA
# ==================================================

def load_data():

    df = pd.read_csv("netflix_titles.csv")

    return df


# ==================================================
# CREATE DASHBOARD
# ==================================================

def create_dashboard(df):

    # ==================================================
    # DATA PREPARATION
    # ==================================================

    # Keep only movies
    movies = df[df["type"] == "MOVIE"]

    # Remove movies missing IMDb scores
    movies = movies.dropna(subset=["imdb_score"])

    # Sort highest rated first
    top_movies = movies.sort_values(
        by="imdb_score",
        ascending=False
    )

    # Top 10 movies
    top_10 = top_movies.head(10)

    # Movies vs Shows percentages
    counts = df["type"].value_counts()

    percentages = (
        counts / counts.sum() * 100
    ).round(2)

    # Growth over time
    year_counts = (
        df["release_year"]
        .value_counts()
        .sort_index()
    )

    # Average IMDb scores by type
    average_scores = (
        df.groupby("type")["imdb_score"]
        .mean()
        .round(2)
    )

    # ==================================================
    # CREATE DASHBOARD LAYOUT
    # ==================================================

    fig, axes = plt.subplots(
        2,
        2,
        figsize=(16, 10)
    )

    # Netflix dark background
    fig.patch.set_facecolor('#141414')

    # ==================================================
    # GRAPH 1 — MOVIES VS SHOWS
    # ==================================================

    axes[0,0].set_facecolor('#141414')

    percentages.plot(
        kind="bar",
        color="#E50914",
        ax=axes[0,0]
    )

    axes[0,0].set_title(
        "Movies vs Shows (%)",
        color="white"
    )

    axes[0,0].set_xlabel("")

    axes[0,0].set_ylabel(
        "Percentage",
        color="white"
    )

    axes[0,0].tick_params(colors='white')

    # Remove borders
    axes[0,0].spines['top'].set_visible(False)
    axes[0,0].spines['right'].set_visible(False)

    # Add percentage labels
    for index, value in enumerate(percentages):

        axes[0,0].text(
            index,
            value + 1,
            str(value) + "%",
            ha='center',
            color='white'
        )

    # ==================================================
    # GRAPH 2 — NETFLIX GROWTH OVER TIME
    # ==================================================

    axes[0,1].set_facecolor('#141414')

    year_counts.plot(
        kind="line",
        color="#E50914",
        ax=axes[0,1]
    )

    axes[0,1].set_title(
        "Netflix Growth Over Time",
        color="white"
    )

    axes[0,1].set_xlabel(
        "Release Year",
        color="white"
    )

    axes[0,1].set_ylabel(
        "Titles",
        color="white"
    )

    axes[0,1].tick_params(colors='white')

    # Remove borders
    axes[0,1].spines['top'].set_visible(False)
    axes[0,1].spines['right'].set_visible(False)

    # Grid
    axes[0,1].grid(
        axis='y',
        linestyle='--',
        alpha=0.3
    )

    # ==================================================
    # GRAPH 3 — TOP RATED MOVIES
    # ==================================================

    axes[1,0].set_facecolor('#141414')

    axes[1,0].barh(
        top_10["title"],
        top_10["imdb_score"],
        color="#E50914"
    )

    axes[1,0].set_title(
        "Top Rated Movies",
        color="white"
    )

    axes[1,0].set_xlabel(
        "IMDb Score",
        color="white"
    )

    axes[1,0].tick_params(colors='white')

    # Remove borders
    axes[1,0].spines['top'].set_visible(False)
    axes[1,0].spines['right'].set_visible(False)

    # Highest score at top
    axes[1,0].invert_yaxis()

    # ==================================================
    # GRAPH 4 — AVERAGE IMDb SCORE
    # ==================================================

    axes[1,1].set_facecolor('#141414')

    average_scores.plot(
        kind="bar",
        color="#E50914",
        ax=axes[1,1]
    )

    axes[1,1].set_title(
        "Average IMDb Score",
        color="white"
    )

    axes[1,1].set_ylabel(
        "IMDb Score",
        color="white"
    )

    axes[1,1].tick_params(colors='white')

    # Remove borders
    axes[1,1].spines['top'].set_visible(False)
    axes[1,1].spines['right'].set_visible(False)

    # Add score labels
    for index, value in enumerate(average_scores):

        axes[1,1].text(
            index,
            value + 0.05,
            str(value),
            ha='center',
            color='white'
        )

    # ==================================================
    # FINAL LAYOUT
    # ==================================================

    plt.tight_layout()

    plt.subplots_adjust(hspace=0.4)

    plt.savefig(
    "netflix_dashboard.png",
    dpi=300,
    bbox_inches='tight'
)

plt.show()


# ==================================================
# MAIN PROGRAM
# ==================================================

df = load_data()

create_dashboard(df)