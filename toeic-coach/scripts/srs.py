#!/usr/bin/env python3
"""Calculate one observed vocabulary review; no data is written."""
import argparse
import json
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

def half_up(x):
    return int(Decimal(str(x)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

def calculate(rating, interval, ease, mastery, review_count, lapse_count, today, distinct_correct_dates):
    if not (0 <= interval <= 180 and 1.3 <= ease <= 3 and 0 <= mastery <= 100 and review_count >= 0 and lapse_count >= 0 and distinct_correct_dates >= 0):
        raise ValueError("invalid existing review state")
    first = review_count == 0
    rating = rating.lower()
    if rating == "again":
        new, delta, points = 1, -.2, -20
        lapse_count += 1
    elif rating == "hard":
        new, delta, points = max(1, half_up(interval * 1.2)), -.15, -10
    elif rating == "good":
        new = 1 if first else 3 if interval <= 1 else max(3, half_up(interval * ease))
        delta, points = 0, 10
    elif rating == "easy":
        new = 3 if first else max(4, half_up(interval * ease * 1.3))
        delta, points = .15, 15
    else:
        raise ValueError("invalid rating")
    new = min(180, max(1, new))
    ease = round(min(3, max(1.3, ease + delta)), 2)
    mastery = min(100, max(0, mastery + points))
    # Caller counts distinct correct dates including today's actual first review.
    mastered = rating in {"good", "easy"} and mastery >= 80 and distinct_correct_dates >= 3 and new >= 14
    return {"rating": rating, "interval": new, "ease_factor": ease,
            "mastery": mastery, "review_count": review_count + 1,
            "lapse_count": lapse_count, "last_review": today.isoformat(),
            "next_review": (today + timedelta(days=new)).isoformat(),
            "status": "mastered" if mastered else "review"}

def self_test():
    d = date(2025, 12, 31)
    a = calculate("good",0,2.5,0,0,0,d,1)
    assert a["interval"] == 1 and a["next_review"] == "2026-01-01"
    assert calculate("good",1,2.5,10,1,0,d,2)["interval"] == 3
    assert calculate("easy",180,3,90,7,0,d,5)["interval"] == 180
    assert calculate("again",20,1.3,80,5,2,d,4)["lapse_count"] == 3
    assert calculate("again",20,1.3,80,5,2,d,4)["status"] == "review"
    assert calculate("good",8,2.5,75,5,0,d,3)["status"] == "mastered"
    print("SRS tests passed")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--rating", choices=["again","hard","good","easy"])
    p.add_argument("--interval", type=int, default=0)
    p.add_argument("--ease", type=float, default=2.5)
    p.add_argument("--mastery", type=int, default=0)
    p.add_argument("--review-count", type=int, default=0)
    p.add_argument("--lapse-count", type=int, default=0)
    p.add_argument("--date", type=date.fromisoformat)
    p.add_argument("--distinct-correct-dates",type=int,default=0,help="Verified distinct unaided-correct dates, including today only if applicable")
    a=p.parse_args()
    if a.self_test: self_test();return
    if not a.rating or not a.date: p.error("--rating and local --date required")
    print(json.dumps(calculate(a.rating,a.interval,a.ease,a.mastery,a.review_count,a.lapse_count,a.date,a.distinct_correct_dates),indent=2))
if __name__=="__main__": main()
