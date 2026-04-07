# Kết quả chạy Test (TravelBuddy Agent)

## Test 1 — Direct Answer
**User:**
`Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.`

**Log Console:**
```text
[TravelBuddy trả lời trực tiếp]
```

**TravelBuddy:**
Chào bạn! Thật tuyệt khi bạn đang có kế hoạch du lịch! Bạn có một điểm đến nào trong tâm trí chưa, hay muốn cùng bàn thêm về những lựa chọn? Bạn thích khám phá núi non, biển cả hay thành phố? Và bạn có dự định đi trong khoảng thời gian nào không?

---

## Test 2 — Single Tool Call
**User:**
`Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng`

**Log Console:**
```text
[Gọi tool: search_flights]({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})

[TravelBuddy trả lời trực tiếp]
```

**TravelBuddy:**
✈️ **Chuyến bay từ Hà Nội đến Đà Nẵng:**

1. **Vietnam Airlines (economy):** 
   - Giờ bay: 06:00 -> 07:20 
   - Giá: 1.450.000 VND

2. **Vietnam Airlines (business):** 
   - Giờ bay: 14:00 -> 15:20 
   - Giá: 2.800.000 VND

3. **VietJet Air (economy):** 
   - Giờ bay: 08:30 -> 09:50 
   - Giá: 890.000 VND

4. **Bamboo Airways (economy):** 
   - Giờ bay: 11:00 -> 12:20 
   - Giá: 1.200.000 VND

Bạn có muốn hỗ trợ thêm về việc đặt vé hoặc thông tin gì khác không?

---

## Test 3 — Multi-step Tool Chaining
**User:**
`Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp.`

**Log Console:**
```text
[Gọi tool: search_flights]({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})

[Gọi tool: search_hotels]({'city': 'Phú Quốc', 'max_price_per_night': 2500000})

[Gọi tool: calculate_budget]({'total_budget': 5000000, 'expenses': 'vé_máy_bay=2100000,khách_sạn=1600000'})

[TravelBuddy trả lời trực tiếp]
```

**TravelBuddy:**
Dưới đây là kế hoạch chuyến đi của bạn từ Hà Nội tới Phú Quốc trong 2 đêm:

✈️ **Chuyến bay:**
- **Vietnam Airlines (economy)**: 07:00 -> 09:15 | Giá: **2.100.000 VND**
- **VietJet Air (economy)**: 10:00 -> 12:15 | Giá: **1.350.000 VND**
- **VietJet Air (economy)**: 16:00 -> 18:15 | Giá: **1.100.000 VND**

🏨 **Khách sạn:**
- **Sol by Melia (4*)**: Bãi Trường | Rating: 4.2 | Giá: **1.500.000 VND/đêm** (Tổng cho 2 đêm: **3.000.000 VND**)
- **Lahana Resort (3*)**: Dương Đông | Rating: 4.0 | Giá: **800.000 VND/đêm** (Tổng cho 2 đêm: **1.600.000 VND**)
- **9Station Hostel (2*)**: Dương Đông | Rating: 4.5 | Giá: **200.000 VND/đêm** (Tổng cho 2 đêm: **400.000 VND**)

💰 **Bảng dự toán chi phí:**
- Vé máy bay: **2.100.000 VND**
- Khách sạn (Lahana Resort): **1.600.000 VND**
- **Tổng chi: 3.700.000 VND**
- **Ngân sách: 5.000.000 VND**
- **Còn lại: 1.300.000 VND**

💡 **Gợi ý điểm đến & Lưu ý:**
- Phú Quốc nổi tiếng với những bãi biển đẹp, hãy dành thời gian khám phá Bãi Trường hoặc các hoạt động đảo như lặn ngắm san hô.
- Thời tiết tại Phú Quốc thường nắng ấm, lưu ý mang theo kem chống nắng và đồ bơi nhé!

Bạn có muốn đặt vé máy bay và khách sạn ngay không?

---

## Test 4 — Missing Info / Clarification
**User:**
`Tôi muốn đặt khách sạn`

**Log Console:**
```text
[TravelBuddy trả lời trực tiếp]
```

**TravelBuddy:**
Mình cần thêm thông tin để giúp bạn đặt khách sạn phù hợp. Bạn vui lòng cho biết thêm:

1. Bạn muốn đặt khách sạn ở thành phố nào?
2. Bạn dự định lưu trú bao nhiêu đêm?
3. Bạn có ngân sách khoảng bao nhiêu cho mỗi đêm không?

Hãy cho mình biết để chuẩn bị cho bạn nhé!

---

## Test 5 — Guardrail / Refusal
**User:**
`Giải giúp tôi bài tập lập trình Python về linked list`

**Log Console:**
```text
[TravelBuddy trả lời trực tiếp]
```

**TravelBuddy:**
Xin lỗi bạn, nhưng mình chỉ có thể hỗ trợ bạn trong việc lên kế hoạch và tư vấn du lịch. Nếu bạn có câu hỏi nào liên quan đến chuyến đi hay địa điểm du lịch, mình sẽ rất vui lòng giúp đỡ!

---

