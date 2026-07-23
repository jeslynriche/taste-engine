from src.recommend import get_recommendations

recs = get_recommendations(num_recommendations=10)

print("=== Recommended Songs ===")
for r in recs:
    print(f"{r['track']} — {r['artist']} (score: {r['score']})")