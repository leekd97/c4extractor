import json
import re
import glob
import os

def clean_text(text):
    # 개행문자를 마침표로 변경
    text = text.replace('\n', '. ')
    text = text.replace('\t', '. ')
    
    # 모든 따옴표 제거
    text = text.replace('"', '')
    text = text.replace('"', '')
    text = text.replace('"', '')
    text = text.replace('\'', '')
    
    # 연속된 마침표 제거 
    while '...' in text or '..' in text:
        text = text.replace('...', '.')
        text = text.replace('..', '.')
    
    # 불필요한 공백 제거
    text = ' '.join(text.split())
    
    return text.strip()

def process_json_file(file_path):
    output_path = file_path.replace('.json', '_cleaned.json')
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = [json.loads(line) for line in f]
    
    cleaned_data = [{'text': clean_text(item['text'])} for item in data]
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in cleaned_data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    return output_path

# 입력 폴더와 출력 폴더 경로 설정
input_folder = 'YOUR_INPUT_FOLDER'
output_folder = 'YOUR_OUTPUT_FOLDER'

# 출력 폴더가 없다면 생성
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 모든 json 파일 처리
for file_path in glob.glob(os.path.join(input_folder, '*.json')):
    cleaned_file = process_json_file(file_path)
    print(f"정제된 파일이 {cleaned_file}에 저장되었습니다.")