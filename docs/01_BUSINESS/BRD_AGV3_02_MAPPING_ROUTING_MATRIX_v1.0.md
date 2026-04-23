# BRD AGV3 02 - Mapping & Routing Matrix (v1.0)

Tag: `AGV3-BIZ-MAPPING`

## 1) Mục tiêu
Tài liệu này chốt cách map dữ liệu giữa các tab và điều kiện route, để khi chuyển sang tài liệu kỹ thuật dev có thể build pipeline không lệch logic nghiệp vụ.

## 2) Nguyên tắc mapping chung
1. Luôn giữ khóa trace xuyên luồng (`Case_ID`, `Project_New_ID`, `Record ID`).
2. Route dựa trên cột quyết định (`Thiếu field quan trọng?`, `Next_Tab`, `Điểm`).
3. Cột đánh giá AI (`Đánh Giá Tổng Quan`, `Lí Do Win`, `Lí Do Tiềm Năng`, `Kết Luận`) là đầu ra từ engine reasoning.
4. Cột duyệt tay (`Duyet_Len_Camp`, `Duyet_Loop_Tab2`) chỉ do người vận hành xác nhận.
5. Cho phép route kép khi cần (ví dụ: `Research_Field_Thieu + Tab 4`).

## 3) Routing matrix tổng
| From | Điều kiện | To | Kết quả |
|---|---|---|---|
| TAB_1_RESEARCH_DU_AN_GOC | Thiếu field quan trọng | Research_Field_Thieu | Tạo case bổ sung dữ liệu |
| TAB_1_RESEARCH_DU_AN_GOC | Đủ dữ liệu + tín hiệu tiềm năng | TAB_4_S_TIEM_NANG | Đưa vào watchlist |
| TAB_1_RESEARCH_DU_AN_GOC | Đủ dữ liệu + tín hiệu win | TAB_3_DU_AN_WIN_SE_LEN | Chờ duyệt lên camp |
| TAB_1_RESEARCH_DU_AN_GOC | Không đạt | Loại | Dừng theo dõi |
| TAB_2_RESEARCH_NHA_QUANG_CAO_MO | Thiếu field quan trọng | Research_Field_Thieu | Tạo case bổ sung dữ liệu |
| TAB_2_RESEARCH_NHA_QUANG_CAO_MO | Đủ dữ liệu + tiềm năng | TAB_4_S_TIEM_NANG | Theo dõi sâu advertiser/project |
| TAB_2_RESEARCH_NHA_QUANG_CAO_MO | Đủ dữ liệu + win mạnh | TAB_3_DU_AN_WIN_SE_LEN | Chờ quyết định kinh doanh |
| Research_Field_Thieu | Parse mail xong và đủ điều kiện | TAB_3 hoặc TAB_4 | Backfill xong rồi route lại |
| research forex | Điểm 80-100 | win forex | GO mạnh |
| research forex | Điểm 50-79 | forex tiềm năng | GO có điều kiện |
| research forex | Điểm < 50 | Loại/Tham khảo | NO GO |

## 4) Mapping chi tiết theo cặp tab

## 4.1 TAB_1_RESEARCH_DU_AN_GOC -> TAB_4_S_TIEM_NANG
| Tab 1 | Tab 4 | Ghi chú |
|---|---|---|
| A `Case_ID` | A `Case_ID` | Giữ nguyên |
| C `Brand Name` | C `Brand Name` | Giữ nguyên |
| F `Link project` | D `Link Project` | Giữ nguyên |
| G `Advertiser` | E `Advertiser` | Giữ nguyên |
| H `Link Advertiser` | F `Link Advertiser` | Giữ nguyên |
| I `Link ads` | G `Link Ads` | Giữ nguyên |
| J..AO (signals + Similarweb + Keyword + Field Focus) | H..AJ | Map 1-1 theo ý nghĩa cột |
| AI reasoning | AK `Lí Do Tiềm Năng` | Bot viết lý do |
| System timestamp | AN `Updated_At` | Bot cập nhật thời điểm |
| Constant | B `Source_Tab` | Gán `TAB_1` hoặc `Tab 1` |

## 4.2 TAB_1_RESEARCH_DU_AN_GOC -> TAB_3_DU_AN_WIN_SE_LEN
| Tab 1 | Tab 3 | Ghi chú |
|---|---|---|
| A `Case_ID` | A `Case_ID` | Giữ nguyên |
| C `Brand Name` | D `Brand Name` | Giữ nguyên |
| F..AO | E..AL | Map dữ liệu research tương ứng |
| AI reasoning | AM `Lí Do Win` | Bot viết lý do win |
| Ngày route | C `Ngày chốt` | Set tại thời điểm vào Tab 3 |
| Constant | B `Source_Tab` | Gán `TAB_1` hoặc `Tab 1` |
| System timestamp | AP `Updated_At` | Cập nhật lần mới nhất |

## 4.3 TAB_2_RESEARCH_NHA_QUANG_CAO_MO -> TAB_4_S_TIEM_NANG
| Tab 2 | Tab 4 | Ghi chú |
|---|---|---|
| A `Project_New_ID` | A `Case_ID` | Dùng như khóa case ở luồng mở rộng |
| G `Dự án mới` | C `Brand Name` | Chuẩn hóa tên brand/project |
| H `Link project mới` | D `Link Project` | Giữ nguyên |
| I `Advertiser mới` | E `Advertiser` | Giữ nguyên |
| J `Link Advertiser mới` | F `Link Advertiser` | Giữ nguyên |
| K `Link ads` | G `Link Ads` | Giữ nguyên |
| L..AS (signals + Similarweb + Keyword + Field Focus) | H..AJ | Map theo ý nghĩa cột tương đương |
| AI reasoning | AK `Lí Do Tiềm Năng` | Bot viết lý do |
| Constant | B `Source_Tab` | Gán `TAB_2` hoặc `Tab 2` |
| System timestamp | AN `Updated_At` | Cập nhật lần mới nhất |

## 4.4 TAB_2_RESEARCH_NHA_QUANG_CAO_MO -> TAB_3_DU_AN_WIN_SE_LEN
| Tab 2 | Tab 3 | Ghi chú |
|---|---|---|
| A `Project_New_ID` | A `Case_ID` | Khóa case ở nhánh mở rộng |
| G/H/I/J/K | D/E/F/G/H | Map brand/project/advertiser/link |
| L..AS | I..AL | Map signal và field focus tương ứng |
| AI reasoning | AM `Lí Do Win` | Bot viết lý do win |
| Ngày route | C `Ngày chốt` | Set thời điểm chốt |
| Constant | B `Source_Tab` | Gán `TAB_2` hoặc `Tab 2` |
| System timestamp | AP `Updated_At` | Cập nhật lần mới nhất |

## 4.5 TAB_1 hoặc TAB_2 -> Research_Field_Thieu
| Nguồn | Research_Field_Thieu | Ghi chú |
|---|---|---|
| Case ID / Project_New_ID | A `Case_ID` | Khóa tham chiếu |
| Tên tab nguồn | B `Source_Tab` | `TAB_1` hoặc `TAB_2` |
| Brand/Project name | C `BRAND NAME` | Giá trị chuẩn hóa để gửi mail |
| Link project/domain | D `BRAND URL` | Link cần xác minh |
| Brand keyword | E `BRAND KEYWORD` | Từ khóa để đối soát |
| Bot mail output | F `Send Email` | Email mẫu tự sinh |
| Mail phản hồi | G `Nội Dung Mail` | Nội dung parse |
| Parse status | H `Đọc mail` | Đã đọc/chưa đọc |
| Parsed fields | I/J/K | Network, Contact Email, danh sách field thiếu |
| Missing flag | L `Thiếu field quan trọng?` | TRUE/FALSE |
| Workflow status | M/N/O | Trạng thái Bồ Câu, ngày gửi, handoff note |

## 4.6 Research_Field_Thieu -> Backfill tab nguồn
Các field parse từ email cần backfill tối thiểu:
- Commission -> Tab 1 `AK` hoặc Tab 2 `AO`.
- Cookie days -> Tab 1 `AM` hoặc Tab 2 `AQ`.
- Ngày pay / payout period -> Tab 1 `AN` hoặc Tab 2 `AR`.
- Min payout -> Tab 1 `AO` hoặc Tab 2 `AS`.

Sau backfill:
- Cập nhật lại cờ thiếu field.
- Chạy lại logic route để quyết định sang Tab 3, Tab 4 hoặc giữ lại.

## 4.7 research forex -> win forex
| research forex | win forex | Ghi chú |
|---|---|---|
| B `Network` | A `Nguồn` | Chuẩn hóa label nguồn |
| C `Domain dự án` | B `Domain dự án` | Giữ nguyên |
| D `Từ khóa brand duy nhất` | C `Tên brand` | Tên brand chuẩn hóa |
| AJ `Điểm` | D `Điểm` | Điểm scoring tổng |
| AI `Kết Luận` | E `Kết luận` | GO/NO GO summary |
| A `Ngày research` hoặc thời điểm route | F `Ngày vào` | Timestamp vào tab đích |
| AG/AH + AI reasoning | G `Lý do win` | Lý do kết luận win |
| Compliance note | H `Ghi chú / compliance` | Bot hoặc user cập nhật |
| Generated asset | I/J | Link DOCX campaign + biến thể ads |

## 4.8 research forex -> forex tiềm năng
Mapping tương tự win forex, khác ở cột lý do:
- `G` của tab đích là `Lý do tiềm năng`.
- Route chỉ áp dụng khi `50 <= Điểm <= 79`.

## 4.9 Chuỗi mapping flow 3-sheet (legacy)
Theo `SOP_3_SHEETS`, trace ID bắt buộc:
1. `Reseach Đối Thủ.B Record ID` -> `Advertiser & Project mới.C Sheet1 Record ID`.
2. `Advertiser & Project mới.B Record ID` -> `DU_AN_WIN.C Sheet2 Record ID`.

Mục tiêu:
- Không nối dữ liệu chỉ bằng tên project/advertiser.
- Giảm trùng và lệch map khi tên thay đổi.

## 5) Danh mục trạng thái chuẩn để routing/validation
Nguồn: `ZZ_HELPER_RESEARCH_SACH`.

Nhóm enum chính cần build:
- Qua pay: `Đã qua pay`, `Chưa qua pay`, `Không rõ`.
- Yes/No: `TRUE`, `FALSE`.
- Trạng thái chạy: `Đang chạy liên tục`, `Đang chạy lại`, `Đã dừng trước pay`, `Đã dừng sau pay`, `Không rõ`.
- Dấu hiệu bất thường: `Chạy xuyên qua pay`, `Dừng rồi chạy lại qua pay`, `Dừng trước pay`, `Không bất thường rõ`, `Cần theo dõi thêm`.
- Trạng thái theo dõi: `Mới phát hiện`, `Đang theo dõi`, `Đủ điều kiện lên Tab 3`, `Chưa đủ điều kiện`, `Đã chuyển Tab 3`, `Loại`.
- Hành động: `Chờ duyệt`, `Theo dõi tiếp`, `Đã lên camp`, `Chưa lên camp`, `Giữ để soi tiếp`, `Loại`.

## 6) Điều kiện để freeze sang tài liệu kỹ thuật
Chỉ chuyển module sang `02_TECHNICAL` khi chốt đủ 4 điểm:
1. Chốt được input contract và output contract theo cột.
2. Chốt rule route và thứ tự ưu tiên điều kiện.
3. Chốt enum và validation rule.
4. Chốt điểm chạm duyệt tay và SLA cập nhật trạng thái.
