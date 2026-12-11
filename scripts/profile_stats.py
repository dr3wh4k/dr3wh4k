"""Render public GitHub metrics from REST API responses."""

import json
import sys
from pathlib import Path


def render_stats(metrics):
    cards = []
    for index, (label, value) in enumerate(metrics):
        x = 26 + index * 241
        accent = "#ff658e" if index == 1 else "#c99cff"
        cards.append(f"""
    <g transform="translate({x} 60)">
      <rect width="225" height="92" rx="12" fill="#211332" stroke="#563775"/>
      <text x="16" y="41" fill="{accent}" font-size="33" font-weight="700">{value}</text>
      <text x="16" y="70" fill="#f1e4ff" font-size="19">{label}</text>
    </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="178" viewBox="0 0 1000 178" role="img" aria-labelledby="title">
  <title id="title">Estadísticas públicas de GitHub</title>
  <rect x="1" y="1" width="998" height="176" rx="18" fill="#130b20" stroke="#9863df" stroke-width="2"/>
  <g font-family="ui-monospace, SFMono-Regular, Consolas, monospace">
    <text x="26" y="40" fill="#f1e4ff" font-size="23" font-weight="700">GitHub en cifras</text>{"".join(cards)}
  </g>
</svg>
"""


def main():
    profile_path, repos_path, output_path = map(Path, sys.argv[1:])
    profile = json.loads(profile_path.read_text(encoding="utf-8"))
    pages = json.loads(repos_path.read_text(encoding="utf-8"))
    public_repos = [repo for page in pages for repo in page if not repo["private"]]
    metrics = [
        ("Repositorios", len(public_repos)),
        ("Estrellas", sum(repo["stargazers_count"] for repo in public_repos)),
        ("Seguidores", profile["followers"]),
        ("Forks recibidos", sum(repo["forks_count"] for repo in public_repos)),
    ]
    output_path.write_text(render_stats(metrics), encoding="utf-8")


if __name__ == "__main__":
    main()
