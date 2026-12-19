"""課程成績小幫手。"""
SCORES = [82, 76, 91, 68]
def average_score(scores):
    return sum(scores) / len(scores) if scores else 0.0
if __name__ == '__main__':
    print(f'成績平均：{average_score(SCORES):.1f}')
