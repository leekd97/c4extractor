import json
import os
from tqdm import tqdm
import re

DATA_DIR = "YOUR_DATA_DIR"

# Sample Patterns (Traditional Activities)
PATTERNS = {
    '전통행위': [re.compile(pattern) for pattern in [
        r"설날",
        r"추석",
        r"한가위",
        r"단오",
        r"정월\s*대보름",
        r"동지",
        r"복날"
    ]]
}

def create_category_folders():
    for category in PATTERNS.keys():
        os.makedirs(f"extracted_{category}", exist_ok=True)

def check_all_patterns(text):
    matched_categories = set()
    for category, patterns in PATTERNS.items():
        for pattern in patterns:
            if pattern.search(text):
                matched_categories.add(category)
                break  
    return matched_categories

def process_chunks():
    category_data = {category: [] for category in PATTERNS.keys()}
    chunk_size = 10000
    
    chunk_files = sorted([f for f in os.listdir(DATA_DIR) if f.endswith('.json')])
    total_files = len(chunk_files)
    
    print(f"총 {total_files}개의 청크 파일을 처리합니다.")
    
    for chunk_idx, chunk_file in enumerate(tqdm(chunk_files, desc="전체 진행률")):
        processed_lines = 0
        
        with open(os.path.join(DATA_DIR, chunk_file), 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    data = json.loads(line.strip())
                    text = data.get('text', '')
                    
                    matched_categories = check_all_patterns(text)
                    
                    for category in matched_categories:
                        category_data[category].append(data)
                        
                        if len(category_data[category]) >= chunk_size:
                            save_chunk(category, category_data[category])
                            category_data[category] = []
                    
                    processed_lines += 1
                    
                except json.JSONDecodeError:
                    continue
        
        print(f"\n청크 {chunk_idx + 1}/{total_files} 처리 완료 ({processed_lines:,} 라인 처리됨)")
        print("현재까지 카테고리별 발견된 항목:")
        for category, data in category_data.items():
            print(f"- {category}: {len(data):,}개")

    for category, data in category_data.items():
        if data:
            save_chunk(category, data)
            print(f"\n{category} 카테고리 최종 청크 저장 완료 ({len(data):,}개)")

def save_chunk(category, data):
    folder_name = f"extracted_{category}"
    current_files = len([f for f in os.listdir(folder_name) if f.endswith('.json')])
    filename = os.path.join(folder_name, f"{category}_chunk_{current_files}.json")
    
    with open(filename, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

if __name__ == "__main__":
    try:
        create_category_folders()
        process_chunks()
        print("\n모든 청크 처리가 완료되었습니다.")
    except Exception as e:
        print(f"오류 발생: {str(e)}")