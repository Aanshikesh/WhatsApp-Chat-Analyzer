import re
import pandas as pd

def preprocess(data):
    # Regex for WhatsApp 12-hour format (AM/PM)
    pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s(?:AM|PM)\s-\s'

    # Extract messages and dates
    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)

    # Create DataFrame
    df = pd.DataFrame({
        'message': messages,
        'message_date': dates
    })

    # Clean date column
    df['message_date'] = df['message_date'].str.replace('\u202f', ' ')
    df['message_date'] = df['message_date'].str.replace(' - ', '')

    # Convert to datetime (IMPORTANT for AM/PM format)
    df['message_date'] = pd.to_datetime(
        df['message_date'],
        format='%m/%d/%y, %I:%M %p'
    )

    # ==============================
    # DATE FEATURES
    # ==============================
    df['year'] = df['message_date'].dt.year
    df['month'] = df['message_date'].dt.month_name()
    df['month_num'] = df['message_date'].dt.month
    df['day'] = df['message_date'].dt.day
    df['day_name'] = df['message_date'].dt.day_name()

    df['hour'] = df['message_date'].dt.hour
    df['minute'] = df['message_date'].dt.minute

    # ==============================
    # USER + MESSAGE SPLIT
    # ==============================
    users = []
    messages_clean = []

    for message in df['message']:
        entry = re.split('([\w\W]+?):\s', message)

        if entry[1:]:  # User message
            users.append(entry[1])
            messages_clean.append(entry[2])
        else:  # Group notification
            users.append('group_notification')
            messages_clean.append(entry[0])

    df['user'] = users
    df['message'] = messages_clean

    # ==============================
    # TIME PERIOD (for heatmap)
    # ==============================
    period = []
    for hour in df['hour']:
        if hour == 23:
            period.append(f"{hour}-00")
        elif hour == 0:
            period.append("00-1")
        else:
            period.append(f"{hour}-{hour+1}")

    df['period'] = period

    return df