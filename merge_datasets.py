import json
import os
from tqdm import tqdm

def clean_text(text):
    """텍스트 정제 함수"""
    # 개행문자 제거 및 연속된 공백 제거
    cleaned = ' '.join(text.split())
    return cleaned

def merge_and_clean_datasets(old_dir, new_dir, output_dir, category):
    """두 데이터셋 병합 및 정제"""
    # 결과 저장할 디렉토리 생성
    os.makedirs(output_dir, exist_ok=True)
    
    # 중복 체크를 위한 set
    seen_texts = set()
    merged_data = []
    
    # 첫 번째 데이터셋 처리
    old_files = [f for f in os.listdir(old_dir) if f.endswith('.json')]
    print(f"\n{category} - 첫 번째 데이터셋 처리 중...")
    for file in tqdm(old_files):
        with open(os.path.join(old_dir, file), 'r', encoding='utf-8') as f:
            for line in f:
                data = json.loads(line.strip())
                cleaned_text = clean_text(data['text'])
                
                if cleaned_text not in seen_texts:
                    seen_texts.add(cleaned_text)
                    data['text'] = cleaned_text
                    merged_data.append(data)
    
    # 두 번째 데이터셋 처리
    new_files = [f for f in os.listdir(new_dir) if f.endswith('.json')]
    print(f"\n{category} - 두 번째 데이터셋 처리 중...")
    for file in tqdm(new_files):
        with open(os.path.join(new_dir, file), 'r', encoding='utf-8') as f:
            for line in f:
                data = json.loads(line.strip())
                cleaned_text = clean_text(data['text'])
                
                if cleaned_text not in seen_texts:
                    seen_texts.add(cleaned_text)
                    data['text'] = cleaned_text
                    merged_data.append(data)
    
    # 청크 단위로 저장
    chunk_size = 10000
    total_chunks = len(merged_data) // chunk_size + (1 if len(merged_data) % chunk_size else 0)
    
    print(f"\n{category} - 정제된 데이터 저장 중...")
    for i in tqdm(range(total_chunks)):
        start_idx = i * chunk_size
        end_idx = min((i + 1) * chunk_size, len(merged_data))
        chunk_data = merged_data[start_idx:end_idx]
        
        output_file = os.path.join(output_dir, f"{category}_merged_chunk_{i}.json")
        with open(output_file, 'w', encoding='utf-8') as f:
            for item in chunk_data:
                f.write(json.dumps(item, ensure_ascii=False) + '\n')
    
    return len(merged_data)

def main():
    categories = ['YOUR_CATEGORY']
    base_dir = "YOUR_DATA_DIR"
    
    for category in categories:
        print(f"\n=== {category} 카테고리 처리 중 ===")
        old_dir = os.path.join(base_dir, f"extracted_{category}")
        new_dir = os.path.join(base_dir, f"new_extracted_{category}")
        output_dir = os.path.join(base_dir, f"merged_extracted_{category}")
        
        total_rows = merge_and_clean_datasets(old_dir, new_dir, output_dir, category)
        print(f"{category} 처리 완료: 총 {total_rows:,}개 고유 행 저장됨")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"오류 발생: {str(e)}")