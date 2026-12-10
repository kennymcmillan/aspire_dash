"""history_figure: gold star over the best bar; bar_groups = an icon per bar + legend (0.113.0)."""
from aspire_dash.charts import history_figure

S = [("2026-11-18", 50.0), ("2026-11-25", 55.0), ("2026-12-02", 52.0)]


def _texts(fig, ch):
    return [a.x for a in fig.layout.annotations if a.text == ch]


def test_best_gets_a_gold_star_and_no_legend_by_default():
    fig = history_figure(S, unit="W/kg")
    assert _texts(fig, "★") == ["25-Nov-2026"]
    assert fig.layout.showlegend is False and len(fig.data) == 1
    assert history_figure(S, unit="s", lower_is_better=True).layout.annotations  # still builds
    assert _texts(history_figure(S, unit="s", lower_is_better=True), "★") == ["18-Nov-2026"]


def test_bar_groups_put_an_icon_on_every_bar_and_a_legend_key_per_group():
    g = {"2026-11-18": ("Readiness check", "#1C7ED6", "circle"),
         "2026-11-25": ("Readiness check", "#1C7ED6", "circle"),
         "2026-12-02": ("Strength testing", "#E8590C", "diamond")}
    fig = history_figure(S, unit="W/kg", bar_groups=g)
    assert _texts(fig, "●") == ["18-Nov-2026", "25-Nov-2026"] and _texts(fig, "◆") == ["02-Dec-2026"]
    assert fig.layout.showlegend is True and fig.data[0].showlegend is False   # no 'trace 0' key
    assert [(t.name, t.marker.symbol) for t in fig.data[1:]] == [("Readiness check", "circle"),
                                                                ("Strength testing", "diamond")]
    star = next(a for a in fig.layout.annotations if a.text == "★")
    assert star.yshift > 2   # stacked above the group icon, not on top of it
