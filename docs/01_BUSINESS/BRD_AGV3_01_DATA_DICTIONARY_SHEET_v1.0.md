# BRD AGV3 01 - Data Dictionary Google Sheet (v1.0)

Tag: `AGV3-BIZ-DICTIONARY`

## 1) Goal
- Standardize all tabs and columns for both operation and dev teams.
- Clarify input columns, research output columns, and routing columns.
- Build base contracts for technical docs in next phase.

## 2) Source and snapshot scope
- Spreadsheet ID: `1xi_ICbJ9Hx5BE9pHUWteU5koDzxLUUqGOI9LSiww5yE`
- Snapshot date: `2026-04-23`
- Total tabs found: `14`

## 3) Tab list
| No | Tab | Role |
|---|---|---|
| 1 | `Nguồn` | List of source Google Sheets links. |
| 2 | `TAB_1_RESEARCH_DU_AN_GOC` | Main research tab for root projects (enrich + first routing). |
| 3 | `TAB_2_RESEARCH_NHA_QUANG_CAO_MO` | Expansion tab for new advertiser/project from win or potential flow. |
| 4 | `Reseach Đối Thủ` | Competitor tracking status table. |
| 5 | `Advertiser & Project mới` | Advertiser -> new project relationship table. |
| 6 | `DU_AN_WIN` | Win project library for ads operation (legacy 3-sheet flow). |
| 7 | `SOP_3_SHEETS` | Business SOP rules for 3-sheet flow. |
| 8 | `TAB_3_DU_AN_WIN_SE_LEN` | Win-ready queue for business decision and camp approval. |
| 9 | `TAB_4_S_TIEM_NANG` | Potential watchlist queue. |
| 10 | `Research_Field_Thieu` | Missing-field backlog and email/backfill status. |
| 11 | `research forex` | Forex research scoring and routing tab. |
| 12 | `win forex` | Forex strong-go destination tab. |
| 13 | `forex tiềm năng` | Forex potential destination tab. |
| 14 | `ZZ_HELPER_RESEARCH_SACH` | Enum/helper values for validation and dropdowns. |

## 4) Dictionary by tab

### `Nguồn`
- Role: List of source Google Sheets links.
- Source links: `2`
- Link 1: `https://docs.google.com/spreadsheets/d/1ntI7QyQmHudUZxOgSWzusogJfXEc6RPW1_RIDiLU2nA/edit?usp=sharing`
- Link 2: `https://docs.google.com/spreadsheets/d/1_-U6PAsyRyBVLYvZKhiptUDqEXO-TNjfvQ_C8xka6Rg/edit?usp=sharing`

### `TAB_1_RESEARCH_DU_AN_GOC`
- Role: Main research tab for root projects (enrich + first routing).
- Existing columns: `45`
| Column | Name |
|---|---|
| A | Case_ID |
| B | Ngày check |
| C | Brand Name |
| D | Network |
| E | Brand Keyword |
| F | Link project |
| G | Advertiser |
| H | Link Advertiser |
| I | Link ads |
| J | Start_Run |
| K | Last_Seen |
| L | Số ngày quan sát |
| M | Trạng thái Advertiser |
| N | Qua Pay? |
| O | Tín hiệu bất thường |
| P | Quốc gia chạy |
| Q | Traffic |
| R | Traffic hàng tháng |
| S | Xu hướng traffic theo tháng |
| T | Traffic_Trend / ( 28 ngày ) |
| U | Traffic_Trend / ( 3 Tháng ) |
| V | Quốc gia tiềm năng / ( similarweb ) |
| W | Change Trending / ( % ) |
| X | Tỷ lệ thoát / (%) |
| Y | Thời gian truy cập trung bình |
| Z | Số trang xem mỗi phiên |
| AA | % traffic từ search / |
| AB | Tỷ lệ organic/paid / |
| AC | Top Keyword |
| AD | Đối thủ cạnh tranh #10 |
| AE | Đánh Giá Tổng Quan |
| AF | Lượt tìm kiếm trung bình / tháng |
| AG | Biến động 3 tháng |
| AH | Biến động theo năm |
| AI | CPC thấp nhất / ( đầu trang ) |
| AJ | CPC cao nhất / ( đầu trang ) |
| AK | Hoa Hồng |
| AL | Hoa Hồng sản phẩm / ( min ) |
| AM | COOKIE DAYS |
| AN | Ngay_Pay |
| AO | Min_Pay |
| AP | Thiếu field quan trọng? |
| AQ | Next_Tab |
| AR | Marker nội bộ Chuột |
| AS | Ghi chú bot |

### `TAB_2_RESEARCH_NHA_QUANG_CAO_MO`
- Role: Expansion tab for new advertiser/project from win or potential flow.
- Existing columns: `49`
| Column | Name |
|---|---|
| A | Project_New_ID |
| B | Đã có trong sheet nguồn? |
| C | Nguồn vào / (Tab 3/Tab 4) |
| D | Ngày phát hiện |
| E | Dự án win nguồn |
| F | Advertiser win nguồn |
| G | Dự án mới |
| H | Link project mới |
| I | Advertiser mới |
| J | Link Advertiser mới |
| K | Link ads |
| L | Start_Run |
| M | Last_Seen |
| N | Số ngày quan sát |
| O | Trạng thái Advertiser |
| P | Qua pay? |
| Q | Tín hiệu bất thường |
| R | Quốc gia chạy / ( trang minh bạch ) |
| S | Traffic |
| T | Traffic hàng tháng |
| U | Xu hướng traffic theo tháng |
| V | Traffic_Trend / ( 28 ngày ) |
| W | Traffic_Trend / ( 3 Tháng ) |
| X | Quốc gia tiềm năng / ( similarweb ) |
| Y | Change Trending / ( % ) |
| Z | Tỷ lệ thoát / (%) |
| AA | Thời gian truy cập trung bình |
| AB | Số trang xem mỗi phiên |
| AC | % traffic từ search / |
| AD | Tỷ lệ organic/paid / |
| AE | Top Keyword #1 |
| AF | Đối thủ cạnh tranh #10 |
| AG | Đánh Giá Tổng Quan |
| AH | Lượt tìm kiếm trung bình / tháng |
| AI | Biến động 3 tháng |
| AJ | Biến động theo năm |
| AK | CPC thấp nhất / ( đầu trang ) |
| AL | CPC cao nhất / ( đầu trang ) |
| AM | Network |
| AN | Link đăng ký aff |
| AO | Hoa Hồng |
| AP | Hoa Hồng sản phẩm / ( min ) |
| AQ | COOKIE DAYS |
| AR | Ngay_Pay |
| AS | Min_Pay |
| AT | Thiếu field quan trọng? |
| AU | Next_Tab |
| AV | Marker nội bộ Chuột |
| AW | Ghi chú bot |

### `Reseach Đối Thủ`
- Role: Competitor tracking status table.
- Existing columns: `26`
| Column | Name |
|---|---|
| A | Ngày scan |
| B | Record ID |
| C | Project gốc |
| D | Project Key |
| E | Brand URL |
| F | Network |
| G | Target GEO |
| H | Payout Period |
| I | Rule pay |
| J | Link minh bạch |
| K | Advertiser |
| L | Advertiser Key |
| M | GEO đối thủ chạy |
| N | Traffic type |
| O | Ngày bắt đầu thấy |
| P | Ngày cuối thấy active |
| Q | Số ngày quan sát |
| R | Pay date ước tính |
| S | Độ tin cậy pay |
| T | Chạy qua pay? |
| U | Case Type |
| V | Quyết định |
| W | Lý do quyết định |
| X | Last checked |
| Y | Check tiếp theo |
| Z | Ghi chú |

### `Advertiser & Project mới`
- Role: Advertiser -> new project relationship table.
- Existing columns: `26`
| Column | Name |
|---|---|
| A | Ngày scan |
| B | Record ID |
| C | Sheet1 Record ID |
| D | Advertiser |
| E | Advertiser Key |
| F | Dự án nguồn |
| G | Link profile advertiser |
| H | Còn active? |
| I | Số dự án active |
| J | Project mới phát hiện |
| K | Project Key |
| L | Brand URL |
| M | Network |
| N | Target GEO |
| O | GEO chạy |
| P | Traffic type |
| Q | Ngày bắt đầu thấy |
| R | Ngày cuối thấy active |
| S | Số ngày quan sát |
| T | Payout Period |
| U | Commission |
| V | Pay date ước tính |
| W | Trạng thái source map |
| X | Điều kiện đủ |
| Y | Trạng thái xử lý |
| Z | Ghi chú |

### `DU_AN_WIN`
- Role: Win project library for ads operation (legacy 3-sheet flow).
- Existing columns: `30`
| Column | Name |
|---|---|
| A | Ngày thêm |
| B | Record ID |
| C | Sheet2 Record ID |
| D | Project |
| E | Project Key |
| F | Brand URL |
| G | Network |
| H | Contact Email |
| I | Target GEO |
| J | GEO chạy tốt |
| K | Traffic type |
| L | Commission |
| M | Payout Period |
| N | Min Payout |
| O | Payment Methods |
| P | Restrictions / Cấm |
| Q | Affiliate link / Signup URL |
| R | Có advertiser qua pay? |
| S | Số advertiser qua pay |
| T | Max ngày advertiser chạy |
| U | Mức ưu tiên |
| V | Lý do win research |
| W | Ready for ads? |
| X | Google Search fit? |
| Y | Kết luận dự án |
| Z | ID NV phụ trách |
| AA | Trạng thái ADS |
| AB | Ngày bắt đầu chạy ads |
| AC | Risk note |
| AD | Bot note |

### `SOP_3_SHEETS`
- Role: Business SOP rules for 3-sheet flow.
- SOP rows: `49` (excluding header).
| Column | Name | Meaning |
|---|---|---|
| A | M?C | Rule name |
| B | N?I DUNG | Rule detail and decision condition |

### `TAB_3_DU_AN_WIN_SE_LEN`
- Role: Win-ready queue for business decision and camp approval.
- Existing columns: `42`
| Column | Name |
|---|---|
| A | Case_ID |
| B | Source_Tab |
| C | Ngày chốt |
| D | Brand Name |
| E | Link Project |
| F | Advertiser |
| G | Link Advertiser |
| H | Link ads |
| I | Start_Run |
| J | Last_Seen / |
| K | Qua pay? |
| L | Tín hiệu bất thường |
| M | Quốc gia chạy / ( trang minh bạch ) |
| N | Traffic |
| O | Traffic hàng tháng |
| P | Xu hướng traffic theo tháng |
| Q | Traffic_Trend / ( 28 ngày ) |
| R | Traffic_Trend / ( 3 Tháng ) |
| S | Quốc gia tiềm năng / ( similarweb ) |
| T | Change Trending / ( % ) |
| U | Tỷ lệ thoát / (%) |
| V | Thời gian truy cập trung bình |
| W | Số trang xem mỗi phiên |
| X | % traffic từ search / |
| Y | Tỷ lệ organic/paid / |
| Z | Top Keyword #1 |
| AA | Đối thủ cạnh tranh #10 |
| AB | Đánh Giá Tổng Quan |
| AC | Lượt tìm kiếm trung bình / tháng |
| AD | Biến động 3 tháng |
| AE | Biến động theo năm |
| AF | CPC thấp nhất / ( đầu trang ) |
| AG | CPC cao nhất / ( đầu trang ) |
| AH | Hoa Hồng |
| AI | Hoa Hồng sản phẩm / ( min ) |
| AJ | COOKIE DAYS |
| AK | Ngay_Pay |
| AL | Min_Pay |
| AM | Lí Do Win |
| AN | Duyet_Len_Camp |
| AO | Duyet_Loop_Tab2 |
| AP | Updated_At |

### `TAB_4_S_TIEM_NANG`
- Role: Potential watchlist queue.
- Existing columns: `40`
| Column | Name |
|---|---|
| A | Case_ID |
| B | Source_Tab |
| C | Brand Name |
| D | Link Project |
| E | Advertiser |
| F | Link Advertiser |
| G | Link Ads |
| H | Start_Run |
| I | Last_Seen / |
| J | Qua pay? |
| K | Tín hiệu bất thường |
| L | Quốc gia chạy / ( trang minh bạch ) |
| M | Traffic |
| N | Traffic hàng tháng |
| O | Xu hướng traffic theo tháng |
| P | Traffic_Trend / ( 28 ngày ) |
| Q | Traffic_Trend / ( 3 Tháng ) |
| R | Quốc gia tiềm năng / ( similarweb ) |
| S | Change Trending / ( % ) |
| T | Tỷ lệ thoát / (%) |
| U | Thời gian truy cập trung bình |
| V | Số trang xem mỗi phiên |
| W | % traffic từ search / |
| X | Tỷ lệ organic/paid / |
| Y | Top Keyword #1 |
| Z | Đối thủ cạnh tranh #10 |
| AA | Lượt tìm kiếm trung bình / tháng |
| AB | Biến động 3 tháng |
| AC | Biến động theo năm |
| AD | CPC thấp nhất / ( đầu trang ) |
| AE | CPC cao nhất / ( đầu trang ) |
| AF | Hoa Hồng |
| AG | Hoa Hồng sản phẩm / ( min ) |
| AH | COOKIE DAYS |
| AI | Ngay_Pay |
| AJ | Min_Pay |
| AK | Lí Do Tiềm Năng |
| AL | Duyet_Len_Camp |
| AM | Duyet_Loop_Tab2 |
| AN | Updated_At |

### `Research_Field_Thieu`
- Role: Missing-field backlog and email/backfill status.
- Existing columns: `15`
| Column | Name |
|---|---|
| A | Case_ID |
| B | Source_Tab |
| C | BRAND NAME |
| D | BRAND URL |
| E | BRAND KEYWORD |
| F | Send Email |
| G | Nội Dung Mail |
| H | Đọc mail |
| I | AFFILIATE NETWORK |
| J | CONTACT EMAIL |
| K | Thiếu field nào |
| L | Thiếu field quan trọng? |
| M | Trạng thái Bồ Câu |
| N | Ngày Bồ Câu Gửi |
| O | Ghi chú handoff |

### `research forex`
- Role: Forex research scoring and routing tab.
- Existing columns: `37`
| Column | Name |
|---|---|
| A | Ngày research |
| B | Network |
| C | Domain dự án |
| D | Từ khóa brand duy nhất |
| E | Advertiser |
| F | Link Advertiser |
| G | Link Ads |
| H | Start_Run |
| I | Last_Seen / |
| J | Tín hiệu bất thường |
| K | Quốc gia chạy / ( trang minh bạch ) |
| L | Traffic |
| M | Traffic hàng tháng |
| N | Xu hướng traffic theo tháng |
| O | Traffic_Trend / ( 28 ngày ) |
| P | Traffic_Trend / ( 3 Tháng ) |
| Q | Quốc Gia Ưu Tiên |
| R | Quốc Gia Tiềm Năng |
| S | Change Trending / ( % ) |
| T | Tỷ lệ thoát / (%) |
| U | Thời gian truy cập trung bình |
| V | Số trang xem mỗi phiên |
| W | % traffic từ search / |
| X | Tỷ lệ organic/paid / |
| Y | Top Keyword #1 |
| Z | Đối thủ cạnh tranh #10 |
| AA | Lượt tìm kiếm trung bình / tháng |
| AB | Biến động 3 tháng |
| AC | Biến động theo năm |
| AD | CPC thấp nhất / ( đầu trang ) |
| AE | CPC cao nhất / ( đầu trang ) |
| AF | Google Trends |
| AG | Đánh giá từ nguồn chính |
| AH | Review / community / nguồn ngoài |
| AI | Kết Luận |
| AJ | Điểm |
| AK | Next_Tab |

### `win forex`
- Role: Forex strong-go destination tab.
- Existing columns: `10`
| Column | Name |
|---|---|
| A | Nguồn |
| B | Domain dự án |
| C | Tên brand |
| D | Điểm |
| E | Kết luận |
| F | Ngày vào |
| G | Lý do win |
| H | Ghi chú / compliance |
| I | Link / file DOCX campaign |
| J | Biến thể ads |

### `forex tiềm năng`
- Role: Forex potential destination tab.
- Existing columns: `10`
| Column | Name |
|---|---|
| A | Nguồn |
| B | Domain dự án |
| C | Tên brand |
| D | Điểm |
| E | Kết luận |
| F | Ngày vào |
| G | Lý do tiềm năng |
| H | Ghi chú / compliance |
| I | Link / file DOCX campaign |
| J | Biến thể ads |

### `ZZ_HELPER_RESEARCH_SACH`
- Role: Enum/helper values for validation and dropdowns.
- Existing columns: `10`
| Column | Name |
|---|---|
| A | QUA_PAY_VALUES |
| B | YESNO_VALUES |
| C | TRANGTHAI_CHAY_VALUES |
| D | DAUHIEU_BATTHUONG_VALUES |
| E | TRANGTHAI_THEODOI_VALUES |
| F | HANHDONG_VALUES |
| G | THIEU_FIELD_VALUES |
| H | BOCAU_STATUS_VALUES |
| I | TAB_NGUON_VALUES |
| J | LOAI_PHATHIEN_VALUES |

## 5) Standard enum values
Use these lists for validation and controlled dropdowns:
- `QUA_PAY_VALUES`: Đã qua pay, Chưa qua pay, Không rõ
- `YESNO_VALUES`: TRUE, FALSE
- `TRANGTHAI_CHAY_VALUES`: Đang chạy liên tục, Đang chạy lại, Đã dừng trước pay, Đã dừng sau pay, Không rõ
- `DAUHIEU_BATTHUONG_VALUES`: Chạy xuyên qua pay, Dừng rồi chạy lại qua pay, Dừng trước pay, Không bất thường rõ, Cần theo dõi thêm
- `TRANGTHAI_THEODOI_VALUES`: Mới phát hiện, Đang theo dõi, Đủ điều kiện lên Tab 3, Chưa đủ điều kiện, Đã chuyển Tab 3, Loại
- `HANHDONG_VALUES`: Chờ duyệt, Theo dõi tiếp, Đã lên camp, Chưa lên camp, Giữ để soi tiếp, Loại
- `THIEU_FIELD_VALUES`: TRUE, FALSE
- `BOCAU_STATUS_VALUES`: Chưa gửi Bồ Câu, Chuột đã đẩy, Bồ Câu đang xử lý, Bồ Câu đã điền, Đã cập nhật lại cho Chuột
- `TAB_NGUON_VALUES`: TAB_1, TAB_2
- `LOAI_PHATHIEN_VALUES`: Advertiser mới, Project mới, Đối thủ mới, Link minh bạch mới, Record payout mới, Commission mới, Khác