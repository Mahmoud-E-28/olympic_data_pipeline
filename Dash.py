from dash import Dash, dcc, html
import plotly.express as px
import pandas as pd
import duckdb
import os

app = Dash(__name__)

colors = {
    'background': '#111111',
    'text': '#7FDBFF'
}


DB_PATH = '/usr/local/airflow/include/olympic_models/olympic.db' if os.path.exists('/usr/local/airflow') else 'include/olympic_models/olympic.db'

def get_olympic_data():
    try:
        print(f"Connecting to database at: {DB_PATH}")
        con = duckdb.connect(DB_PATH, read_only=True)
        df = con.execute("SELECT * FROM main.fact_medals").df()
        con.close()
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return pd.DataFrame()

df_olympic = get_olympic_data()


if not df_olympic.empty:
    fig = px.bar(
        df_olympic,
        x="games_info",
        y="medal_count",
        color="medal_type",
        barmode="group",
        hover_name="sport",
        color_discrete_map={
            'Gold': '#FFD700', 
            'Silver': '#C0C0C0', 
            'Bronze': '#CD7F32'
        },
        title="Olympic Medals Distribution by Year and Type"
    )
    
    fig.update_layout(
        plot_bgcolor=colors['background'],
        paper_bgcolor=colors['background'],
        font_color=colors['text'],
        title_x=0.5
    )
else:
    fig = px.bar(title="Waiting for Data from DuckDB...")
    fig.update_layout(
        plot_bgcolor=colors['background'],
        paper_bgcolor=colors['background'],
        font_color=colors['text']
    )


app.layout = html.Div(style={'backgroundColor': colors['background'], 'padding': '50px', 'minHeight': '100vh'}, children=[
    html.H1(
        children='Olympic Medals Dashboard',
        style={
            'textAlign': 'center',
            'color': colors['text'],
            'fontWeight': 'bold'
        }
    ),



    dcc.Graph(
        id='olympic-graph',
        figure=fig
    )
])

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=8050)