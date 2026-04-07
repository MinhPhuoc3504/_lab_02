import sys
import io
from agent import graph

tests = [
    ("Test 1 — Direct Answer", "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu."),
    ("Test 2 — Single Tool Call", "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng"),
    ("Test 3 — Multi-step Tool Chaining", "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp."),
    ("Test 4 — Missing Info / Clarification", "Tôi muốn đặt khách sạn"),
    ("Test 5 — Guardrail / Refusal", "Giải giúp tôi bài tập lập trình Python về linked list")
]

try:
    with open("test_results.md", "w", encoding="utf-8") as f:
        f.write("# Kết quả chạy Test (TravelBuddy Agent)\n\n")
        
        for idx, (test_name, query) in enumerate(tests, 1):
            f.write(f"## {test_name}\n")
            f.write(f"**User:**\n`{query}`\n\n")
            
            # Sử dụng thread_id khác nhau cho từng test để state không bị ghi đè
            config = {"configurable": {"thread_id": f"test_run_{idx}"}}
            
            old_stdout = sys.stdout
            new_stdout = io.StringIO()
            sys.stdout = new_stdout
            
            try:
                result = graph.invoke({"messages": [("human", query)]}, config=config)
                final_response = result["messages"][-1].content
            except Exception as e:
                final_response = f"Lỗi hệ thống: {e}"
                
            sys.stdout = old_stdout
            stdout_output = new_stdout.getvalue()
            
            f.write("**Log Console:**\n```text\n")
            f.write(stdout_output.strip() + "\n")
            f.write("```\n\n")
            
            f.write("**TravelBuddy:**\n")
            f.write(final_response + "\n\n")
            f.write("---\n\n")
            
    print("Test completed successfully.")
except Exception as main_e:
    print(f"Failed to run tests: {main_e}")
