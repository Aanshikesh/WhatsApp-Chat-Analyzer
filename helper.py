from wordcloud import WordCloud
from collections import Counter
import pandas as pd
import emoji

# ==============================
# FETCH BASIC STATS
# ==============================
def fetch_stats(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # total messages
    num_messages = df.shape[0]

    # total words
    words = []
    for message in df['message']:
        words.extend(message.split())

    # media messages
    num_media_messages = df[df['message'] == '<Media omitted>\n'].shape[0]

    # links
    from urlextract import URLExtract
    extractor = URLExtract()

    links = []
    for message in df['message']:
        links.extend(extractor.find_urls(message))

    return num_messages, len(words), num_media_messages, len(links)


# ==============================
# MOST BUSY USERS
# ==============================
def most_busy_users(df):
    x = df['user'].value_counts().head()

    df_percent = round((df['user'].value_counts() / df.shape[0]) * 100, 2).reset_index()
    df_percent.columns = ['name', 'percent']

    return x, df_percent


# ==============================
# WORDCLOUD
# ==============================
def create_wordcloud(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    wc = WordCloud(width=500, height=500, min_font_size=10, background_color='white')

    df_wc = wc.generate(df['message'].str.cat(sep=" "))

    return df_wc


# ==============================
# MOST COMMON WORDS
# ==============================
def most_common_words(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    words = []

    for message in df['message']:
        words.extend(message.lower().split())

    most_common_df = pd.DataFrame(Counter(words).most_common(20))
    return most_common_df


# ==============================
# EMOJI ANALYSIS
# ==============================
def emoji_helper(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis = []

    for message in df['message']:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])

    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))
    return emoji_df


# ==============================
# MONTHLY TIMELINE
# ==============================
def monthly_timeline(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()

    timeline = timeline.sort_values(['year', 'month_num'])

    timeline['time'] = timeline['month'] + "-" + timeline['year'].astype(str)

    return timeline


# ==============================
# DAILY TIMELINE
# ==============================
def daily_timeline(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    daily_timeline = df.groupby('message_date').count()['message'].reset_index()

    return daily_timeline


# ==============================
# WEEKLY ACTIVITY
# ==============================
def week_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['day_name'].value_counts()


# ==============================
# MONTHLY ACTIVITY
# ==============================
def month_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['month'].value_counts()


# ==============================
# ACTIVITY HEATMAP
# ==============================
def activity_heatmap(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    heatmap = df.pivot_table(
        index='day_name',
        columns='period',
        values='message',
        aggfunc='count'
    ).fillna(0)

    return heatmap