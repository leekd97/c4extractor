from datasets import load_dataset
import json
from tqdm import tqdm
from datetime import datetime
import os

def datetime_handler(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    return str(obj)

try:
    # c4_chunks 폴더 생성
    os.makedirs("c4_chunks", exist_ok=True)
    
    ko_dataset = load_dataset("allenai/c4", "ko", split="train", streaming=True)
    
    # 설정값
    chunk_size = 100000  # 청크당 10만개 샘플
    current_chunk = 0
    samples = []
    
    for i, sample in enumerate(tqdm(ko_dataset, desc="데이터 수집 중")):
        samples.append(sample)
        
        # 청크 크기에 도달하면 저장
        if len(samples) >= chunk_size:
            # 파일 경로를 c4_chunks 폴더 안으로 지정
            filename = os.path.join("c4_chunks", f"c4_korean_chunk_{current_chunk}.json")
            with open(filename, "w", encoding="utf-8") as f:
                for item in samples:
                    f.write(json.dumps(item, ensure_ascii=False, default=datetime_handler) + "\n")
            
            print(f"청크 {current_chunk} 저장 완료 ({chunk_size} 샘플)")
            samples = []  # 메모리 초기화
            current_chunk += 1

except Exception as e:
    print(f"오류 발생: {str(e)}")
