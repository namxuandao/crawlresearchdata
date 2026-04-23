# BRD AGV3 00 - Tổng Quan Nghiệp Vụ Workflow Research (v1.0)

Tag: `AGV3-BIZ-OVERVIEW`

## 1) Mục tiêu tài liệu
Tài liệu này chuẩn hóa bức tranh nghiệp vụ để:
- Người không kỹ thuật hiểu bot đang làm gì, đi từ đâu tới đâu, khi nào cần duyệt tay.
- Dev đọc xong biết cần build module nào, thứ tự nào, input/output mỗi module là gì.
- Giảm rủi ro bot quên ngữ cảnh bằng cách chuẩn hóa tab, route và quy tắc quyết định.

## 2) Phạm vi
Phạm vi đợt này gồm:
- Workflow research tổng (Tab 1, Tab 2, Research_Field_Thieu, Tab 3, Tab 4, theo dõi đối thủ).
- Workflow research Forex (research forex, win forex, forex tiềm năng).
- Bộ sheet phụ trợ và quy tắc enum (`ZZ_HELPER_RESEARCH_SACH`, `SOP_3_SHEETS`, `Nguồn`).

## 3) Nguồn dữ liệu đầu vào đã dùng
- File local: `workflow_mota.txt`.
- Google Sheet: `AGv3 - Research Affiliate Db`.
- Spreadsheet ID: `1xi_ICbJ9Hx5BE9pHUWteU5koDzxLUUqGOI9LSiww5yE`.
- Thời điểm chụp schema để viết BRD: `2026-04-23`.

## 4) Bài toán nghiệp vụ cốt lõi
Hệ thống cần giải bài toán:
- Nhận case research từ nguồn gốc.
- Làm giàu dữ liệu qua nhiều nguồn (Google Transparency, Similarweb, Keyword Planner, Google Trends, nguồn ngoài).
- Chấm điều kiện và phân luồng chính xác (`Win`, `Tiềm năng`, `Thiếu field`, `Loại`).
- Ghi vết đầy đủ để vừa vận hành tự động, vừa có chỗ duyệt tay khi cần.

## 5) Kiến trúc nghiệp vụ tổng thể (Business Architecture)

## 5.1 Nhóm module
1. `M01_Ingestion`: Nhận case đầu vào từ sheet nguồn hoặc input user/network.
2. `M02_Enrichment`: Crawl và tổng hợp dữ liệu theo cụm nguồn.
3. `M03_Scoring_Reasoning`: AI đánh giá tổng quan, tính điểm/risk/sức mạnh.
4. `M04_Routing`: Quyết định `Next_Tab` theo rule.
5. `M05_Human_Review`: Duyệt lên camp, duyệt loop follow sâu.
6. `M06_Output_Activation`: Đẩy case sang tab đích, tạo campaign DOCX, sinh ads.
7. `M07_Governance`: Enum chuẩn, log cập nhật, trace ID mapping.

## 5.2 Chuỗi xử lý chuẩn
`Input case -> Enrich dữ liệu -> Đánh giá -> Route -> (Duyệt tay nếu cần) -> Output action`

## 6) Actor và trách nhiệm
- Bot research:
  - Tự động crawl, chuẩn hóa, đánh giá, route, ghi chú bot.
- AI layer:
  - Viết nhận xét tổng quan, lý do win/tiềm năng, đề xuất hướng xử lý.
- Người vận hành:
  - Duyệt lên camp, duyệt loop Tab 2, xử lý case rủi ro/ngoại lệ.

## 7) Luồng nghiệp vụ chi tiết

## 7.1 Luồng research tổng
1. `TAB_1_RESEARCH_DU_AN_GOC`:
- Nhận case gốc.
- Chạy cụm research: Trang minh bạch Google + Similarweb + Keyword Planner + Field Focus.
- Kết luận và ghi `Thiếu field quan trọng?`, `Next_Tab`, `Marker nội bộ Chuột`, `Ghi chú bot`.

2. `TAB_2_RESEARCH_NHA_QUANG_CAO_MO`:
- Nhận case mở rộng từ Tab 3/Tab 4 để tìm advertiser/project mới.
- Chạy lại cụm research như Tab 1.
- Bổ sung focus affiliate sâu: network, link đăng ký, commission, cookie, pay, min pay.

3. `Research_Field_Thieu`:
- Nhận case thiếu field quan trọng từ Tab 1/Tab 2.
- Tạo nội dung email hỏi bổ sung.
- Đọc/parse phản hồi để backfill ngược về tab nguồn.
- Đánh giá lại route sau khi đủ field.

4. `TAB_3_DU_AN_WIN_SE_LEN`:
- Nhận case đủ mạnh (win).
- Giữ dữ liệu phục vụ quyết định kinh doanh và triển khai camp.
- Có cột duyệt tay: `Duyet_Len_Camp`, `Duyet_Loop_Tab2`.

5. `TAB_4_S_TIEM_NANG`:
- Nhận case tiềm năng nhưng chưa đủ mạnh để vào win.
- Quản lý watchlist, follow thêm theo chu kỳ.
- Có cột duyệt tay tương tự Tab 3.

6. `Reseach Đối Thủ` (legacy/side flow):
- Theo dõi đối thủ đã research để cập nhật trạng thái chạy, qua pay, bất thường.
- Không tạo trùng case mới; cập nhật theo dòng hiện hữu.

## 7.2 Luồng research Forex
1. `research forex`:
- Chuẩn hóa domain -> brand keyword duy nhất.
- Chạy 4 khối: Google Transparency, Similarweb, Keyword Planner, Trends + nguồn ngoài.
- Chấm điểm theo trọng số nghiệp vụ:
  - Keyword Planner: 45%
  - Similarweb: 45%
  - Nguồn khác: 10%
- Route theo điểm:
  - 80-100: win forex
  - 50-79: forex tiềm năng
  - <50: loại/giữ tham khảo

2. `win forex`:
- Nhận case khi `Next_Tab = win forex`.
- Khởi tạo dữ liệu triển khai, lý do win/compliance.
- Trích angle từ DOCX và sinh biến thể ads.

3. `forex tiềm năng`:
- Nhận case khi `Next_Tab = forex tiềm năng`.
- Viết lý do tiềm năng + chuẩn bị bộ campaign DOCX + ads biến thể.
- Không tự động đẩy thẳng sang win nếu chưa đủ điều kiện.

## 7.3 Luồng legacy 3-sheet (track và chốt win dự án)
1. `Reseach Đối Thủ`:
- 1 dòng = 1 advertiser trên 1 project gốc tại 1 trạng thái quan sát.
- Theo dõi vòng đời chạy, mức độ qua pay, case type và quyết định.

2. `Advertiser & Project mới`:
- 1 dòng = 1 advertiser phát hiện 1 project mới.
- Dùng để map quan hệ advertiser mạnh -> project mới có tiềm năng.

3. `DU_AN_WIN`:
- 1 dòng = 1 project đủ điều kiện đưa vào thư viện vận hành ads.
- Là lớp quyết định vận hành (Watch/Test/Run/Scale) tách khỏi lớp research thuần.

4. Quy tắc trace ID bắt buộc:
- `Reseach Đối Thủ.Record ID` -> `Advertiser & Project mới.Sheet1 Record ID`.
- `Advertiser & Project mới.Record ID` -> `DU_AN_WIN.Sheet2 Record ID`.

## 8) Quy tắc route nghiệp vụ chuẩn

## 8.1 Nhánh research tổng
- Nếu thiếu field quan trọng: route `Research_Field_Thieu`.
- Nếu đủ dữ liệu và đạt tiềm năng: route `TAB_4_S_TIEM_NANG`.
- Nếu đủ dữ liệu và đạt win: route `TAB_3_DU_AN_WIN_SE_LEN`.
- Nếu không đạt: loại.

## 8.2 Nhánh forex
- `Điểm >= 80`: route `win forex`.
- `50 <= Điểm <= 79`: route `forex tiềm năng`.
- `Điểm < 50`: loại hoặc giữ tham khảo.

## 9) Điểm chạm duyệt tay (Human-in-the-loop)
- Tab 3: `Duyet_Len_Camp`, `Duyet_Loop_Tab2`.
- Tab 4: `Duyet_Len_Camp`, `Duyet_Loop_Tab2`.
- Research_Field_Thieu: xử lý case email khó parse hoặc dữ liệu phản hồi mơ hồ.
- DU_AN_WIN (legacy): xác nhận readiness, risk note, trạng thái ads.

## 10) Quy tắc dữ liệu và kiểm soát chất lượng
- Luôn có ID trace (`Case_ID`, `Project_New_ID`, `Record ID`) để map xuyên tab.
- Thiếu dữ liệu thì để `Chưa rõ/Chờ xác minh`, không bịa pay date hoặc scale.
- Không dùng project ngoài nguồn chính thức cho quyết định vận hành nếu chưa map source chắc.
- Enum trạng thái phải dùng bộ helper chuẩn trong `ZZ_HELPER_RESEARCH_SACH`.

Lưu ý nghiệp vụ:
- Nhiều tab thiết kế sẵn rất lớn nhưng dữ liệu thực tế hiện còn mỏng.
- Điều này phù hợp giai đoạn seed/test, cần thiết kế bot chịu được scale lớn hơn.

## 12) Đầu ra cần thấy nhanh (cho vận hành)
1. Case nào đủ điều kiện win để lên camp ngay.
2. Case nào tiềm năng cần theo dõi tiếp.
3. Case nào thiếu field để ưu tiên lấy bổ sung.
4. Advertiser/project nào có tín hiệu qua pay đáng tin.
5. Case nào có bất thường hoặc rủi ro cần chặn.
