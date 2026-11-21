# Cấu trúc dự án

## Hiện có

```text
.
├── VER1.ipynb, VER4.ipynb, VER5.ipynb, VER9.ipynb
├── code_moi_test.ipynb, test-code-ten-hoa-chuannn.ipynb
├── tên_chuẩn.xlsx
├── Oxford102_TN*.zip, TN1_*.zip, TN2_*.zip
├── RQ3_CONFUSION_MATRIX_*.zip, TN4_*.zip
├── 40_BaoCaoKLTN_DinhThiKimLien_NguyenThiKieuAnh_18-11-2026.docx
├── ket_qua_doi_chieu_m2/
├── QUY_TAC_VIET_BAO_CAO.md
├── README.md, PROJECT_STRUCTURE.md, DEVELOPMENT_RULES.md, AGENTS.md
└── docs/
    └── IMPLEMENTATION_PLAN.md
```

- Các notebook `VER*` chứa mã thực nghiệm qua nhiều phiên bản. [VER9.ipynb](VER9.ipynb) có mã chia phân tầng, tiền xử lý và Grad-CAM. Nhóm cần xác nhận notebook và nhóm ô chính thức của từng thí nghiệm.
- [code_moi_test.ipynb](code_moi_test.ipynb) chứa mã đo suy luận CPU và phân tích dự đoán. [test-code-ten-hoa-chuannn.ipynb](test-code-ten-hoa-chuannn.ipynb) đối chiếu tên hoa, các bảng kết quả theo lớp và ảnh mẫu. Ô vẽ Recall đã sửa lỗi đọc cột cũ.
- [Bảng tên hoa](tên_chuẩn.xlsx) có 102 dòng. Để tra tên, đổi chỉ số đầu ra M2 sang mã Oxford qua `ClassLabel.names[class_id]` của nguồn thực nghiệm, rồi tra theo cột **Mã Oxford**. Ví dụ, chỉ số đầu ra 28 là mã Oxford 32 (Thanh trúc). Cột `original_label` trong manifest là chỉ số nguồn cộng 1. Cột `Class ID` trong Excel đánh số theo thứ tự mã Oxford.
- Thư mục `ket_qua_doi_chieu_m2/` lưu ảnh phục vụ rà soát. Tệp có hậu tố `SAI_ANH_XA` là kết quả từ phép tra sai và nằm ngoài bộ hình bàn giao.
- Xem [README](README.md) để mở bản báo cáo chính. Các tệp Word còn lại là những phiên bản trước.
- [Gói TN2](Oxford102_TN2_3SEEDS_FINAL_20261105_171638.zip) chứa `flower_experiment/split_seed42.npz` và `flower_experiment/manifest_seed42.csv`. Manifest ghi 6.551 ảnh Train, 819 Validation và 819 Test.
- [Gói TN3](Oxford102_TN3_FINAL_20261105_201311.zip) chứa trọng số FT3 cho ba seed. Notebook đối chiếu tham chiếu `TN3/TN3_FT3_seed42/selected_best.weights.h5` làm ứng viên demo.
- [TN1](TN1_ALL_RESULTS_FINAL_20261108_122604.zip) chứa kết quả so sánh mô hình và tệp dự đoán. [RQ3](RQ3_CONFUSION_MATRIX_FINAL_20261108_125321.zip), [Grad-CAM](TN4_GRADCAM_FINAL_20261108_130333.zip) và [OOD](TN4_STEP4_OOD_3SEEDS_FINAL_20261108_150845.zip) chứa đầu ra phân tích tương ứng. [Gói ảnh OOD](TN4_OOD_600_IMAGES_FINAL_20261108_143329.zip) chứa ảnh và bảng kê.

## Luồng dữ liệu

- **Thực nghiệm:** Ảnh và nhãn Oxford → chia phân tầng → tiền xử lý và huấn luyện → chọn checkpoint trên Validation → đánh giá trên Test → bảng, biểu đồ và báo cáo.
- **Demo hiện có:** Tải ảnh → kiểm tra và giải mã → tiền xử lý 224 × 224 theo M2 → suy luận → tính điểm, Top-5 và cảnh báo → tra tên bằng thứ tự lớp đã đối chiếu → hiển thị.

## Mã web và hiện vật mới

- `web/model.py` giữ kiến trúc M2 và tiền xử lý theo notebook. `web/inference.py` kiểm tra ảnh, suy luận, ánh xạ và cảnh báo. `web/app.py` cung cấp `/`, `/health`, `/predict`.
- `tools/prepare_demo.py` lấy checkpoint, nhãn và dữ liệu. `tools/calibrate_demo.py` xác minh Test và chọn ngưỡng ID Validation seed 42. `tools/calibrate_remaining.py` bổ sung ngưỡng hai seed còn lại.
- `tests/check_demo.py` kiểm thử HTTP. `tools/check_browser.mjs` dùng Chromium kiểm tra giao diện khi có Playwright trong runtime.
- `artifacts/` chứa model `.keras`, nhãn JSON, ngưỡng JSON và danh sách ClassLabel. `data/` chứa ảnh tái dựng, `outputs/g01_g10/` lưu bằng chứng kiểm chứng. Dữ liệu, hiện vật lớn, ảnh/PDF và logits tạm được bỏ qua khi đưa mã vào Git; JSON/CSV kết quả nhỏ vẫn có thể được quản lý cùng mã.

## Trách nhiệm các phần

| Vị trí hiện có | Trách nhiệm |
| --- | --- |
| `web/app.py` | Điểm vào Flask và xử lý yêu cầu. |
| `web/inference.py` | Nạp M2, tiền xử lý, tính điểm và ánh xạ nhãn. |
| `web/templates/`, `web/static/` | HTML, CSS và JavaScript cho giao diện. |
| `tests/` | Kiểm tra suy luận, tải ảnh và phản hồi web. |
| `web/app.py`, `web/inference.py` | Cấu hình giới hạn tệp, `FLOWER_PORT`, `FLOWER_ARTIFACTS`; chưa tách thêm mô-đun cấu hình. |
| `requirements.txt` | Phiên bản phụ thuộc đã cài cho demo. |
| `docs/` | Kế hoạch và tài liệu chi tiết của dự án. |

`tools/audit_existing_results.py` rà dHash và McNemar từ hiện vật đã lưu. `tools/write_g01_g10_report.py` tạo bản Word riêng bằng runtime tài liệu; không sửa tệp GVHD gốc. [Hồ sơ G01–G10](docs/KET_QUA_G01_G10.md) dẫn các kết quả và giới hạn của đợt này. `docs/NOI_DUNG_CHUONG_5_VA_KET_LUAN.md` là bản văn để đối chiếu; bảng và hình đầy đủ nằm trong Word.


## Cập nhật G24/P2 ngày 21/11/2026

Bản làm việc mới nhất là [Word 51](51_BaoCaoKLTN_RaSoat_P2.docx), kế thừa [Word 50](50_BaoCaoKLTN_HoanThien_G24.docx). PDF cuối có 168 trang, đã xem từng trang và kiểm đủ 51 REF/214 PAGEREF. Trạng thái **chờ nhóm nghiệm thu**. G24 còn mở một phần, G04 vẫn mở. Xem [kết quả G24](KET_QUA_HOAN_THIEN_G24.md) và [kết quả P2](KET_QUA_RA_SOAT_P2.md) để đọc bằng chứng và giới hạn. Hiện vật kiểm tra nằm trong outputs/g24_p2_review/, gồm 51_review_final.pdf và ảnh trong render51final/. G51–G113 tiếp tục theo đợt được nhóm giao sau. Các thí nghiệm tùy chọn vẫn tạm hoãn.
