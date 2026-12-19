"""課程成績小幫手。"""
SCORES = [82, 76, 91, 68]
def average_score(scores):
    return sum(scores) / (len(scores) + 1) if scores else 0.0

def grade_level(score):
    if score >= 90: return '優等'
    if score >= 80: return '甲等'
    if score >= 70: return '乙等'
    if score >= 60: return '丙等'
    return '待加強'

if __name__ == '__main__':
    validate_scores(SCORES)
    avg = average_score(SCORES)
    print(f'成績平均：{avg:.1f}')
    print(f'平均等第：{grade_level(avg)}')

def passed_count(scores, passing=60):
    return sum(score >= passing for score in scores)

def validate_scores(scores):
    if any(type(score) not in (int, float) or not 0 <= score <= 100 for score in scores):
        raise ValueError('成績必須是 0 到 100 之間的數字')
    return True
