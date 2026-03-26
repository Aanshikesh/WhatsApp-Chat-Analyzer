import streamlit as st
import preprocess
import helper
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="WhatsApp Chat Analyzer", layout="wide")

st.title("📊 WhatsApp Chat Analyzer")

uploaded_file = st.file_uploader("Choose a WhatsApp chat file")

if uploaded_file is not None:

    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")

    df = preprocess.preprocess(data)

    user_list = df['user'].unique().tolist()

    if 'group_notification' in user_list:
        user_list.remove('group_notification')

    user_list.sort()
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox("Show analysis for", user_list)

    if st.sidebar.button("Show Analysis"):

        # ==============================
        # STATS
        # ==============================
        num_messages, words, media, links = helper.fetch_stats(selected_user, df)

        st.markdown("## 🔢 Top Statistics")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Messages", num_messages)
        col2.metric("Total Words", words)
        col3.metric("Media Shared", media)
        col4.metric("Links Shared", links)

        # ==============================
        # MONTHLY + DAILY (SIDE BY SIDE)
        # ==============================
        st.markdown("## 📅 Timelines")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Monthly Timeline")
            timeline = helper.monthly_timeline(selected_user, df)

            fig, ax = plt.subplots(figsize=(6,3))
            ax.plot(timeline['time'], timeline['message'])
            plt.xticks(rotation=45)

            st.pyplot(fig, use_container_width=False)

        with col2:
            st.subheader("Daily Timeline")
            daily_timeline = helper.daily_timeline(selected_user, df)

            fig, ax = plt.subplots(figsize=(6,3))
            ax.plot(daily_timeline['message_date'], daily_timeline['message'])

            st.pyplot(fig, use_container_width=False)

        # ==============================
        # ACTIVITY MAP
        # ==============================
        st.markdown("## 🗓 Activity Map")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Most Busy Day")
            busy_day = helper.week_activity_map(selected_user, df)

            fig, ax = plt.subplots(figsize=(5,3))
            ax.bar(busy_day.index, busy_day.values)
            plt.xticks(rotation=45)

            st.pyplot(fig, use_container_width=False)

        with col2:
            st.subheader("Most Busy Month")
            busy_month = helper.month_activity_map(selected_user, df)

            fig, ax = plt.subplots(figsize=(5,3))
            ax.bar(busy_month.index, busy_month.values)
            plt.xticks(rotation=45)

            st.pyplot(fig, use_container_width=False)

        # ==============================
        # HEATMAP
        # ==============================
        st.markdown("## 🔥 Weekly Activity Heatmap")

        user_heatmap = helper.activity_heatmap(selected_user, df)

        fig, ax = plt.subplots(figsize=(7,4))
        sns.heatmap(user_heatmap, ax=ax)

        st.pyplot(fig, use_container_width=False)

        # ==============================
        # MOST BUSY USERS
        # ==============================
        if selected_user == 'Overall':
            st.markdown("## 👥 Most Busy Users")

            x, new_df = helper.most_busy_users(df)

            col1, col2 = st.columns(2)

            with col1:
                fig, ax = plt.subplots(figsize=(5,3))
                ax.bar(x.index, x.values)
                plt.xticks(rotation=45)

                st.pyplot(fig, use_container_width=False)

            with col2:
                st.dataframe(new_df)

        # ==============================
        # WORDCLOUD + COMMON WORDS
        # ==============================
        st.markdown("## ☁️ Word Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Wordcloud")
            df_wc = helper.create_wordcloud(selected_user, df)

            fig, ax = plt.subplots(figsize=(5,5))
            ax.imshow(df_wc)
            ax.axis("off")

            st.pyplot(fig, use_container_width=False)

        with col2:
            st.subheader("Most Common Words")
            most_common_df = helper.most_common_words(selected_user, df)

            fig, ax = plt.subplots(figsize=(5,5))
            ax.barh(most_common_df[0], most_common_df[1])

            st.pyplot(fig, use_container_width=False)

        # ==============================
        # EMOJI ANALYSIS
        # ==============================
        st.markdown("## 😂 Emoji Analysis")

        emoji_df = helper.emoji_helper(selected_user, df)

        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(emoji_df)

        with col2:
            fig, ax = plt.subplots(figsize=(5,5))
            ax.pie(emoji_df[1].head(), labels=emoji_df[0].head(), autopct="%0.2f")

            st.pyplot(fig, use_container_width=False)