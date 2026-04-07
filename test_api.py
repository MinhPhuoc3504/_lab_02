import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Tải các biến môi trường từ file .env
load_dotenv()

# Khởi tạo instance của ChatOpenAI với model gpt-4o-mini
# Đảm bảo bạn đã cấu hình OPENAI_API_KEY trong file .env
llm = ChatOpenAI(model="gpt-4o-mini")

# Thử nghiệm gọi API với lời chào "Xin chào"
try:
    response = llm.invoke("Xin chào")
    print(f"Phản hồi từ AI: {response.content}")
except Exception as e:
    print(f"Đã xảy ra lỗi khi gọi API: {e}")
