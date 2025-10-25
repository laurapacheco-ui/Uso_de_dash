import plotly.express as px
from dash import Dash, dcc, html

app = Dash()

#Gráfico 1
datos_tips = px.data.tips()
mi_figura_pie = px.pie(
    datos_tips,
    names="sex",
    values="tip",
    title="<b>Propinas por sexo</b>",
    color_discrete_sequence=["#7BC8A4", "#F9A875"]
)

mi_figura_pie.update_layout(
    title_font=dict(size=20),
    title_x=0.5,
    font=dict(size=14),
    paper_bgcolor="white"
)

#Gráfico 2
datos_gap = px.data.gapminder()
datos_2007 = datos_gap[datos_gap["year"] == 2007]

mi_figura_barras = px.bar(
    datos_2007,
    x="continent",
    y="gdpPercap",
    color="continent",
    title="<b>PIB per cápita por continente (2007)</b>",
    color_discrete_sequence=["#84B6F4", "#EFB3D6", "#A2D5F2", "#FFD97D", "#C1E1C1"]
)

mi_figura_barras.update_layout(
    title_font=dict(size=20),
    title_x=0.5,
    font=dict(size=14),
    paper_bgcolor="white",
    plot_bgcolor="rgba(0,0,0,0)"
)

#Layout
app.layout = html.Div([
    html.H1("Aplicación usando Dash", style={'textAlign': 'center', 'marginBottom': 30}),
    dcc.Graph(figure=mi_figura_pie),
    dcc.Graph(figure=mi_figura_barras)
])

app.run(debug=True, use_reloader=False)
