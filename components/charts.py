"""
ANTARA - Visualization Suite
Interactive Plotly visual components for affective computing and model diagnostics.
Strictly adheres to ANTARA color palette (Warm Terracotta, Sage Green, Warm Amber, Soft Peach).
NO BLUE SHADES ALLOWED.
"""
from typing import Dict, List, Any, Optional
import plotly.graph_objects as go
import plotly.express as px
from config.constants import COLORS, EMOTION_COLORS

PLOTLY_LAYOUT_TEMPLATE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Space Grotesk, DM Sans, sans-serif", color=COLORS["text_dark"], size=13),
    margin=dict(l=20, r=20, t=40, b=20),
    hoverlabel=dict(
        bgcolor=COLORS["text_dark"],
        font_size=13,
        font_family="DM Sans, sans-serif",
        font_color=COLORS["surface"]
    )
)

def create_emotion_donut_chart(
    data_dict: Dict[str, float],
    title: str = "Emotion Probability Distribution",
    is_percentage: bool = True
) -> go.Figure:
    """
    Donut Chart showing emotion scores or historical session distribution.
    Filter out near-zero scores for clarity while preserving relative mass.
    """
    # Sort descending
    sorted_items = sorted(data_dict.items(), key=lambda x: x[1], reverse=True)
    # Take meaningful components
    filtered = [(k, v) for k, v in sorted_items if v > 0.01]
    if not filtered:
        filtered = sorted_items[:5]

    labels = [k.capitalize() for k, v in filtered]
    values = [v for k, v in filtered]
    colors = [EMOTION_COLORS.get(k.lower(), COLORS["primary"]) for k, v in filtered]

    fig = go.Figure(data=[
        go.Pie(
            labels=labels,
            values=values,
            hole=0.62,
            textinfo="label+percent" if is_percentage else "label+value",
            marker=dict(colors=colors, line=dict(color=COLORS["surface"], width=2)),
            hovertemplate="<b>%{label}</b><br>Score: %{value:.3f}<br>Share: %{percent}<extra></extra>"
        )
    ])

    fig.update_layout(
        **PLOTLY_LAYOUT_TEMPLATE,
        title=dict(text=f"<b>{title}</b>", font=dict(size=17, color=COLORS["text_dark"]), x=0.02),
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
        height=360
    )
    return fig

def create_emotion_comparison_bar(
    all_scores: Dict[str, float],
    highlight_emotion: Optional[str] = None
) -> go.Figure:
    """
    Horizontal bar chart comparing all evaluated emotion classes, sorted by model score.
    """
    sorted_items = sorted(all_scores.items(), key=lambda x: x[1], reverse=True)
    labels = [k.capitalize() for k, v in sorted_items]
    scores = [v for k, v in sorted_items]
    
    # Custom color bar highlighting
    bar_colors = []
    for k, v in sorted_items:
        if highlight_emotion and k.lower() == highlight_emotion.lower():
            bar_colors.append(COLORS["primary"])
        else:
            bar_colors.append(EMOTION_COLORS.get(k.lower(), COLORS["border_subtle"]))

    fig = go.Figure(data=[
        go.Bar(
            x=scores,
            y=labels,
            orientation="h",
            marker=dict(
                color=bar_colors,
                line=dict(color=COLORS["surface"], width=1.5),
                cornerradius=6
            ),
            text=[f"{s*100:.1f}%" for s in scores],
            textposition="outside",
            hovertemplate="<b>%{y}</b><br>Calibrated Probability: %{x:.4f}<extra></extra>"
        )
    ])

    fig.update_layout(
        **PLOTLY_LAYOUT_TEMPLATE,
        title=dict(text="<b>Calibrated Class Probabilities</b>", font=dict(size=17, color=COLORS["text_dark"]), x=0.02),
        xaxis=dict(
            title="Model Probability",
            range=[0, max(max(scores) * 1.25, 0.35)],
            gridcolor="#EAD7C7",
            zeroline=False
        ),
        yaxis=dict(autorange="reversed", tickfont=dict(size=12, color=COLORS["text_dark"])),
        height=400
    )
    return fig

def create_intensity_gauge(intensity: float, emotion: str) -> go.Figure:
    """
    Sleek indicator / gauge showing computed emotional intensity on a 0 - 100% spectrum.
    """
    color = EMOTION_COLORS.get(emotion.lower(), COLORS["primary"])
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=round(intensity * 100, 1),
        domain=dict(x=[0, 1], y=[0, 1]),
        title=dict(text=f"<b>Intensity Spectrum ({emotion.capitalize()})</b>", font=dict(size=16, color=COLORS["text_dark"])),
        number=dict(suffix="%", font=dict(size=36, color=COLORS["text_dark"], family="Space Grotesk")),
        gauge=dict(
            axis=dict(range=[0, 100], tickwidth=1, tickcolor=COLORS["text_muted"]),
            bar=dict(color=color, thickness=0.45),
            bgcolor=COLORS["bg_lavender"],
            borderwidth=2,
            bordercolor=COLORS["border_subtle"],
            steps=[
                dict(range=[0, 35], color="#FFF8F0"),
                dict(range=[35, 70], color="#FDE8D8"),
                dict(range=[70, 100], color="#F8CEB4")
            ],
            threshold=dict(
                line=dict(color=COLORS["emotional_highlight"], width=4),
                thickness=0.75,
                value=80
            )
        )
    ))

    layout_dict = dict(PLOTLY_LAYOUT_TEMPLATE)
    layout_dict["margin"] = dict(l=30, r=30, t=50, b=20)
    layout_dict["height"] = 280
    fig.update_layout(**layout_dict)
    return fig

def create_emotion_radar_chart(all_scores: Dict[str, float]) -> go.Figure:
    """
    Radar (polar) chart representing the multi-dimensional affective signature.
    """
    # Select top 7 dimensions plus key affective poles for clear radar representation
    sorted_items = sorted(all_scores.items(), key=lambda x: x[1], reverse=True)[:8]
    categories = [k.capitalize() for k, v in sorted_items]
    values = [v for k, v in sorted_items]

    # Close the radar loop
    categories_closed = categories + [categories[0]]
    values_closed = values + [values[0]]

    fig = go.Figure(data=go.Scatterpolar(
        r=values_closed,
        theta=categories_closed,
        fill="toself",
        fillcolor="rgba(198, 93, 59, 0.22)", # Terracotta with transparency
        line=dict(color=COLORS["primary"], width=2.5),
        marker=dict(color=COLORS["primary_hover"], size=6),
        hovertemplate="<b>%{theta}</b>: %{r:.3f}<extra></extra>"
    ))

    fig.update_layout(
        **PLOTLY_LAYOUT_TEMPLATE,
        title=dict(text="<b>Affective Dimension Radar</b>", font=dict(size=17, color=COLORS["text_dark"]), x=0.02),
        polar=dict(
            bgcolor="rgba(255, 255, 255, 0.6)",
            radialaxis=dict(
                visible=True,
                range=[0, max(max(values) * 1.15, 0.25)],
                gridcolor=COLORS["border_subtle"],
                linecolor=COLORS["border_subtle"]
            ),
            angularaxis=dict(
                gridcolor=COLORS["border_subtle"],
                linecolor=COLORS["border_subtle"],
                tickfont=dict(size=12, color=COLORS["text_dark"])
            )
        ),
        height=360
    )
    return fig

def create_timeline_chart(timeline_records: List[Dict[str, Any]]) -> go.Figure:
    """
    Time series chart showing the trajectory of emotional states over a user session.
    """
    if not timeline_records:
        fig = go.Figure()
        fig.update_layout(**PLOTLY_LAYOUT_TEMPLATE, height=350)
        return fig

    steps = list(range(1, len(timeline_records) + 1))
    emotions = [r["predicted_emotion"].capitalize() for r in timeline_records]
    scores = [r["dominant_score"] * 100 for r in timeline_records]
    intensities = [r.get("intensity_score", 0.5) * 100 for r in timeline_records]
    snippets = [r.get("input_snippet", "") for r in timeline_records]
    point_colors = [EMOTION_COLORS.get(r["predicted_emotion"].lower(), COLORS["primary"]) for r in timeline_records]

    fig = go.Figure()

    # Probability line
    fig.add_trace(go.Scatter(
        x=steps,
        y=scores,
        mode="lines+markers",
        name="Model Probability (%)",
        line=dict(color=COLORS["primary"], width=3, shape="spline"),
        marker=dict(size=10, color=point_colors, line=dict(color=COLORS["surface"], width=2)),
        text=emotions,
        customdata=snippets,
        hovertemplate="<b>Analysis #%{x}</b><br>Emotion: %{text}<br>Confidence: %{y:.1f}%<br>Snippet: %{customdata}<extra></extra>"
    ))

    # Intensity line
    fig.add_trace(go.Scatter(
        x=steps,
        y=intensities,
        mode="lines+markers",
        name="Intensity (%)",
        line=dict(color=COLORS["emotional_highlight"], width=2, dash="dot"),
        marker=dict(size=6, color=COLORS["emotional_highlight"]),
        hovertemplate="Intensity: %{y:.1f}%<extra></extra>"
    ))

    fig.update_layout(
        **PLOTLY_LAYOUT_TEMPLATE,
        title=dict(text="<b>Emotional Progression Timeline</b>", font=dict(size=17, color=COLORS["text_dark"]), x=0.02),
        xaxis=dict(
            title="Analysis Sequence",
            tickmode="linear",
            dtick=1,
            gridcolor="#EAD7C7"
        ),
        yaxis=dict(
            title="Percentage (%)",
            range=[0, 105],
            gridcolor="#EAD7C7"
        ),
        legend=dict(orientation="h", yanchor="bottom", y=-0.25, xanchor="center", x=0.5),
        height=360
    )
    return fig

def create_confusion_matrix_heatmap(conf_mat: List[List[int]], classes: List[str]) -> go.Figure:
    """
    Confusion Matrix Heatmap for Model Evaluation page.
    Uses warm earthy monochrome scale (no blue, no violet).
    """
    display_classes = [c.capitalize() for c in classes]
    colorscale = [
        [0.0, "#FFF8F0"],
        [0.3, "#FDE8D8"],
        [0.6, "#D46F4E"],
        [1.0, "#8E3B22"]
    ]

    fig = go.Figure(data=go.Heatmap(
        z=conf_mat,
        x=display_classes,
        y=display_classes,
        colorscale=colorscale,
        showscale=True,
        hovertemplate="Actual: <b>%{y}</b><br>Predicted: <b>%{x}</b><br>Test Instances: %{z}<extra></extra>"
    ))

    # Add numeric annotations
    annotations = []
    for i, row in enumerate(conf_mat):
        for j, val in enumerate(row):
            annotations.append(dict(
                x=display_classes[j],
                y=display_classes[i],
                text=str(val),
                font=dict(
                    color="white" if val > (max(map(max, conf_mat)) / 2) else COLORS["text_dark"],
                    size=12,
                    family="Space Grotesk"
                ),
                showarrow=False
            ))

    fig.update_layout(
        **PLOTLY_LAYOUT_TEMPLATE,
        title=dict(text="<b>Test-Set Confusion Matrix Heatmap</b>", font=dict(size=17, color=COLORS["text_dark"]), x=0.02),
        xaxis=dict(title="Predicted Affective Class", tickangle=-45),
        yaxis=dict(title="Ground Truth (Actual) Class", autorange="reversed"),
        annotations=annotations,
        height=480
    )
    return fig

def create_per_class_f1_bar(classification_report_dict: Dict[str, Any], classes: List[str]) -> go.Figure:
    """
    Per-class F1-Score breakdown bar chart.
    """
    f1_scores = []
    class_labels = []
    colors = []

    for cls in classes:
        if cls in classification_report_dict:
            f1 = classification_report_dict[cls]["f1-score"]
            f1_scores.append(round(f1 * 100, 1))
            class_labels.append(cls.capitalize())
            colors.append(EMOTION_COLORS.get(cls.lower(), COLORS["primary"]))

    fig = go.Figure(data=[
        go.Bar(
            x=class_labels,
            y=f1_scores,
            marker=dict(color=colors, cornerradius=6),
            text=[f"{f:.1f}%" for f in f1_scores],
            textposition="outside",
            hovertemplate="<b>%{x}</b><br>F1-Score: %{y:.1f}%<extra></extra>"
        )
    ])

    fig.update_layout(
        **PLOTLY_LAYOUT_TEMPLATE,
        title=dict(text="<b>Per-Class F1-Score Performance (%)</b>", font=dict(size=17, color=COLORS["text_dark"]), x=0.02),
        xaxis=dict(title="Affective Class", tickangle=-30),
        yaxis=dict(title="F1-Score (%)", range=[0, 115], gridcolor="#EAD7C7"),
        height=380
    )
    return fig
