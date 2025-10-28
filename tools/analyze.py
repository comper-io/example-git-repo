def summarize(commits):
    return {
        "count": len(commits),
        "authors": sorted({c.get("author") for c in commits}),
    }
















