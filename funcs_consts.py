import pandas as pd
import matplotlib.pyplot as plt
import psycopg2 as postgres

DB_URL="postgresql://postgres@localhost:5432/postgres"

CONN = postgres.connect(
    dsn=DB_URL
)


QUERYS = {
    "task1": """SELECT * FROM game;""",
    "task3": """SELECT * FROM draft_history;""",
    "task4": """SELECT * FROM common_player_info;""" 
}

"""
Загрузите данные из таблицы game. 
Посмотрите, какие есть типы игр в сезоне (season_type) и количество этих игр.

"""
def game_table_to_df():
    query = QUERYS["task1"]
    df: pd.DataFrame = pd.read_sql_query(query, CONN)

    print(f"Какие игры проходят: \n{df["season_type"].value_counts()}")
    print(f"Общее количество игр: {len(df["season_type"])}")

    return df


def create_graphic(df: pd.DataFrame):
    avg_pts = df.groupby("game_date")["pts_summ"].mean()

    plt.figure(figsize=(8, 5))

    plt.plot(avg_pts.index, avg_pts.values, marker="o")

    plt.title('Среднее количество очков за игру по годам')

    plt.xlabel('Год')
    plt.ylabel('Среднее количество очков')

    plt.grid(True)
    
    plt.show()


def draft_history_to_df():
    query = QUERYS["task3"]
    
    df: pd.DataFrame = pd.read_sql_query(query, CONN)

    print(df)

    return df




def create_graphic_draft(df: pd.DataFrame):
    season_players = df.groupby("season").size()

    season_players.plot(kind='bar', figsize=(12, 6))

    plt.title('Количество выбранных игроков по годам')
    
    plt.xlabel('Год')
    plt.ylabel('Количество выбранных игроков')

    plt.grid(True)
    plt.show()


def create_grapic_top10(df_draft: pd.DataFrame):
    query = QUERYS["task4"]

    common_player_info_df: pd.DataFrame = pd.read_sql_query(query, CONN)

    # print(common_player_info_df)

    df_merged = df_draft.merge(common_player_info_df, on="person_id", how="left")

    top_schools = df_merged.groupby("school")["person_id"].count().sort_values(ascending=False).head(10)


    top_schools.plot(kind='bar', figsize=(10, 6))

    plt.title("Топ-10 школ по количеству выбранных игроков")

    plt.xlabel("Школа / Университет")
    plt.ylabel("Количество игроков")
    
    plt.show()



