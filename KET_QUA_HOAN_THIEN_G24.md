# Kết quả hoàn thiện G24 trong phạm vi bằng chứng có thể xác minh

Ngày rà soát: 21/11/2026. Bản nền: `49_BaoCaoKLTN_KhacPhuc_P1.docx`. Bản kết quả: [50_BaoCaoKLTN_HoanThien_G24.docx](50_BaoCaoKLTN_HoanThien_G24.docx).

**Trạng thái: đã bổ sung kiểm chứng và sửa phần có căn cứ; G24 vẫn mở một phần.** Không coi việc có URL hoặc HTTP 200 là đã xác minh toàn văn. G04 tiếp tục mở. Hồ sơ này bổ sung P1, không thay thế hoặc ghi đè nhật ký cũ.

## 1. Phạm vi và cách đối chiếu

Đã đọc hồ sơ P1, các kiểm kê nguồn và trích dẫn đã có; ưu tiên [17], [49]–[93] và nguồn tên Việt trong Phụ lục A. Không chuẩn hóa lại toàn bộ 93 mục. Đối chiếu thông tin thư mục, đoạn hoặc bảng dùng để dẫn tên, tính truy cập của URL. Mức “đối chiếu nội dung” chỉ xác nhận đoạn/bảng đã sử dụng, không phải đọc và thẩm định mọi trang của từng nghiên cứu.

Nguồn trong Phụ lục A hỗ trợ đối chiếu tên; không chứng minh định danh từng ảnh Oxford. Thứ tự nhãn của checkpoint vẫn lấy từ hồ sơ Hugging Face đã đối chiếu, không lấy quy tắc Oxford trừ 1 hoặc thứ tự TFDS để thay thế.

## 2. Những nội dung đã sửa trong bản 50

| Vị trí | Trước | Sau và căn cứ |
| --- | --- | --- |
| TLTK [50] | Tiêu đề chung “Plant Finder” | Ghi hồ sơ “Oenothera speciosa – Plant Finder”; giữ URL taxonid=283036. Định danh qua nội dung lập chỉ mục của chính MBG; truy cập trực tiếp vẫn lỗi/timeout. Không đổi tên Oxford 1. |
| TLTK [63] | RHS Digital Collections không đọc được | Dùng hồ sơ chính thức RHS Plants 3847, Cirsium vulgare – spear thistle, cùng taxon; giữ số [63]. |
| TLTK [77] | tc1_3.pdf chỉ chứa phần đầu bài lay ơn ở trang cuối | Đổi sang tc2_3.pdf từ nút tải trên trang VAAS; bổ sung pp. 7–13 theo PDF đầy đủ. Metadata trang bài ghi 7–14, nhưng trang in 14 đã mở bài khác. Giữ tác giả, năm 2021. |
| TLTK [84] | Chỉ ghi cơ quan | Bổ sung S. Warsh, UC Botanical Garden at Berkeley, ngày 30/05/2025 từ bài gốc. |
| Phụ lục A, Oxford 14 | Liên kết RHS Collections cũ | Đồng bộ RHS Plants mới của [63]; chỉ đổi nhãn nguồn, không đổi Cirsium vulgare. |
| Phụ lục A, Oxford 43 | Liên kết tc1_3.pdf | Đồng bộ tc2_3.pdf của [77]. |
| Phụ lục A, Oxford 72 | URL VAFS có dấu “...” không phải đường dẫn đầy đủ | Dùng URL tạp chí của [85] đã xác minh P1. Giữ nguyên tên Đỗ quyên và ánh xạ. |

Đối chiếu nguyên văn trước/sau và URL đầy đủ tại [changes_50.json](outputs/g24_p2_review/changes_50.json). Ngày truy cập của bốn mục chỉnh sửa ghi 21/11/2026; riêng [50] phải hiểu cùng giới hạn kiểm chứng nêu ở §4, không hiểu là đã tải toàn văn thành công.

## 3. Kiểm kê nguồn trọng tâm

Tổng cộng 46 mục ([17] và [49]–[93]). Phân bố: Đối chiếu nội dung sử dụng: 26; Thông tin thư mục qua nguồn chính được lập chỉ mục: 6; Kế thừa bằng chứng P1, phạm vi giới hạn: 13; Nội dung bản lưu ngoài cơ quan: 1.

| Nguồn | Mức bằng chứng | Kết quả đối chiếu và giới hạn |
| --- | --- | --- |
| [17] | Đối chiếu nội dung sử dụng | Danh mục TFDS đúng Oxford Flowers102; dùng đối chiếu dữ liệu, không dùng làm thứ tự checkpoint Hugging Face. |
| [49] | Đối chiếu nội dung sử dụng | Mã nguồn TFDS có _NAMES, pink primrose, garden phlox ở vị trí mã Oxford; không thay ClassLabel Hugging Face. |
| [50] | Thông tin thư mục qua nguồn chính được lập chỉ mục | Đúng taxonid283036, tiêu đề Oenothera speciosa – Plant Finder, mô tả common names pink evening primrose/pink ladies; trực tiếp502/timeout. Không đủ để định danh mọi ảnh Oxford1, giữ Chưa xác định trong Phụ lục A. |
| [51] | Kế thừa bằng chứng P1, phạm vi giới hạn | RHS Oenothera speciosa đã đối chiếu P1; các hồ sơ khác kiểm kê URL riêng, không suy rộng một ví dụ sang mọi taxon. |
| [52] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đã đọc nội dung nguồn lập chỉ mục Paphiopedilum micranthum / hard-leaved pocket orchid. |
| [53] | Đối chiếu nội dung sử dụng | Đã đọc đoạn Lan hài lá cứng/Paphiopedilum micranthum trong bài Viet Nam Creatures; hỗ trợ cặp tên, không định danh ảnh Oxford. |
| [54] | Đối chiếu nội dung sử dụng | PDF PPD Đan Mạch: Campanula medium/Hoa Chuông p2; Rosa/Hoa hồng, Euphorbia pulcherrima/Trạng nguyên p4; Adenium obesum/Hoa sứ p3. Không dùng mục Thanh trúc Phlox drummondi ở đây thay cho Phlox paniculata của nguồn Nhật. |
| [55] | Đối chiếu nội dung sử dụng | PDF 2018,16(4),291–300, Nguyễn Đức Huy/Nguyễn Thị Thanh Hồng/Bùi Phương Anh; Bảng5 trang298 có Đậu thơm/Lathyrus odoratus. Tiêu đề về rau diếp không có nghĩa không có cặp tên hoa này. |
| [56] | Đối chiếu nội dung sử dụng | Đối chiếu từng hồ sơ lập chỉ mục của BotanyVN: Calendula, Lilium lancifolium, Alpinia purpurata, Papaver rhoeas, Datura stramonium, Nelumbo nucifera, Anthurium, Aquilegia, Magnoliales có giải thích chi Magnolia, Bougainvillea, Camellia. Giữ đúng mức chi/bộ/loài và không xác nhận mọi taxon ảnh. Bổ sung: các trang BotanyVN đã tải trực tiếp trong kiểm kê URL; đã đọc trường tên Việt của các hồ sơ dùng, lưu text theo mã URL. |
| [57] | Đối chiếu nội dung sử dụng | Hồ sơ NParks Phalaenopsis amabilis đọc được; các liên kết NParks khác thuộc kiểm kê Phụ lục, chưa coi một hồ sơ đại diện cho tất cả. |
| [58] | Đối chiếu nội dung sử dụng | Danh mục công bố AGI2009 mục14 ghi Lan Hồ điệp HL3 (Phalaenopsis amabilis Stockhon); đây là danh mục công trình, không phải toàn văn bài gốc. |
| [59] | Đối chiếu nội dung sử dụng | PDF PPD Nhật: Phlox paniculata/Thanh trúc p6; Cosmos bipinnatus/Sao nhái p6; Strelitzia reginae/Thiên điểu p6; Viola tricolor/Hoa Bướm p3; Rudbeckia hirta/Cúc kim quang p4. |
| [60] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đối chiếu trang UMP Aconitum/Ô đầu qua nội dung nguồn chính được lập chỉ mục; không sử dụng thông tin điều trị. |
| [61] | Đối chiếu nội dung sử dụng | PDF PPD Hàn Quốc p3 ghi Mõm sói/Antirrhinum majus. |
| [62] | Đối chiếu nội dung sử dụng | Đã đọc năm hồ sơ cụ thể: Tussilago farfara/Khoản đông hoa; Taraxacum officinale/Bồ công anh thấp; Nasturtium officinale/Cải xoong; Digitalis purpurea/Dương địa hoàng; Belamcanda chinensis/Rẻ quạt-Xạ can. Không tiếp nhận các khẳng định y học. |
| [63] | Đối chiếu nội dung sử dụng | RHS Digital Collections cũ không đọc được (cache miss/403). Hồ sơ chính thức RHS Plants3847 đọc được, đúng Cirsium vulgare/spear thistle. |
| [64] | Đối chiếu nội dung sử dụng | iFlora Trollius europaeus L., Globeflower; giữ Phụ lục ở cấp Trollius spp., không suy rộng một loài cho cả lớp. |
| [65] | Đối chiếu nội dung sử dụng | Đã tải PDF gốc8trang, xác minh tác giả Phạm Thị Thanh Mai,230(01),404–411; bảng danh lục mục11 p406 ghi Echinacea purpurea/Cúc tím. PDF ghi online18/12/2024 trong số230(01); giữ năm số2025 của bản nền, ghi khác biệt ngày online, không tự sửa lịch sử. |
| [66] | Đối chiếu nội dung sử dụng | PDF PPD Hà Lan: Atiso/Cynara scolymus p1; Dianthus barbatus và D.caryophyllus/Cẩm chướng p2; Petunia/Dạ yến thảo p2; Alstroemeria hybrids/Thủy tiên p4. Giữ phân biệt Thủy tiên (Alstroemeria) với Narcissus. |
| [67] | Đối chiếu nội dung sử dụng | PDF VNUA22(10),1323–1336,2024; Đỗ Văn Hải/Hoàng Văn Hùng/Đàm Thị Hạnh; Cát cánh/Platycodon grandiflorus ở tóm tắt p1323. |
| [68] | Đối chiếu nội dung sử dụng | Garden Explorer taxon21493 là Zantedeschia aethiopica, Giant White Arum Lily; đúng đối tượng tra tên Anh. |
| [69] | Nội dung bản lưu ngoài cơ quan | Bản PDF lưu tại hocxuatnhapkhau.com đọc được, p5 có Vân môn trắng/Zantedeschia aethiopica. Chưa xác nhận bản gốc trên miền PPD; không tự thay URL bằng địa chỉ đoán không mở được. |
| [70] | Thông tin thư mục qua nguồn chính được lập chỉ mục | Kew Fire lily chỉ Cyrtanthus ventricosus; tên thông dụng có thể đa nghĩa, giữ Oxford21 chưa chốt, không tự gán theo Kew. |
| [71] | Đối chiếu nội dung sử dụng | NC State Celosia argentea có Prince of Wales Feather; các hồ sơ khác phải kiểm riêng, không dùng thay cho bằng chứng định danh ảnh Oxford. |
| [72] | Thông tin thư mục qua nguồn chính được lập chỉ mục | Kew MPNS prince of wales feathers dẫn Amaranthus hybridus, khác Celosia ở NC State. Giữ trạng thái Chưa xác định của Oxford27, ghi nhận bất đồng nguồn. |
| [73] | Đối chiếu nội dung sử dụng | KPU/eral ghi Eryngium alpinum và alpine sea holly, phù hợp hồ sơ dùng. |
| [74] | Đối chiếu nội dung sử dụng | PDF VAFS2015 số2,3769–3774, Võ Minh Sơn/Phạm Hồng Ban/Lê Thị Hương. Danh lục mục20 p3771: Curcuma alismatifolia/Nghệ lá từ cô. Tiêu đề metadata của PDF không khớp trang đầu nhưng nội dung trang đầu xác định đúng bài. |
| [75] | Đối chiếu nội dung sử dụng | PDF PPD Úc p3 có Đồng tiền/Gerbera jamesonii. |
| [76] | Thông tin thư mục qua nguồn chính được lập chỉ mục | Trang Đỗ Tất Lợi được lập chỉ mục ghi Thủy tiên/Narcissus tazetta; giữ bảng ở cấp Narcissus spp., không bổ sung tên Việt cho toàn lớp khi chưa chốt. |
| [77] | Đối chiếu nội dung sử dụng | Trang bài VAAS xác nhận bốn tác giả, số05(126)2021. Tệp cũ tc1_3.pdf chỉ chứa phần đầu bài lay ơn trên trang cuối. Liên kết Tải về dẫn tc2_3.pdf; bài nằm ở trang in7–13, trang14 đã mở bài đậu nành; metadata trang bài ghi7–14. |
| [78] | Đối chiếu nội dung sử dụng | Đã tải PDF Floricode248trang (29-10-2024); p102 có code17897 Eustoma russellianum 'Bolero Deep Blue'. Đây là danh mục sản phẩm/giống, không phải bài báo hoặc bằng chứng định danh tất cả ảnh. |
| [79] | Đối chiếu nội dung sử dụng | POWO283703-1 là Erysimum × cheiri (L.) Crantz, hybrid accepted; các hồ sơ chi khác được kiểm kê riêng trong Phụ lục. |
| [80] | Thông tin thư mục qua nguồn chính được lập chỉ mục | Hồ sơ2723 của Kiểm lâm AG ghi Cúc Vạn thọ/Tagetes erecta L., dẫn Võ Văn Chi1991p178, người sưu tầm Bành Thanh Hùng. Không tự đổi Tagetes spp. thành một loài. |
| [81] | Thông tin thư mục qua nguồn chính được lập chỉ mục | Đúng hồ sơ DLU1301 Primula cardioeides W.W.Sm.&H.R.Fletcher1942, tên Anh thảo; giữ Primula spp. chưa xác minh tên Việt cho cả lớp. |
| [82] | Kế thừa bằng chứng P1, phạm vi giới hạn | Kế thừa P1: PDF VNUA22(2),158–167,2024, Đinh Thái Hoàng/Nguyễn Thị Thanh Hải, Hướng dương/Helianthus annuus. |
| [83] | Kế thừa bằng chứng P1, phạm vi giới hạn | Kế thừa P1: bản tóm tắt khóa luận Phùng Thị Thanh Mai2017, dùng đối chiếu Phong lữ thảo/Pelargonium. |
| [84] | Đối chiếu nội dung sử dụng | Trang UC Berkeley ghi Sophia Warsh,30/05/2025, Shrubby Poppies in California; đoạn đầu nêu Eschscholzia californica. Không suy rộng bài này để chốt tree poppy. |
| [85] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đã xác minh PDF tạp chí no2,3334–3342,2014, Nông Văn Duy và cs.; Rhododendron/Đỗ quyên ở cấp chi. |
| [86] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đã đối chiếu PDF/bảng4: Nymphaea/chi Súng; giữ DOI/năm/tác giả đã kiểm. |
| [87] | Đối chiếu nội dung sử dụng | VNUA20(4),425–435,2022; p425 ghi trực tiếp Chi Lạc tiên Passiflora thuộc họ Lạc tiên Passifloraceae. Bản văn PDF bị mã hóa dấu tiếng Việt, đã đối chiếu đúng đoạn, không đổi taxon hoặc tên. |
| [88] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đã đọc nguồn Khoa Dược TDTU: Đại/Sứ và Plumeria rubra. |
| [89] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 xác minh Trần Thị Ngọc Hải,no18,44–57,2022; tiêu đề nói chi Dâm bụt Hibiscus. |
| [90] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 xác minh bốn tác giả,no33,21–28,2014; dùng Canna/Dong riềng ở đúng phạm vi. |
| [91] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đọc hồ sơ đề tài VNUA4923, chi lan huệ/Hippeastrum; không lấy2011–2014 của đề tài thành năm xuất bản. |
| [92] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đọc hồ sơ chính DLU1330 qua nội dung lập chỉ mục: Ruellia simplex/Chiều tím. |
| [93] | Kế thừa bằng chứng P1, phạm vi giới hạn | P1 đọc bản quét sách2005, Nguyễn Văn Đàn/Vũ Xuân Quang/Ngô Ngọc Khuyến; mục p172 có Mỹ châu Lăng tiêu/Campsis radicans. Không sử dụng nội dung điều trị. |

Hồ sơ máy đọc: [source_decisions.json](outputs/g24_p2_review/source_decisions.json). Cột `action` trong JSON là hướng xử lý; chỉ bảy thay đổi được liệt kê tại §2 và changes_50.json là đã áp dụng. Ví dụ đề xuất làm rõ tiêu đề [80] chưa áp dụng vì mới đối chiếu metadata.

### Kiểm kê URL

Đã kiểm kê 176 URL duy nhất từ nguồn trọng tâm và các liên kết Phụ lục A: 151 tải được, 25 không tải được bằng trình tải trực tiếp tại thời điểm kiểm tra. Đây là kiểm tra truy cập, không phải 151 nguồn đã được xác nhận học thuật. Một số trang có nội dung qua công cụ web nhưng trình tải bị 403 hoặc timeout. Không suy ra “nguồn sai” chỉ từ lỗi truy cập.

Kết quả dùng chính thức: [url_access_audit_corrected.json](outputs/g24_p2_review/url_access_audit_corrected.json). Bản raw ban đầu còn địa chỉ kèm dấu chấm phẩy của văn bản; đã sửa bộ tách URL và giữ raw để truy vết. Không coi các URL tách sai là lỗi của báo cáo. Nội dung HTML tải được lưu tại `outputs/g24_p2_review/url_audit/`.

## 4. Những nguồn hoặc mức kiểm chứng còn mở

| Nguồn/phạm vi | Đã biết | Phần chưa thể nghiệm thu | Hướng tiếp theo |
| --- | --- | --- | --- |
| [50] MBG | Xác định đúng hồ sơ taxonid283036 qua nguồn chính được lập chỉ mục | Chưa đọc trực tiếp toàn bộ hồ sơ; chưa có căn cứ chốt taxon cho mọi ảnh Oxford1 | Khi nguồn mở lại, lưu hồ sơ chính thức và đối chiếu nội dung; giữ trạng thái chưa xác định trong bảng. |
| [69] | PDF bản lưu có Vân môn trắng / Zantedeschia aethiopica ở trang5 | Chưa xác nhận bản phát hành gốc và phiên bản trên miền cơ quan; đây là điểm nguồn gốc còn mở rõ nhất | Tìm bản lưu cơ quan hoặc văn bản có thông tin phát hành đối chiếu được; không dùng URL đoán. |
| [70], [72], [76], [80], [81] | Đã xác minh thông tin/đoạn lập chỉ mục của nguồn chính | Chưa xác nhận trực tiếp toàn văn ở lượt này | Giữ mức metadata, không nâng thành toàn văn. [72] và [71] dùng cùng tên thường cho taxon khác nhau nên không tự chốt Oxford27. |
| [51], [52], [60], [82], [83], [85], [86], [88]–[93] | Có bằng chứng P1 trong phạm vi đã ghi ở bảng §3 | Không tái xác minh toàn văn mọi tài liệu trong lượt này; [92] là metadata nguồn chính, không phải bản toàn văn | Đọc theo hồ sơ P1 và từng nguồn cụ thể khi cần đóng yêu cầu còn thiếu. |
| Các hồ sơ dùng chung số [51], [57], [71], [79] | Đã kiểm kê URL; có những hồ sơ đại diện được đọc | Không được suy rộng một hồ sơ đã đọc thành đã thẩm định toàn bộ hồ sơ/taxon | Kiểm chứng riêng các hàng chưa có đoạn đối chiếu cụ thể nếu cần chốt tên. |
| Các nguồn ngoài nhóm trọng tâm | Giữ chuẩn hóa và bằng chứng P1 | Không tuyên bố đã mở lại toàn bộ [1]–[93] trong lượt này | Không sửa thông tin đã đạt chỉ vì khác hiển thị. |

Một số nguồn không tải được hiện tại ([89] URL trả404, một số Kew403, DLU/nguồn sách gặp giới hạn mạng hoặc TLS) vẫn có bằng chứng P1 hoặc nội dung nguồn chính được lập chỉ mục. Chưa thay URL bằng địa chỉ không xác minh, chưa hạ hoặc nâng mức bằng chứng chỉ dựa trên trạng thái HTTP.

## 5. Đối chiếu 102 dòng tên hoa

Đã lập hồ sơ từng dòng Oxford1–102, giữ đủ chỉ số mô hình và tên nguồn. Có 53 dòng đang dùng tên Việt và 49 dòng chưa xác minh tên Việt (42 dùng tên khoa học, 7 dùng tiếng Anh). Không thêm tên Việt cho 49 dòng này, không đổi ánh xạ checkpoint.

Chi tiết 102 dòng: [JSON](outputs/g24_p2_review/name_pair_review_102.json), [CSV](outputs/g24_p2_review/name_pair_review_102.csv). Cột khoa học trích từ Word gồm cả nhãn nguồn đính kèm; đây là bản trích chứng cứ, không phải bảng nhãn mới để nạp vào web. Những cặp tên có đoạn/bảng hỗ trợ được ghi vị trí riêng. Oxford20 vẫn phụ thuộc xuất xứ [69]; Oxford98 dựa trên metadata DLU đã kiểm P1. Không coi 53 tên là đã định danh mọi ảnh.

Ví dụ quan trọng: nguồn PPD Nhật có Thanh trúc / Phlox paniculata ở trang6; nguồn Đan Mạch có Thanh trúc / Phlox drummondi nhưng không được dùng để thay taxon của Oxford32. Atisô / Cynara scolymus nằm ở nguồn PPD Hà Lan; không đổi số nhãn chỉ vì trùng tên thông dụng.

## 6. Màu góp ý và công việc tùy chọn

Giữ nguyên chính xác nội dung 89 đoạn có đỏ FF0000 và 23 đoạn có xanh0070C0 từ bản49, không chỉ giữ số lượng. Không xóa góp ý G24 khi yêu cầu nguồn còn mở. Không chuyển xanh sang đen, không làm sạch khối nhận xét GVHD. Không coi chữ đỏ còn hiện là bằng chứng nội dung chưa từng được sửa; trạng thái phải theo hồ sơ đối chiếu.

G04 mở một phần. Các việc tùy chọn vẫn tạm hoãn: M1seed62, Grad-CAM định lượng, k-fold/nhiều bộ chia, hiệu chỉnh nhiệt độ, triển khai di động. Chưa làm G51–G113.

## 7. Bảng, hình, công thức và tham chiếu của bản 50

Giữ 47 bảng, 34 công thức OMML nguyên XML và toàn bộ media; không thay bảng ánh xạ hoặc số liệu. Bản50 mở bản sao trong Microsoft Word, Ctrl+A/F9 và cập nhật toàn bộ ba danh mục. Chỉ ghép kết quả số PAGEREF đã xác minh về tài liệu giữ cấu trúc gốc; không nhập toàn bộ XML do Word chuẩn hóa.

Kết quả: 51 REF giữ nguyên; 214 PAGEREF đều khớp đích và số trang thật trong PDF169trang. Không bookmark thiếu, trường khóa tạm, kết quả rỗng hoặc hyperlink nội bộ mất đích. Không thấy chuỗi thông báo lỗi tham chiếu trong PDF. Ba số La Mã đầu mục lục: xv/xviii/xx; Phụ lụcA và BảngA.1:126. Không thay REF/PAGEREF/SEQ bằng chữ tĩnh.

Kiểm tra trực quan riêng bản50 tại các trang có thay đổi nguồn; việc nghiệm thu toàn bộ hình thức được ghi riêng cho bản51, không suy rộng từ bản50. Bằng chứng: [50_verification.json](outputs/g24_p2_review/50_verification.json), [50_field_updates.json](outputs/g24_p2_review/50_field_updates.json).

## 8. Script và thao tác đã chạy

Python dùng runtime có sẵn, tùy chọn `-X utf8 -B`; các tên sau đều nằm trong `outputs/g24_p2_review/`.

| Script/thao tác | Mục đích và kết quả |
| --- | --- |
| audit_inputs.py; extract_source_links.py | Chụp checksum9308tệp, trích nguồn, bảng và liên kết. |
| download_primary_pdfs.py; fetch_selected_sources.py | Tải bản nguồn65/77/78 và lưu text/checksum; không thực thi nội dung tải về. |
| audit_urls.py | Kiểm tra URL; vòng sửa bỏ dấu câu đi kèm đường dẫn; không coi HTTP200 là chứng minh nội dung. |
| review_name_pairs.py | Lập đối chiếu102dòng và vị trí nguồn tên. |
| build_50.py | Tạo50 từ49, bốn mục thư mục và ba liên kết nguồn. |
| Microsoft Word trên50_Check | Ctrl+A/F9, cập nhật ba danh mục; lưu bản kiểm tra. |
| merge_word_caches.py 50 | Giữ51REF và214PAGEREF; không có số trang cache nào cần đổi so49. |
| Microsoft Word trên50_Final_Check | Xuất50_review.pdf; bản sao cùng nội dung với50bàn giao. |
| verify_stage.py 50; render_stage.py 50 | Đối chiếu cấu trúc/trường với PDF; dựng169PNG để kiểm tra. |
| verify_preservation.py | 9308tệp trong danh sách kiểm kê:0đổi,0thiếu. |

Lần tải mặc định có lỗi DNS/TLS và lần kiểm tra PDF trước khi Word xuất xong có lỗi FileNotFound; đã chạy lại thành công sau khi nguồn/tệp sẵn sàng. Không cài thêm dependency, không tắt xác minh TLS. Tải bằng urllib có chứng chỉ certifi và quyền mạng đã được cấp; không gửi tài liệu nghiên cứu lên dịch vụ ngoài.

## 9. Bảo toàn và vấn đề cho đợt sau

Checksum bản50: `43393a7857a6ff0de20ce97264eb8b82215977712bb6275d80abcf15f50ee019`. Bản49: `bcd39371a220021cd2eccb18a5189592a6b62b2bdf05b7d49e80c7237b976a10`.

Đã đối chiếu SHA-256 9308 tệp theo [input_hashes.json](outputs/g24_p2_review/input_hashes.json): 0đổi,0thiếu. Phạm vi chỉ là từng đường dẫn được liệt kê, không tuyên bố đã băm mọi tệp ngoài kiểm kê. Bao gồm dữ liệu, mô hình, bộ chia, notebook, code, kết quả và phiên bản Word/hồ sơ cũ đã đưa vào danh sách. [Kết quả bảo toàn](outputs/g24_p2_review/input_preservation.json).

Các giới hạn lịch sử vẫn giữ: revision dữ liệu huấn luyện chưa xác nhận trực tiếp; chưa nghiệm thu máy thứ hai; không chốt taxon của mọi ảnh. G51–G113 cần xử lý theo từng góp ý gốc ở đợt được giao tiếp theo; lượt này không sửa hoặc đóng các mã đó. Không dùng kiểm tra hình thức để khẳng định đã hoàn thành nội dung chuyên môn của các mã ngoài phạm vi.

## 10. Kết luận bàn giao

Đã thực hiện tối đa phần G24 có bằng chứng trong lượt này và tạo bản50 để truy vết. **Chưa đóng G24 hoàn toàn** vì các giới hạn §4; nguồn [69] cần bằng chứng xuất xứ, các nguồn metadata cần giữ đúng mức kiểm chứng. Bản51 kế thừa bản50 và được báo cáo riêng tại [KET_QUA_RA_SOAT_P2.md](KET_QUA_RA_SOAT_P2.md). Dừng sau G24/P2 để nhóm nghiệm thu; không tự chuyển G51.
