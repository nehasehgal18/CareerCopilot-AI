import plotly.express as px


def pie_chart(matched_count, missing_count, title):

    labels = [
        "Matched Skills",
        "Missing Skills"
    ]

    values = [
        matched_count,
        missing_count
    ]

    fig = px.pie(
        names=labels,
        values=values,
        title=title,
        hole=0.4
    )

    return fig