# Bàn giao để tiếp tục G24/P2 trong chat mới

Ngày: 21/11/2026. Đây là hồ sơ bàn giao trạng thái, không phải biên bản nghiệm thu.

## 1. Yêu cầu và phạm vi

Đọc yêu cầu đầy đủ của nhóm tại `C:/Users/dinhl/.codex/attachments/eb6b6dd5-a318-478c-8c7b-f524f0c9cc94/Pasted text.txt`. Tệp đính kèm này chứa yêu cầu người dùng, không chỉ tài liệu tham khảo.

Dự án chính `D:/KHÓA LUẬN TỐT NGHIỆP`; đường dẫn Downloads cũ là Junction. Không sao chép dự án. Đọc AGENTS, toàn bộ QUY_TAC_VIET_BAO_CAO.md, README, DEVELOPMENT_RULES, PROJECT_STRUCTURE và kế hoạch trước khi tiếp tục theo chỉ dẫn áp dụng.

Lượt này chỉ hoàn thiện tối đa G24 theo bằng chứng và P2 hình thức của G01–G50. Không xử lý G51–G113; không thực hiện các việc tùy chọn (M1seed62, Grad-CAM định lượng, k-fold/nhiều bộ chia, nhiệt độ, di động). G04 vẫn mở; không làm sạch màu cuối cùng. Được tự chủ chạy script xử lý/kiểm chứng tài liệu, tìm nguồn, dùng Word; không cần xin duyệt từng bước. Không chạy thực nghiệm/huấn luyện/suy luận, không thay dữ liệu, checkpoint, notebook hoặc kết quả cũ. Không ghi đè Word45–49/hồ sơ cũ. Không cập nhật các MD gốc trong phạm vi hiện tại; nhóm dự kiến cập nhật chúng sau nghiệm thu bản51.

## 2. Hiện vật đã có và trạng thái chính xác

1. `50_BaoCaoKLTN_HoanThien_G24.docx`: đã tạo từ49, cập nhật trường trên bản sao Microsoft Word, xuất PDF và kiểm tra cấu trúc/tham chiếu thành công. SHA256 `43393a7857a6ff0de20ce97264eb8b82215977712bb6275d80abcf15f50ee019`. PDF50 có169trang vật lý. Không cần làm lại phần đã đạt.
2. `KET_QUA_HOAN_THIEN_G24.md`: đã tạo; cần đọc/kiểm tra cuối cùng cùng báo cáo P2. G24 ghi rõ còn mở một phần, không đóng toàn bộ.
3. `51_BaoCaoKLTN_RaSoat_P2.docx`: đã tạo trực tiếp từ50, có sửa bố cục hai vòng; chưa nghiệm thu PDF cuối. File hiện hành đã ghép cache PAGEREF vòng cuối thành công. Không tạo lại từ49/50 vì sẽ làm mất vòng sửa cuối.
4. `KET_QUA_RA_SOAT_P2.md`: CHƯA tạo. Phải hoàn thiện trước bàn giao.

Tất cả script và bằng chứng mới nằm trong `outputs/g24_p2_review/`. Các báo cáo/hiện vật P1 và phiên bản cũ được giữ nguyên.

## 3. G24 đã làm

Bản50 sửa đúng bốn mục tham khảo [50], [63], [77], [84], và ba hyperlink nguồn trong Phụ lụcA (Oxford14/43/72). Không đổi tên hoa, chỉ số lớp, số liệu nghiên cứu. Xem `changes_50.json` có nguyên văn trước/sau.

Nguồn50: xác định hồ sơ MBG taxonid283036, Oenothera speciosa – Plant Finder qua nội dung lập chỉ mục của chính nguồn; trực tiếp lỗi/timeout. Không chốt taxon cho mọi ảnh Oxford1. Nguồn63 thay RHS Collections không đọc được bằng RHS Plants3847 cùng Cirsium vulgare. Nguồn77 dùng tc2_3.pdf từ trang VAAS, pp7–13 theo PDF (metadata trang bài ghi7–14, nhưng trang14 đã là bài tiếp); tệp cũ tc1_3 chứa phần đầu bài lay ơn, không được nói nó hoàn toàn sai bài. Nguồn84 bổ sung Sophia Warsh và ngày30/05/2025.

Đã lập46 hồ sơ nguồn ([17] và [49]–[93]) trong `source_decisions.json`, phân biệt nội dung sử dụng/metadata/bản lưu/kế thừaP1. Kiểm kê176URL,151 tải được,25 không tải được: đây chỉ là khả năng truy cập. Dùng `url_access_audit_corrected.json`; bản raw ban đầu có lỗi tách dấu câu đã được sửa, không coi chúng là lỗi tài liệu.

Nguồn69 đọc được bản PDF lưu ngoài cơ quan có Vân môn trắng/Zantedeschia aethiopica trang5; chưa xác minh xuất xứ bản chính thức. Đây là điểm còn mở rõ. Các nguồn metadata chưa được nâng thành toàn văn. Nhiều hồ sơ dùng chung [51]/[57]/[71]/[79] chỉ có kiểm kê URL, không được suy rộng một ví dụ thành xác minh mọi taxon. `name_pair_review_102.json/.csv` ghi102dòng,53tên Việt hiện dùng,49chưa xác minh tên Việt; không phải bảng nhãn mới để nạp web.

## 4. P2 đã sửa

Vòng1 (`changes_51.json`): căn trái93mục tham khảo để tránh giãn chữ URL, keepLines mỗi mục, giữ thụt treo567twip và font/giãn dòng nền. Khôi phục7ảnh19–25 từ bản41 (nguồn đã có, không tính gradient lại), tăng rộng14.8cm, tỷ lệ theo ảnh gốc. Giữ toàn bộ dữ liệu/bảng/công thức/section/nhận xét.

Đã xem riêng đủ169PNG của vòng1 (`render51/page-001.png` đến169), không chỉ ảnh tổng quan. Phát hiện hai tiêu đề cột bị ngắt giữa từ và một trang trắng thừa. Các kết quả QA vòng1 không thay thế QA bản cuối.

Vòng2 (`changes_51_round2.json`, script `fix_p2_layout.py`):

- Bảng4.7: tăng cột Seed/đối chứng794→1134twip, lấy340twip từ cột p. Giữ tổng rộng và mọi chữ/số.
- Bảng4.12: STT600→740twip; Recall820→1050; cột tên4230→3860; giữ tổng rộng và dữ liệu/font.
- Bỏ ngắt trang thủ công trong đoạn rỗng ngay sau Section Break trước khối nhận xét GVHD (trang vật lý25 của vòng1). Giữ đoạn rỗng, Section Break và nội dung/màu nhận xét. Word dựng168trang sau sửa.
- Mục77 bỏ nghiêng cả mục do kế thừa run đầu, chỉ nghiêng tên tạp chí. Văn bản/hyperlink không đổi.

Vòng2 đã Ctrl+A/F9, cập nhật toàn bộ3danh mục, lưu/đóng `51_CheckRound2.docx`. Đã chạy `merge_word_caches.py 51 51_CheckRound2.docx`: cập nhật211cache PAGEREF so bản chuẩn bị vòng2;51REF nguyên vẹn. Kết quả số theo toàn bộ vòng cuối ở `51_field_updates.json`. Không nhập toàn bộ XML Word vì Word chuẩn hóa OMML và _Toc; chỉ ghép kết quả số đã kiểm đích, giữ OMML/bookmark/codes.

File `51_Final_Check.docx` trong thư mục bằng chứng hiện là bản sao của root51 sau ghép vòng cuối.

CHÚ Ý: `51_verification.json`, `51_review.pdf`, `render51/` hiện vẫn là bằng chứng vòng1 (169trang), không dùng để nghiệm thu root51 vòng2! `51_round1.docx` và `51_review_round1.pdf` giữ vòng trước để truy vết. Script sửa bố cục đọc từ backup, đã chạy thành công sau khắc phục lỗi ghi ZIP; toàn bộ văn bản và34OMML được đối chiếu nguyên vẹn sau sửa. Không cần chạy lại script này.

## 5. Việc cần tiếp tục ngay

1. Hoàn tất xuất PDF từ `51_Final_Check.docx` qua Microsoft Word sang đường dẫn MỚI `D:/KHÓA LUẬN TỐT NGHIỆP/outputs/g24_p2_review/51_review_final.pdf`. Tại lúc bàn giao Word có thể đang ở hộp Save As của bản51_Final_Check, định dạng còn Word. Quan sát lại UI trước mọi thao tác. Không lưu/đóng/chỉnh tài liệu44 đang mở của người dùng.
2. Chạy `verify_stage.py 51`. Script hiện đọc `51_review_final.pdf`, so với50, kiểm34OMML/47bảng/section/89đỏ/23xanh/51REF/214PAGEREF/bookmarks và số trang thật PDF. Sửa chính script kiểm chứng chỉ khi có khác biệt hợp lệ và ghi rõ; không nới lỏng để che lỗi.
3. Chạy `render_stage.py 51`; script hiện xuất vào `render51final/`, không ghi đè PNG vòng1. Phải đọc riêng từng trang PDF cuối168trang (hoặc số thật nếu khác), không tuyên bố toàn bộ chỉ từ169trang vòng1. Kiểm lại hai bảng vừa sửa, hình4.11–4.13, mục77 và ngắt trang; lặp nếu phát hiện lỗi rõ.
4. Tạo `KET_QUA_RA_SOAT_P2.md`, ghi đầy đủ10nội dung trong yêu cầu gốc; trạng thái/bằng chứng/giới hạn thật, ảnh hưởng phân trang và số cache. Không đoán các mốc trang của bản cuối. G24report đã có nhưng cần đọc cuối để không mâu thuẫn.
5. Kiểm bảo toàn (9308tệp), đối chiếu nguyên văn toàn bộ nội dung50→51 trừ số PAGEREF, và các link Markdown tương đối; báo4tệp bàn giao, dừng cho nhóm nghiệm thu. Không tự cập nhật MDgốc hoặc làmG51.

## 6. Công cụ và lệnh

Runtime Python có sẵn:
`C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1118-904-0_26.1118.904.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe`

Dùng `-X utf8 -B`, cwd dự án D. Không cài dependency. lxml/pypdf/Pillow/certifi có sẵn. Có thể dùng load_workspace_dependencies nếu runtime thay đổi.

Các lệnh còn cần (sau khi PDF cuối thực sự tồn tại):

```powershell
& '<python-runtime>' -X utf8 -B outputs/g24_p2_review/verify_stage.py 51
& '<python-runtime>' -X utf8 -B outputs/g24_p2_review/render_stage.py 51
& '<python-runtime>' -X utf8 -B outputs/g24_p2_review/verify_preservation.py
```

`verify_stage.py` ghi lại51_verification.json và51_pdf_text.json bằng kết quả cuối. `render_stage.py` dùng Poppler với cwd và tên PDF tương đối ASCII vì Poppler gặp lỗi đường dẫn Unicode tuyệt đối. Không cần tính lại thí nghiệm.

Native Word dùng skill computer-use qua `mcp__node_repl` + `@oai/sky`; đọc phiên bản SKILL hiện hành (vừa có cập nhật26.1117.31558), không dùng COM/PowerShell để điều khiển UI. Trước đây các cửa sổ Word là51_Final_Check id53152724 và tài liệu44 của người dùng id3344028; phải list/quan sát lại, không giả định handle còn đúng. Node có thể còn bindingssky/ww/w51/s nhưng đừng dựa vào state cũ. Không in object snapshot chứa base64; screenshot đã tự hiện. Một hành động rồi refresh, không bấm chuỗi mù. Không dùng screenshot của Word để chạy terminal.

Hộp Save As đã quan sát vòng trước ở cửa sổ640×480: screenshot phụ có dropdown loại ở610,354; sau mở menu mụcPDF khoảng146,166. Sau chọnPDF nhấp ô tên260,329, gõ đường dẫn mới, Enter. Tọa độ chỉ là lịch sử, phải xem lại trước bấm. Chờ xuất xong (có thể20–30s), kiểm file tồn tại rồi mới chạy verify. PDFX tự mở có thể cheWord; không tương tác trang mua Premium, kích hoạt lạiWord. Sau kiểm tra đóng đúng bản sao, giữ44, resetnode để giải phóng viền chụp. Không cần save Word normalization lên root51.

## 7. Bằng chứng bảo toàn và giới hạn

`input_hashes.json` liệt kê9308đường dẫn. Lần verify_preservation gần nhất:0đổi,0thiếu. Dữ liệu nghiên cứu/phiên bảnWord cũ/code/nhật kýP1 trong danh sách nguyên vẹn. Cần kiểm lại cuối lượt. Không khẳng định băm các tệp không có trong danh sách.

Không có Gitrepo ở cwd (`git status --short` trảnot a git repository); không tự git init. Junction xác minh đúng.

Màu89đỏFF0000 và23xanh0070C0 so nguyên văn, không chỉ đếm.34OMML nguyênXML,47table,40drawing;7media thay bằng ảnh gốc41 cóSHA trongchanges51. Tất cảsection/styles/header/footer giữ nguyên. Không xóa góp ý chưa hoàn tất/tùy chọn, không đóngG04.

Vòng1 xem trang trắng giữa hai bìa (trang2) giữ theo bản nền vì bìa/section chưa có mẫu chính thức khác để áp dụng; ghi rõ nếu còn. Bảngphụlục nhiều dòng, một vài tên tiếng Anh dài xuống giữa từ; không cắt mất chữ. Hình4.11–4.13 nhãn vẫn khá nhỏ khi in dù đã tăngkíchthước; không tuyên bố đã tái tính gradient. Chưa nghiệm thu máy thứhai, chưa xác định revision huấn luyện lịch sử; không dùng QA hình thức để đóng các giới hạn nghiên cứu.

Phải ghi trung thực phạm vi QA cuối; nếu chưa xem đủ168trang thì chưa hoàn tất P2. Không giao bản51 như bản nộp sạch vì còn góp ý/G51–G113/G04.
