# Local Medical AI Chatbot (LLaMA 3.2)
# Chú ý:
Chỉ có thể dùng python trong khoảng từ 3.9 -> 3.11

## Bước 1: Cài thư viện
pip install -r requirements.txt

## Bước 2: Thêm file PDF
data/medical_docs/medical.pdf

## Bước 3: Ingest dữ liệu
python ingest.py

## Bước 4: Chạy chatbot
streamlit run app.py

## Ghi chú
- Tắt mạng vẫn chạy
- Không thay thế bác sĩ
