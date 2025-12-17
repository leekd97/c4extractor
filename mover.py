import zipfile
import os
from pathlib import Path

# 절대 경로로 설정
source_dir = "YOUR_SOURCE_DIR"
zip_path = "YOUR_ZIP_PATH"

def create_zip(source_dir, zip_path):
    # 소스 디렉토리 확인
    if not os.path.exists(source_dir):
        print(f"에러: 소스 디렉토리가 존재하지 않습니다: {source_dir}")
        return
    
    # 압축 전 전체 파일 크기 계산
    total_size = sum(os.path.getsize(os.path.join(root, file))
                    for root, _, files in os.walk(source_dir)
                    for file in files)
    total_size_mb = total_size / (1024 * 1024)
    print(f"압축 전 전체 파일 크기: {total_size_mb:.2f}MB")
    
    # 파일 개수 확인
    file_count = sum(len(files) for _, _, files in os.walk(source_dir))
    print(f"압축할 총 파일 수: {file_count}")
    
    try:
        print("압축 시작...")
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
            processed_files = 0
            for root, _, files in os.walk(source_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, source_dir)
                    
                    # 개별 파일 크기 확인
                    file_size = os.path.getsize(file_path) / (1024 * 1024)
                    print(f"압축 중: {file} ({file_size:.2f}MB)")
                    
                    zipf.write(file_path, arcname)
                    processed_files += 1
                    
                    # 진행률 표시
                    progress = (processed_files / file_count) * 100
                    print(f"진행률: {progress:.1f}% ({processed_files}/{file_count})")
    
        # 압축된 파일 크기 확인
        zip_size = os.path.getsize(zip_path) / (1024 * 1024)
        compression_ratio = (1 - (zip_size / total_size_mb)) * 100
        print(f"\n압축 완료!")
        print(f"원본 크기: {total_size_mb:.2f}MB")
        print(f"압축 후 크기: {zip_size:.2f}MB")
        print(f"압축률: {compression_ratio:.1f}%")
        
    except Exception as e:
        print(f"압축 중 오류 발생: {str(e)}")

create_zip(source_dir, zip_path)