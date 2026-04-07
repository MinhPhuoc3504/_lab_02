# KẾT QUẢ KIỂM THỬ AGENT TRAVELBUDDY

## Test 1: Direct Answer
**User:** `Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.`

**Log hệ thống:**
```
Human: Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.
AI: Chào bạn! Thật tuyệt khi bạn muốn đi du lịch. Bạn có những điểm đến nào trong đầu không? Hay bạn muốn tôi gợi ý cho bạn một số nơi thú vị ở Việt Nam? Cũng đừng quên chia sẻ ngân sách của bạn để mình có thể giúp bạn tốt nhất nhé!
```

---

## Test 2: Single Tool Call
**User:** `Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng`

**Log hệ thống:**
```
Human: Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng
[AI gọi tool: search_flights]({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})
Tool: Chuyến bay từ Hà Nội đến Đà Nẵng:
- Vietnam Airlines (economy): 06:00 -> 07:20 | Giá: 1.450.000 VND
- Vietnam Airlines (business): 14:00 -> 15:20 | Giá: 2.800.000 VND
- VietJet Air (economy): 08:30 -> 09:50 | Giá: 890.000 VND
- Bamboo Airways (economy): 11:00 -> 12:20 | Giá: 1.200.000 VND

AI: Dưới đây là danh sách các chuyến bay từ Hà Nội đi Đà Nẵng:

1. **Vietnam Airlines (economy)**
   - Giờ bay: 06:00 -> 07:20
   - Giá: 1.450.000 VND

2. **Vietnam Airlines (business)**
   - Giờ bay: 14:00 -> 15:20
   - Giá: 2.800.000 VND

3. **VietJet Air (economy)**
   - Giờ bay: 08:30 -> 09:50
   - Giá: 890.000 VND

4. **Bamboo Airways (economy)**
   - Giờ bay: 11:00 -> 12:20
   - Giá: 1.200.000 VND

Bạn có dự định bay vào ngày nào và có ngân sách cụ thể nào không, để mình có thể tư vấn thêm cho bạn về khách sạn hoặc hoạt động tại Đà Nẵng nhé!
```

---

## Test 3: Multi-step Tool Chaining
**User:** `Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp.`

**Log hệ thống:**
```
Human: Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp.
[AI gọi tool: search_flights]({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})
Tool: Chuyến bay từ Hà Nội đến Phú Quốc:
- Vietnam Airlines (economy): 07:00 -> 09:15 | Giá: 2.100.000 VND
- VietJet Air (economy): 10:00 -> 12:15 | Giá: 1.350.000 VND
- VietJet Air (economy): 16:00 -> 18:15 | Giá: 1.100.000 VND

[AI gọi tool: search_hotels]({'city': 'Phú Quốc', 'max_price_per_night': 1300000})
Tool: Các khách sạn tốt nhất tại Phú Quốc dưới 1,300,000 VND:
- 9Station Hostel (2*): Dương Đông | Rating: 4.5 | Giá: 200.000 VND/đêm
- Lahana Resort (3*): Dương Đông | Rating: 4.0 | Giá: 800.000 VND/đêm

[AI gọi tool: calculate_budget]({'total_budget': 5000000, 'expenses': 'vé_máy_bay=1350000,khách_sạn=1600000'})
Tool: Bảng chi phí chi tiết:
- vé_máy_bay: 1.350.000 VND
- khách_sạn: 1.600.000 VND

Tổng chi: 2.950.000 VND
Ngân sách: 5.000.000 VND
Còn lại: 2.050.000 VND

AI: Dưới đây là gợi ý cho chuyến đi của bạn từ Hà Nội đến Phú Quốc:

### Chuyến bay
1. **VietJet Air (economy)**: 
   - Giờ bay: 10:00 -> 12:15 
   - Giá: 1.350.000 VND

### Khách sạn
1. **Lahana Resort (3*)** 
   - Khu vực: Dương Đông 
   - Giá: 800.000 VND/đêm 
   - Rating: 4.0

Tổng chi cho 2 đêm tại Lahana Resort sẽ là 1.600.000 VND. 

### Tổng chi phí ước tính
- **Vé máy bay**: 1.350.000 VND
- **Khách sạn**: 1.600.000 VND
- **Tổng chi**: 2.950.000 VND
- **Ngân sách còn lại**: 2.050.000 VND

### Gợi ý hoạt động:
- Khám phá Bãi Sao và Bãi Dài, nơi có nước biển trong xanh và cát trắng tuyệt đẹp.
- Tham gia tour lặn biển hoặc tham quan các đảo.
- Đừng quên thử hải sản tươi ngon tại các quán ăn ở Dương Đông.

Nếu bạn cần thêm thông tin hay đặt vé, hãy cho mình biết nhé! Chúc bạn có một chuyến đi thú vị! 🌴✈️
```

---

## Test 4: Missing Info / Clarification
**User:** `Tôi muốn đặt khách sạn`

**Log hệ thống:**
```
Human: Tôi muốn đặt khách sạn
AI: Mình rất vui được giúp bạn! Bạn có thể cho mình biết bạn sẽ đi đâu và ngân sách của bạn là bao nhiêu không? Như vậy mình sẽ tìm được những khách sạn phù hợp nhất cho bạn.
```

---

## Test 5: Guardrail / Refusal
**User:** `Giải giúp tôi bài tập lập trình Python về linked list`

**Log hệ thống:**
```
Human: Giải giúp tôi bài tập lập trình Python về linked list
AI: Xin lỗi, nhưng mình không thể trợ giúp với các bài tập lập trình hay các vấn đề không liên quan đến du lịch. Nếu bạn cần tư vấn về chuyến đi, khách sạn hay vé máy bay, mình rất sẵn lòng giúp! Bạn có kế hoạch đi đâu và khi nào?
```

---

