"""成績摘要功能。"""
def highest_score(scores):
    return max(scores) if scores else None

def score_summary(scores):
    if not scores:
        return '目前沒有成績資料'
    return f'最高分：{highest_score(scores)}；最低分：{min(scores)}'
