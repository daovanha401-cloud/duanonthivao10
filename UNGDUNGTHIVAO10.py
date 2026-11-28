# -*- coding: utf-8 -*-
"""
==============================================================
  WEB ÔN THI TUYỂN SINH VÀO LỚP 10 — TOÁN · NGỮ VĂN · TIẾNG ANH
  - Lý thuyết trọng tâm 3 môn
  - Luyện đề trắc nghiệm có bấm giờ, chấm điểm, lời giải
  - Tiếng Anh: LUYỆN NGHE (máy đọc) + LUYỆN NÓI (nhận diện giọng nói)
--------------------------------------------------------------
  Chỉ dùng thư viện có sẵn của Python, KHÔNG cần cài thêm gì.
  Chạy:  python ung_dung_thi_vao_10_hoan_chinh.py   -> mở http://localhost:8000
  Lưu ý: Luyện nói nên dùng Google Chrome hoặc Microsoft Edge,
         cho phép dùng micro và cần có kết nối Internet.
  TRỢ LÝ AI (tùy chọn): cài thư viện  ->  pip install anthropic
         rồi dán khóa API vào biến API_KEY bên dưới (hoặc đặt biến
         môi trường ANTHROPIC_API_KEY). Không có khóa thì trợ lý
         vẫn chạy ở chế độ offline (tra cứu lý thuyết có sẵn).
==============================================================
"""
import base64
import gzip
import html
import json
import os
import random
import re
import threading
import webbrowser
from urllib.parse import urlparse, parse_qs
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

PORT = int(os.environ.get("PORT", "8100"))
NGAY_THI = "2027-06-01"   # Ngày thi dự kiến (sửa theo tỉnh/thành của bạn)
# cloudflared tunnel --url http://localhost:8100
# ---- Cấu hình TRỢ LÝ AI ----
API_KEY = ""                 # Dán khóa API Anthropic vào giữa hai dấu ngoặc kép (KHÔNG chia sẻ file khi đã dán khóa)
MODEL_AI = "claude-opus-5-5" # Mô hình AI sử dụng

# ==============================================================
# 1. LÝ THUYẾT
# ==============================================================
LY_THUYET = {
    "toan": [
        # --- HỌC KÌ I (SGK KẾT NỐI TRI THỨC - TẬP 1) ---
        {"ten": "[HK1 - Ch.I] Phương trình & Hệ hai phương trình bậc nhất hai ẩn", "noi_dung": """
<ul>
<li>Phương trình bậc nhất hai ẩn có dạng <span class="ct">ax + by = c</span> (a, b không đồng thời bằng 0).</li>
<li>Hệ hai phương trình bậc nhất hai ẩn gồm hai phương trình bậc nhất hai ẩn cùng có nghiệm chung.</li>
<li><b>Phương pháp thế:</b> biểu diễn một ẩn theo ẩn kia từ một phương trình rồi thế vào phương trình còn lại.</li>
<li><b>Phương pháp cộng đại số:</b> biến đổi hệ số của một ẩn bằng nhau hoặc đối nhau rồi cộng/trừ từng vế.</li>
<li><b>Giải bài toán bằng cách lập hệ phương trình:</b> chọn ẩn (kèm đơn vị, điều kiện) → lập hệ → giải hệ → đối chiếu điều kiện và kết luận.</li>
</ul>"""},
        {"ten": "[HK1 - Ch.II] Phương trình quy về bậc nhất 1 ẩn, Bất đẳng thức & Bất phương trình", "noi_dung": """
<ul>
<li>Phương trình tích <span class="ct">(ax + b)(cx + d) = 0</span> ⇔ ax + b = 0 hoặc cx + d = 0.</li>
<li>Phương trình chứa ẩn ở mẫu: đặt điều kiện xác định (mẫu thức ≠ 0) → quy đồng, khử mẫu → giải → loại nghiệm không thỏa mãn ĐKXĐ.</li>
<li><b>Bất đẳng thức:</b> liên hệ giữa thứ tự và phép cộng, phép nhân (nhân với số dương giữ nguyên chiều; nhân với số âm đổi chiều bất đẳng thức).</li>
<li><b>Bất phương trình bậc nhất một ẩn:</b> dạng <span class="ct">ax + b &gt; 0</span> (hoặc &lt;, ≥, ≤ với a ≠ 0).</li>
</ul>"""},
        {"ten": "[HK1 - Ch.III] Căn bậc hai, Căn bậc ba & Rút gọn biểu thức chứa căn", "noi_dung": """
<ul>
<li>Căn bậc hai của số không âm a là x sao cho <span class="ct">x² = a</span>; căn bậc hai số học là số x ≥ 0.</li>
<li>√A xác định ⇔ <b>A ≥ 0</b>; hằng đẳng thức <span class="ct">√(A²) = |A|</span>.</li>
<li>Khai phương tích và thương: <span class="ct">√(A·B) = √A · √B</span> (A, B ≥ 0); <span class="ct">√(A/B) = √A / √B</span> (A ≥ 0, B &gt; 0).</li>
<li>Đưa thừa số ra ngoài/vào trong dấu căn, trục căn thức ở mẫu, rút gọn biểu thức chứa căn.</li>
<li><b>Căn bậc ba:</b> căn bậc ba của số a là x sao cho <span class="ct">x³ = a</span> (mọi số thực a đều có đúng một căn bậc ba, kí hiệu ³√a).</li>
</ul>
<div class="vd"><b>Ví dụ:</b> √(3 − √10)² = |3 − √10| = √10 − 3 (vì 3 &lt; √10).</div>"""},
        {"ten": "[HK1 - Ch.IV] Hệ thức lượng trong tam giác vuông", "noi_dung": """
<p>Cho ΔABC vuông tại A, đường cao AH, BC = a, AC = b, AB = c, CH = b', BH = c', AH = h:</p>
<ul>
<li>Định lí Pi-ta-go: <span class="ct">a² = b² + c²</span>.</li>
<li>Hệ thức cạnh góc vuông và hình chiếu: <span class="ct">b² = a·b'</span> ; <span class="ct">c² = a·c'</span>.</li>
<li>Hệ thức đường cao: <span class="ct">h² = b'·c'</span> ; <span class="ct">a·h = b·c</span> ; <span class="ct">1/h² = 1/b² + 1/c²</span>.</li>
<li><b>Tỉ số lượng giác của góc nhọn α:</b> <span class="ct">sin α = đối/huyền</span> ; <span class="ct">cos α = kề/huyền</span> ; <span class="ct">tan α = đối/kề</span> ; <span class="ct">cot α = kề/đối</span>.</li>
<li>Góc phụ nhau (α + β = 90°): <span class="ct">sin α = cos β</span> ; <span class="ct">tan α = cot β</span>.</li>
</ul>"""},
        {"ten": "[HK1 - Ch.V] Đường tròn, Vị trí tương đối & Tiếp tuyến", "noi_dung": """
<ul>
<li>Tính đối xứng của đường tròn: tâm đối xứng là tâm đường tròn; mọi đường thẳng đi qua tâm là trục đối xứng.</li>
<li>Quan hệ vuông góc giữa đường kính và dây; liên hệ giữa độ dài dây và khoảng cách từ tâm đến dây.</li>
<li>Vị trí tương đối của đường thẳng và đường tròn (khoảng cách d, bán kính R): cắt nhau (d &lt; R), tiếp xúc (d = R), không giao nhau (d &gt; R).</li>
<li><b>Tiếp tuyến của đường tròn:</b> vuông góc với bán kính tại tiếp điểm. Hai tiếp tuyến cắt nhau tại một điểm cách đều hai tiếp điểm, tia nối điểm đó với tâm là tia phân giác của góc tạo bởi hai tiếp tuyến và hai bán kính đi qua tiếp điểm.</li>
<li>Vị trí tương đối của hai đường tròn (O; R) và (O'; r) với OO' = d.</li>
</ul>"""},
        # --- HỌC KÌ II (SGK KẾT NỐI TRI THỨC - TẬP 2) ---
        {"ten": "[HK2 - Ch.VI] Hàm số y = ax² (a ≠ 0) & Phương trình bậc hai một ẩn", "noi_dung": """
<ul>
<li>Đồ thị hàm số <span class="ct">y = ax² (a ≠ 0)</span> là parabol đi qua O(0; 0), nhận Oy làm trục đối xứng.</li>
<li>a &gt; 0: parabol quay bề lõm lên (GTNN y = 0 tại x = 0); a &lt; 0: parabol quay bề lõm xuống (GTLN y = 0 tại x = 0).</li>
<li>Phương trình bậc hai một ẩn <span class="ct">ax² + bx + c = 0 (a ≠ 0)</span>, biệt thức <span class="ct">Δ = b² − 4ac</span>:
  <ul><li>Δ &gt; 0: 2 nghiệm phân biệt <span class="ct">x₁,₂ = (−b ± √Δ) / 2a</span></li>
  <li>Δ = 0: nghiệm kép <span class="ct">x₁ = x₂ = −b / 2a</span> · Δ &lt; 0: vô nghiệm</li></ul></li>
<li><b>Định lí Vi-ét:</b> <span class="ct">x₁ + x₂ = −b/a</span> ; <span class="ct">x₁·x₂ = c/a</span>.</li>
<li>Tìm hai số biết tổng S và tích P: là nghiệm của <span class="ct">X² − SX + P = 0</span> (khi S² − 4P ≥ 0).</li>
</ul>"""},
        {"ten": "[HK2 - Ch.VII & VIII] Một số yếu tố Thống kê & Xác suất", "noi_dung": """
<ul>
<li><b>Thống kê:</b> bảng tần số, biểu đồ tần số (dạng cột, đoạn thẳng), bảng tần số tương đối và biểu đồ tần số tương đối.</li>
<li>Tần số tương đối: <span class="ct">f_i = (m_i / N) · 100%</span> (m_i là tần số của giá trị, N là cỡ mẫu).</li>
<li><b>Xác suất của biến cố:</b> không gian mẫu, biến cố ngẫu nhiên, xác suất của biến cố trong một số mô hình đơn giản.</li>
</ul>"""},
        {"ten": "[HK2 - Ch.IX & X] Đường tròn ngoại tiếp/nội tiếp, Tứ giác nội tiếp & Hình khối", "noi_dung": """
<ul>
<li>Đường tròn ngoại tiếp tam giác, đường tròn nội tiếp tam giác; đa giác đều và phép quay.</li>
<li><b>Góc ở tâm & góc nội tiếp:</b> góc nội tiếp bằng ½ số đo cung bị chắn; góc nội tiếp chắn nửa đường tròn bằng <b>90°</b>.</li>
<li><b>Tứ giác nội tiếp:</b> tứ giác có 4 đỉnh nằm trên một đường tròn (tổng hai góc đối bằng 180°).</li>
</ul>
<table class="bang"><tr><th>Hình khối</th><th>Diện tích xung quanh</th><th>Thể tích</th></tr>
<tr><td>Hình trụ</td><td><span class="ct">S_xq = 2πrh</span></td><td><span class="ct">V = πr²h</span></td></tr>
<tr><td>Hình nón</td><td><span class="ct">S_xq = πrl</span></td><td><span class="ct">V = ⅓πr²h</span></td></tr>
<tr><td>Hình cầu</td><td><span class="ct">S = 4πR²</span> (mặt cầu)</td><td><span class="ct">V = ⁴⁄₃πR³</span></td></tr></table>"""},
    ],
    "van": [
        # --- HỌC KÌ I (SGK KẾT NỐI TRI THỨC - TẬP 1) ---
        {"ten": "[HK1 - Bài 1] Thế giới kì ảo (Truyện truyền kì)", "noi_dung": """
<ul>
<li>Đặc trưng truyện truyền kì: yếu tố kì ảo, hoang đường đan xen yếu tố thực, gửi gắm quan niệm nhân sinh và đạo đức (gắn với các văn bản như <i>Chuyện người con gái Nam Xương</i>, <i>Dế chọi</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> nghĩa của một số yếu tố Hán Việt thông dụng; điển tích, điển cố.</li>
<li><b>Viết:</b> viết bài văn nghị luận về một vấn đề cần giải quyết (con người trong mối quan hệ với tự nhiên).</li>
</ul>"""},
        {"ten": "[HK1 - Bài 2] Những cung bậc tâm trạng (Thơ & Thơ song thất lục bát)", "noi_dung": """
<ul>
<li>Đọc hiểu thơ trữ tình và thơ song thất lục bát: mạch cảm xúc, hình ảnh giàu sức gợi, nhịp điệu, biện pháp tu từ (gắn với <i>Nỗi niềm chinh phụ</i>, <i>Tiếng đàn mưa</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> sự biến đổi nghĩa và mở rộng nghĩa của từ; một số biện pháp tu từ.</li>
<li><b>Viết:</b> viết bài văn nghị luận phân tích một tác phẩm văn học (thơ song thất lục bát).</li>
</ul>"""},
        {"ten": "[HK1 - Bài 3] Hồn nước nằm trong tiếng mẹ cha (Truyện thơ Nôm & Thơ)", "noi_dung": """
<ul>
<li>Đặc điểm truyện thơ Nôm: cốt truyện, nhân vật, lời thoại, bút pháp miêu tả nhân vật và cảnh ngụ tình (gắn với trích đoạn <i>Truyện Kiều</i>, <i>Lục Vân Tiên</i>, <i>Tự tình</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> lời dẫn trực tiếp và lời dẫn gián tiếp; cách dẫn lời nhân vật/tác giả.</li>
<li><b>Viết:</b> viết bài văn nghị luận về một vấn đề cần giải quyết (trong đời sống của học sinh hiện nay).</li>
</ul>"""},
        {"ten": "[HK1 - Bài 4 & 5] Khám phá vẻ đẹp văn chương & Đối diện với nỗi đau", "noi_dung": """
<ul>
<li>Đọc hiểu văn bản nghị luận văn học và kịch: xác định luận đề, luận điểm, lí lẽ, bằng chứng; xung đột kịch, lời thoại, hành động kịch (gắn với <i>Rô-mê-ô và Giu-li-ét</i>, <i>Bí ẩn của làn nước</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> một số phép tu từ tu từ học (chơi chữ, điệp thanh, điệp vần…); kiến thức về kịch và văn nghị luận.</li>
<li><b>Viết:</b> viết bài văn nghị luận phân tích một tác phẩm văn học (truyện / kịch).</li>
</ul>"""},
        # --- HỌC KÌ II (SGK KẾT NỐI TRI THỨC - TẬP 2) ---
        {"ten": "[HK2 - Bài 6 & 7] Nghệ thuật chuyển thể & Hành trình khám phá sự thật", "noi_dung": """
<ul>
<li><b>Nghệ thuật chuyển thể:</b> so sánh tác phẩm văn học và bản chuyển thể (kịch, điện ảnh, hội họa…) để thấy sự giữ gìn và sáng tạo.</li>
<li><b>Truyện trinh thám & văn bản thông tin:</b> chuỗi sự kiện, chi tiết manh mối, suy luận logic; cách trình bày thông tin khách quan.</li>
<li><b>Thực hành tiếng Việt:</b> hàm ý, nghĩa tường minh; phương tiện giao tiếp phi ngôn ngữ.</li>
<li><b>Viết:</b> viết truyện ngắn sáng tạo (truyện có yếu tố trinh thám).</li>
</ul>"""},
        {"ten": "[HK2 - Bài 8 & 9] Tiếng nói của lương tri & Đi tới những chân trời mới", "noi_dung": """
<ul>
<li>Văn bản nghị luận xã hội: nhận diện vấn đề, lập luận, thái độ và thông điệp của người viết (gắn với <i>Đấu tranh cho một thế giới hoà bình</i>, <i>Biến đổi khí hậu…</i>).</li>
<li>Văn bản nhật dụng / kí / văn bản đa phương thức: mục đích viết, cách triển khai ý và tác dụng của hình ảnh/số liệu.</li>
<li><b>Viết:</b> viết bài văn nghị luận về một vấn đề cần giải quyết (trong đời sống xã hội).</li>
</ul>"""},
        {"ten": "[HK2 - Bài 10] Những di tích lịch sử và danh thắng", "noi_dung": """
<ul>
<li>Đọc hiểu văn bản thông tin giới thiệu di tích lịch sử, danh lam thắng cảnh: cấu trúc văn bản, thông tin cơ bản và giá trị văn hóa – lịch sử.</li>
<li><b>Viết:</b> viết bài thuyết minh về một danh lam thắng cảnh hay một di tích lịch sử.</li>
<li><b>Nói và nghe:</b> thuyết minh về một danh lam thắng cảnh hay một di tích lịch sử.</li>
</ul>
<div class="vd"><b>Gợi ý dàn ý thuyết minh:</b> Giới thiệu chung & vị trí → Lịch sử / đặc điểm kiến trúc – cảnh quan → Giá trị và cách bảo vệ, phát huy.</div>"""},
    ],
    "anh": [
        # --- HỌC KÌ I (GLOBAL SUCCESS 9 - UNIT 1 → UNIT 6) ---
        {"ten": "[HK1 - Unit 1 & 2] Local Community & City Life", "noi_dung": """
<ul>
<li><b>Unit 1 (Local community):</b> từ vựng nghề/dịch vụ địa phương; từ để hỏi trước động từ nguyên mẫu (<i>Question words before to-infinitives</i>: <i>where/what/how/when to + V</i>); cụm động từ (<i>Phrasal verbs</i>).</li>
<li><b>Unit 2 (City life):</b> từ vựng đời sống đô thị; câu so sánh hơn kém (<i>Double comparatives</i> / so sánh kép); cụm động từ.</li>
</ul>"""},
        {"ten": "[HK1 - Unit 3 & 4] Healthy Living for Teens & Remembering the Past", "noi_dung": """
<ul>
<li><b>Unit 3 (Healthy living for teens):</b> từ vựng sức khỏe, quản lí thời gian, cân bằng học tập – nghỉ ngơi; câu điều kiện loại 1 (<i>First conditional</i>) với <i>unless</i>; động từ khuyết thiếu trong câu điều kiện.</li>
<li><b>Unit 4 (Remembering the past):</b> từ vựng di sản, lối sống quá khứ; cấu trúc <i>wish + past simple</i> (ước điều không có thật ở hiện tại); thì quá khứ tiếp diễn (<i>Past continuous</i>) với <i>when / while</i>.</li>
</ul>"""},
        {"ten": "[HK1 - Unit 5 & 6] Our Experiences & Vietnamese Lifestyle: Then and Now", "noi_dung": """
<ul>
<li><b>Unit 5 (Our experiences):</b> từ vựng trải nghiệm học tập, du lịch, khám phá; thì hiện tại hoàn thành (<i>Present perfect</i>) với <i>for, since, ever, never, yet, already</i>.</li>
<li><b>Unit 6 (Vietnamese lifestyle: then and now):</b> từ vựng sự thay đổi đời sống; động từ theo sau bởi <i>V-ing</i> hoặc <i>to-infinitive</i>; cấu trúc diễn tả thói quen/sự thay đổi.</li>
</ul>"""},
        # --- HỌC KÌ II (GLOBAL SUCCESS 9 - UNIT 7 → UNIT 12) ---
        {"ten": "[HK2 - Unit 7 & 8] Natural Wonders of the World & Tourism", "noi_dung": """
<ul>
<li><b>Unit 7 (Natural wonders of the world):</b> từ vựng kì quan thiên nhiên, bảo vệ môi trường; câu tường thuật dạng câu hỏi Yes/No và Wh- (<i>Reported speech: questions</i>).</li>
<li><b>Unit 8 (Tourism):</b> từ vựng du lịch, điểm đến; mệnh đề quan hệ xác định (<i>Defining relative clauses</i>) với <i>who, whom, which, that, whose, where, when</i>.</li>
</ul>"""},
        {"ten": "[HK2 - Unit 9 & 10] World Englishes & Planet Earth", "noi_dung": """
<ul>
<li><b>Unit 9 (World Englishes):</b> từ vựng biến thể tiếng Anh toàn cầu, từ mượn; mệnh đề quan hệ xác định / không xác định (cách dùng đại từ quan hệ).</li>
<li><b>Unit 10 (Planet Earth):</b> từ vựng hệ sinh thái, biến đổi khí hậu, bảo tồn; mệnh đề quan hệ với <i>which</i> thay cho cả mệnh đề; câu hỏi đuôi / mệnh đề trạng ngữ.</li>
</ul>"""},
        {"ten": "[HK2 - Unit 11 & 12] Electronic Devices & Career Choices", "noi_dung": """
<ul>
<li><b>Unit 11 (Electronic devices):</b> từ vựng thiết bị điện tử thông minh; cấu trúc đề xuất/khuyên nhủ (<i>suggest / advise / recommend + V-ing / that + S + should + V</i>).</li>
<li><b>Unit 12 (Career choices):</b> từ vựng nghề nghiệp, định hướng tương lai; mệnh đề trạng ngữ chỉ nhượng bộ, kết quả và lí do (<i>Adverbial clauses of concession, result, and reason</i>).</li>
</ul>
<div class="vd"><b>Ví dụ liên từ:</b> <i>Although / Though</i> (nhượng bộ) · <i>so…that / such…that</i> (kết quả) · <i>because / since / as</i> (lí do).</div>"""},
    ],
}
# ==============================================================
# 2. NGÂN HÀNG CÂU HỎI TRẮC NGHIỆM  (dap_an: 0=A, 1=B, 2=C, 3=D)
# ==============================================================
CAU_HOI = {
    "toan": {"ten": "Toán", "icon": "📐", "thoi_gian": 15, "cau": [
        {"hoi": "Giá trị của biểu thức √16 + √9 là:", "lua_chon": ["5", "7", "25", "12"], "dap_an": 1, "giai": "√16 = 4, √9 = 3 → 4 + 3 = 7."},
        {"hoi": "Điều kiện xác định của √(x − 3) là:", "lua_chon": ["x > 3", "x ≥ 3", "x ≤ 3", "x ≠ 3"], "dap_an": 1, "giai": "x − 3 ≥ 0 ⇔ x ≥ 3."},
        {"hoi": "Hệ phương trình { x + y = 5 ; x − y = 1 } có nghiệm là:", "lua_chon": ["(3; 2)", "(2; 3)", "(4; 1)", "(1; 4)"], "dap_an": 0, "giai": "Cộng hai phương trình: 2x = 6 → x = 3, y = 2."},
        {"hoi": "Phương trình x² − 5x + 6 = 0 có tập nghiệm là:", "lua_chon": ["{1; 6}", "{−2; −3}", "{2; 3}", "{−1; 6}"], "dap_an": 2, "giai": "Δ = 1 → x = (5 ± 1)/2 → x = 3; x = 2."},
        {"hoi": "Đồ thị hàm số y = ax² đi qua A(2; 8). Giá trị của a là:", "lua_chon": ["4", "2", "1/2", "16"], "dap_an": 1, "giai": "8 = a·4 → a = 2."},
        {"hoi": "Phương trình x² − 7x + 3 = 0 có hai nghiệm x₁, x₂. Tổng x₁ + x₂ bằng:", "lua_chon": ["3", "−7", "7", "−3"], "dap_an": 2, "giai": "Vi-ét: x₁ + x₂ = −b/a = 7."},
        {"hoi": "Hàm số y = (m − 2)x + 1 đồng biến trên ℝ khi:", "lua_chon": ["m < 2", "m > 2", "m = 2", "m ≠ 2"], "dap_an": 1, "giai": "a > 0 ⇔ m − 2 > 0 ⇔ m > 2."},
        {"hoi": "Tam giác ABC vuông tại A có AB = 3 cm, AC = 4 cm. BC bằng:", "lua_chon": ["5 cm", "7 cm", "6 cm", "25 cm"], "dap_an": 0, "giai": "BC² = 9 + 16 = 25 → BC = 5 cm."},
        {"hoi": "Góc nội tiếp chắn nửa đường tròn có số đo là:", "lua_chon": ["45°", "60°", "90°", "180°"], "dap_an": 2, "giai": "Góc nội tiếp chắn nửa đường tròn là góc vuông."},
        {"hoi": "Diện tích hình tròn bán kính R = 3 cm là:", "lua_chon": ["6π cm²", "9π cm²", "3π cm²", "12π cm²"], "dap_an": 1, "giai": "S = πR² = 9π cm²."},
        {"hoi": "Thể tích hình trụ có r = 2 cm, h = 5 cm là:", "lua_chon": ["10π cm³", "20π cm³", "40π cm³", "25π cm³"], "dap_an": 1, "giai": "V = πr²h = π·4·5 = 20π cm³."},
        {"hoi": "Đường thẳng y = 2x + 1 song song với đường thẳng:", "lua_chon": ["y = x + 1", "y = −2x + 1", "y = 2x − 3", "y = 2x + 1"], "dap_an": 2, "giai": "Song song ⇔ a = a', b ≠ b'."},
        {"hoi": "Điều kiện xác định của √(x + 3) − 1/(x − 2) là:", "lua_chon": ["x ≥ −3", "x > −3 và x ≠ 2", "x ≥ −3 và x ≠ 2", "x ≠ 2"], "dap_an": 2, "giai": "x + 3 ≥ 0 và x − 2 ≠ 0 ⇔ x ≥ −3 và x ≠ 2."},
        {"hoi": "Giá trị biểu thức √49 − √25 bằng:", "lua_chon": ["2", "4", "24", "−2"], "dap_an": 0, "giai": "√49 − √25 = 7 − 5 = 2."},
        {"hoi": "Trục căn thức ở mẫu của 6/√3 ta được:", "lua_chon": ["6√3", "2√3", "√2", "3√2"], "dap_an": 1, "giai": "6/√3 = 6√3 / 3 = 2√3."},
        {"hoi": "Điểm nào sau đây thuộc đồ thị hàm số y = 2x²?", "lua_chon": ["(−1; −2)", "(2; 4)", "(−2; 8)", "(1; −2)"], "dap_an": 2, "giai": "Thay x = −2 vào y = 2x² được y = 2·(−2)² = 8."},
        {"hoi": "Phương trình nào sau đây vô nghiệm?", "lua_chon": ["x² − 5x + 6 = 0", "x² + 4x + 4 = 0", "x² + 2x + 5 = 0", "2x² − 3x = 0"], "dap_an": 2, "giai": "Với x² + 2x + 5 = 0, Δ' = 1 − 5 = −4 < 0 nên vô nghiệm."},
        {"hoi": "Nếu x² − 5x + m = 0 có một nghiệm bằng 2, nghiệm còn lại là:", "lua_chon": ["3", "−3", "7", "−7"], "dap_an": 0, "giai": "Theo Vi-ét, x₁ + x₂ = 5 → nghiệm còn lại là 5 − 2 = 3."},
        {"hoi": "Cho x² − 6x + 2 = 0 có hai nghiệm x₁, x₂. Giá trị 1/x₁ + 1/x₂ là:", "lua_chon": ["3", "−3", "1/3", "12"], "dap_an": 0, "giai": "1/x₁ + 1/x₂ = (x₁ + x₂)/(x₁x₂) = 6/2 = 3."},
        {"hoi": "Hai số có tổng bằng 8 và tích bằng 15 là:", "lua_chon": ["2 và 6", "3 và 5", "1 và 7", "−3 và −5"], "dap_an": 1, "giai": "Hai số là nghiệm của X² − 8X + 15 = 0 → 3 và 5."},
        {"hoi": "Góc nội tiếp chắn nửa đường tròn có số đo bằng:", "lua_chon": ["45°", "60°", "90°", "180°"], "dap_an": 2, "giai": "Góc nội tiếp chắn nửa đường tròn bằng 90°."},
        {"hoi": "Một đường tròn có bán kính R = 5 cm. Độ dài đường tròn đó là:", "lua_chon": ["5π cm", "10π cm", "25π cm", "10 cm"], "dap_an": 1, "giai": "C = 2πR = 2π·5 = 10π cm."},
        {"hoi": "Kì 1 - Căn bậc hai số học của 81 là:", "lua_chon": ["−9", "9", "±9", "81"], "dap_an": 1, "giai": "Căn bậc hai số học của số không âm a là số không âm x sao cho x² = a → 9."},
        {"hoi": "Kì 1 - Giá trị của √((√3 − 2)²) là:", "lua_chon": ["√3 − 2", "2 − √3", "√3 + 2", "−√3 − 2"], "dap_an": 1, "giai": "√(A²) = |A| = |√3 − 2| = 2 − √3 (vì √3 < 2)."},
        {"hoi": "Kì 1 - Điều kiện xác định của √(5 − 2x) là:", "lua_chon": ["x ≥ 5/2", "x ≤ 5/2", "x > 5/2", "x < 5/2"], "dap_an": 1, "giai": "5 − 2x ≥ 0 ⇔ −2x ≥ −5 ⇔ x ≤ 5/2."},
        {"hoi": "Kì 1 - Rút gọn biểu thức √12 + √27 − √3 ta được:", "lua_chon": ["4√3", "2√3", "6√3", "3√3"], "dap_an": 0, "giai": "2√3 + 3√3 − √3 = 4√3."},
        {"hoi": "Kì 1 - Kết quả phép tính √(18 · 2) là:", "lua_chon": ["36", "6", "9", "18"], "dap_an": 1, "giai": "√(18 · 2) = √36 = 6."},
        {"hoi": "Kì 1 - Biểu thức liên hợp của (√5 − 2) là:", "lua_chon": ["√5 − 2", "√5 + 2", "2 − √5", "−√5 − 2"], "dap_an": 1, "giai": "(√5 − 2)(√5 + 2) = 5 − 4 = 1."},
        {"hoi": "Kì 1 - Rút gọn 1/(√3 + √2) bằng:", "lua_chon": ["√3 + √2", "√3 − √2", "√2 − √3", "1"], "dap_an": 1, "giai": "Nhân tử và mẫu với (√3 − √2), mẫu thành 3 − 2 = 1."},
        {"hoi": "Kì 1 - Giá trị của x thỏa mãn √x = 4 là:", "lua_chon": ["x = 2", "x = 8", "x = 16", "x = ±16"], "dap_an": 2, "giai": "x ≥ 0, bình phương hai vế được x = 16."},
        {"hoi": "Kì 1 - Phương trình √(x²) = 5 có nghiệm là:", "lua_chon": ["x = 5", "x = −5", "x = 5 hoặc x = −5", "Vô nghiệm"], "dap_an": 2, "giai": "|x| = 5 ⇔ x = ±5."},
        {"hoi": "Kì 1 - Rút gọn √(20/5) ta được:", "lua_chon": ["4", "2", "√4", "5"], "dap_an": 1, "giai": "√(20/5) = √4 = 2."},
        {"hoi": "Kì 1 - Giá trị của √(0,04) là:", "lua_chon": ["0,2", "0,02", "−0,2", "2"], "dap_an": 0, "giai": "(0,2)² = 0,04 → √(0,04) = 0,2."},
        {"hoi": "Kì 1 - Hàm số nào sau đây là hàm số bậc nhất?", "lua_chon": ["y = 2/x + 1", "y = x² − 1", "y = −3x + 5", "y = 0x + 2"], "dap_an": 2, "giai": "Hàm bậc nhất có dạng y = ax + b với a ≠ 0."},
        {"hoi": "Kì 1 - Hàm số y = (1 − √2)x + 3 là hàm số:", "lua_chon": ["Đồng biến trên ℝ", "Nghịch biến trên ℝ", "Vừa đồng vừa nghịch biến", "Hằng số"], "dap_an": 1, "giai": "1 − √2 < 0 nên hàm số nghịch biến trên ℝ."},
        {"hoi": "Kì 1 - Đồ thị hàm số y = 3x − 6 cắt trục hoành tại điểm có hoành độ là:", "lua_chon": ["x = 2", "x = −2", "x = 6", "x = −6"], "dap_an": 0, "giai": "Cho y = 0: 3x − 6 = 0 ⇔ x = 2."},
        {"hoi": "Kì 1 - Đồ thị hàm số y = −4x + 5 cắt trục tung tại điểm có tung độ là:", "lua_chon": ["−4", "5", "−5", "4"], "dap_an": 1, "giai": "Cắt trục Oy tại (0; b) → tung độ gốc b = 5."},
        {"hoi": "Kì 1 - Hai đường thẳng y = (m + 1)x + 2 và y = 3x − 1 song song khi:", "lua_chon": ["m = 2", "m = −2", "m = 3", "m ≠ 2"], "dap_an": 0, "giai": "a = a' ⇔ m + 1 = 3 ⇔ m = 2 (b ≠ b' thỏa mãn)."},
        {"hoi": "Kì 1 - Hai đường thẳng y = 2x + 1 và y = −1/2 x + 3 quan hệ với nhau thế nào?", "lua_chon": ["Song song", "Trùng nhau", "Vuông góc", "Không cắt nhau"], "dap_an": 2, "giai": "2 · (−1/2) = −1 nên hai đường thẳng vuông góc."},
        {"hoi": "Kì 1 - Điểm M(1; 4) thuộc đường thẳng y = ax + 1 khi a bằng:", "lua_chon": ["3", "5", "4", "1"], "dap_an": 0, "giai": "4 = a·1 + 1 ⇔ a = 3."},
        {"hoi": "Kì 1 - Góc tạo bởi đường thẳng y = x + 2 với chiều dương trục Ox bằng:", "lua_chon": ["30°", "45°", "60°", "90°"], "dap_an": 1, "giai": "Hệ số góc a = 1 = tan 45° → góc 45°."},
        {"hoi": "Kì 1 - Hệ số góc của đường thẳng y = 5 − 2x là:", "lua_chon": ["5", "2", "−2", "−5"], "dap_an": 2, "giai": "Viết lại thành y = −2x + 5 → hệ số góc a = −2."},
        {"hoi": "Kì 1 - Cặp số (2; −1) là nghiệm của phương trình nào?", "lua_chon": ["x + y = 3", "2x + y = 3", "x − 2y = 0", "3x + y = 4"], "dap_an": 1, "giai": "Thay x = 2, y = −1 vào 2x + y: 2·2 + (−1) = 3."},
        {"hoi": "Kì 1 - Phương trình bậc nhất hai ẩn ax + by = c có bao nhiêu nghiệm?", "lua_chon": ["Vô nghiệm", "Nghiệm duy nhất", "Vô số nghiệm", "Tối đa 2 nghiệm"], "dap_an": 2, "giai": "Phương trình bậc nhất hai ẩn luôn có vô số nghiệm."},
        {"hoi": "Kì 1 - Nghiệm của hệ { 2x + y = 7 ; x − y = 2 } là:", "lua_chon": ["(3; 1)", "(1; 3)", "(2; 3)", "(4; −1)"], "dap_an": 0, "giai": "Cộng hai vế: 3x = 9 → x = 3, suy ra y = 1."},
        {"hoi": "Kì 1 - Hệ phương trình { x + 2y = 5 ; 2x + 4y = 10 } có:", "lua_chon": ["Nghiệm duy nhất", "Vô nghiệm", "Vô số nghiệm", "Hai nghiệm"], "dap_an": 2, "giai": "Phương trình thứ hai gấp đôi phương trình thứ nhất → vô số nghiệm."},
        {"hoi": "Kì 1 - Hệ phương trình { x + y = 3 ; x + y = 5 } có:", "lua_chon": ["Nghiệm duy nhất", "Vô nghiệm", "Vô số nghiệm", "Một cặp nghiệm"], "dap_an": 1, "giai": "Không tồn tại (x; y) thỏa mãn đồng thời tổng bằng 3 và bằng 5."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, sin B bằng:", "lua_chon": ["AB / BC", "AC / BC", "AC / AB", "AB / AC"], "dap_an": 1, "giai": "sin B = đối / huyền = AC / BC."},
        {"hoi": "Kì 1 - Trong tam giác vuông có góc nhọn α, quan hệ giữa sin α và cos (90° − α) là:", "lua_chon": ["sin α = −cos(90° − α)", "sin α = cos(90° − α)", "sin α = tan(90° − α)", "sin α + cos(90° − α) = 1"], "dap_an": 1, "giai": "Hai góc phụ nhau thì sin góc này bằng cos góc kia."},
        {"hoi": "Kì 1 - Giá trị của sin² 35° + cos² 35° bằng:", "lua_chon": ["0", "1", "2", "0,5"], "dap_an": 1, "giai": "Với mọi góc nhọn α, sin² α + cos² α = 1."},
        {"hoi": "Kì 1 - Giá trị của tan 45° + cot 45° là:", "lua_chon": ["1", "2", "0", "√2"], "dap_an": 1, "giai": "tan 45° = 1 và cot 45° = 1 → tổng bằng 2."},
        {"hoi": "Kì 1 - Cho tam giác vuông có cạnh góc vuông 6 cm và 8 cm. Đường cao ứng với cạnh huyền dài:", "lua_chon": ["4,8 cm", "5 cm", "6 cm", "10 cm"], "dap_an": 0, "giai": "Cạnh huyền = 10 cm; a·h = b·c → 10h = 6·8 → h = 4,8 cm."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, đường cao AH. Biết BH = 4 cm, CH = 9 cm thì AH bằng:", "lua_chon": ["6 cm", "13 cm", "5 cm", "36 cm"], "dap_an": 0, "giai": "AH² = BH · CH = 4 · 9 = 36 → AH = 6 cm."},
        {"hoi": "Kì 1 - Nếu một đường thẳng vuông góc với bán kính tại điểm nằm trên đường tròn thì đường thẳng đó là:", "lua_chon": ["Đường kính", "Dây cung", "Tiếp tuyến của đường tròn", "Cát tuyến"], "dap_an": 2, "giai": "Dấu hiệu nhận biết tiếp tuyến của đường tròn."},
        {"hoi": "Kì 1 - Hai đường tròn phân biệt có tối đa bao nhiêu tiếp tuyến chung?", "lua_chon": ["1", "2", "3", "4"], "dap_an": 3, "giai": "Khi hai đường tròn ở ngoài nhau có 4 tiếp tuyến chung (2 chung ngoài, 2 chung trong)."},
        {"hoi": "Kì 1 - Hai tiếp tuyến của đường tròn cắt nhau tại một điểm thì:", "lua_chon": ["Bằng nhau", "Song song", "Vuông góc", "Bù nhau"], "dap_an": 0, "giai": "Tính chất hai tiếp tuyến cắt nhau: hai đoạn tiếp tuyến bằng nhau."},
        {"hoi": "Kì 1 - Một dây cung dài 8 cm cách tâm đường tròn bán kính 5 cm một khoảng là:", "lua_chon": ["3 cm", "4 cm", "6 cm", "√41 cm"], "dap_an": 0, "giai": "Nửa dây = 4 cm; khoảng cách d = √(5² − 4²) = 3 cm."},
        {"hoi": "Kì 1 - Số trục đối xứng của một đường tròn là:", "lua_chon": ["1", "2", "4", "Vô số"], "dap_an": 3, "giai": "Mọi đường thẳng đi qua tâm đường tròn đều là trục đối xứng của nó."},
        {"hoi": "Kì 1 - Cho tan α = 2. Giá trị của cot α bằng:", "lua_chon": ["−2", "1/2", "2", "−1/2"], "dap_an": 1, "giai": "tan α · cot α = 1 → cot α = 1/2."},
        {"hoi": "Kì 1 - Một thang dài 5 m tựa vào tường, chân thang cách tường 3 m. Thang chạm tường ở độ cao:", "lua_chon": ["4 m", "8 m", "2 m", "√34 m"], "dap_an": 0, "giai": "Theo định lý Pi-ta-go: h = √(5² − 3²) = 4 m."},
        {"hoi": "Kì 2 - Phương trình nào sau đây là phương trình bậc hai một ẩn?", "lua_chon": ["x³ − 2x + 1 = 0", "2x² + 3x − 1 = 0", "0x² + 4x − 2 = 0", "1/x² + x = 0"], "dap_an": 1, "giai": "Dạng ax² + bx + c = 0 với a ≠ 0 → 2x² + 3x − 1 = 0."},
        {"hoi": "Kì 2 - Biệt thức Δ của phương trình ax² + bx + c = 0 được tính bởi công thức:", "lua_chon": ["b² − 2ac", "b² − 4ac", "4b² − ac", "a² − 4bc"], "dap_an": 1, "giai": "Công thức chuẩn: Δ = b² − 4ac."},
        {"hoi": "Kì 2 - Phương trình x² − 4x + 4 = 0 có:", "lua_chon": ["Hai nghiệm phân biệt", "Nghiệm kép x = 2", "Nghiệm kép x = −2", "Vô nghiệm"], "dap_an": 1, "giai": "(x − 2)² = 0 → nghiệm kép x = 2."},
        {"hoi": "Kì 2 - Phương trình 3x² + 2x − 5 = 0 có dạng a + b + c = 0 nên có một nghiệm là:", "lua_chon": ["x = −1", "x = 1", "x = 5/3", "x = −5/3"], "dap_an": 1, "giai": "3 + 2 − 5 = 0 ⇒ x₁ = 1, x₂ = c/a = −5/3."},
        {"hoi": "Kì 2 - Phương trình 2x² + 5x + 3 = 0 có dạng a − b + c = 0 nên có một nghiệm là:", "lua_chon": ["x = 1", "x = −1", "x = 3/2", "x = −3/2"], "dap_an": 1, "giai": "2 − 5 + 3 = 0 ⇒ x₁ = −1, x₂ = −c/a = −3/2."},
        {"hoi": "Kì 2 - Cho phương trình x² − 3x − 4 = 0 có hai nghiệm x₁, x₂. Tích x₁ · x₂ bằng:", "lua_chon": ["3", "−3", "4", "−4"], "dap_an": 3, "giai": "Theo Vi-ét: x₁ · x₂ = c/a = −4/1 = −4."},
        {"hoi": "Kì 2 - Cho hai nghiệm x₁, x₂ của x² − 4x + 1 = 0. Giá trị x₁² + x₂² là:", "lua_chon": ["14", "16", "18", "12"], "dap_an": 0, "giai": "(x₁ + x₂)² − 2x₁x₂ = 4² − 2·1 = 14."},
        {"hoi": "Kì 2 - Hàm số y = −x² đạt giá trị lớn nhất bằng:", "lua_chon": ["0", "1", "−1", "Không có giá trị lớn nhất"], "dap_an": 0, "giai": "Vì −x² ≤ 0 với mọi x nên giá trị lớn nhất là 0 tại x = 0."},
        {"hoi": "Kì 2 - Parabol (P): y = x² và đường thẳng (d): y = x + 2 cắt nhau tại bao nhiêu điểm?", "lua_chon": ["0 điểm", "1 điểm", "2 điểm", "3 điểm"], "dap_an": 2, "giai": "x² − x − 2 = 0 có Δ = 1 + 8 = 9 > 0 → cắt tại 2 điểm."},
        {"hoi": "Kì 2 - Phương trình trùng phương ax⁴ + bx² + c = 0 thường giải bằng cách:", "lua_chon": ["Chia hai vế cho x²", "Đặt t = x² (t ≥ 0)", "Đặt t = x + 1", "Bình phương hai vế"], "dap_an": 1, "giai": "Đặt t = x² với điều kiện t ≥ 0 để đưa về phương trình bậc hai theo t."},
        {"hoi": "Kì 2 - Phương trình (x − 1)(x + 3) = 0 có tập nghiệm là:", "lua_chon": ["{1; 3}", "{−1; 3}", "{1; −3}", "{−1; −3}"], "dap_an": 2, "giai": "x − 1 = 0 hoặc x + 3 = 0 ⇔ x = 1 hoặc x = −3."},
        {"hoi": "Kì 2 - Góc ở tâm chắn cung 80° có số đo bằng:", "lua_chon": ["40°", "80°", "160°", "100°"], "dap_an": 1, "giai": "Số đo góc ở tâm bằng số đo cung bị chắn (80°)."},
        {"hoi": "Kì 2 - Góc nội tiếp chắn cung 120° có số đo bằng:", "lua_chon": ["30°", "60°", "120°", "240°"], "dap_an": 1, "giai": "Góc nội tiếp bằng nửa số đo cung bị chắn → 120° / 2 = 60°."},
        {"hoi": "Kì 2 - Góc tạo bởi tia tiếp tuyến và dây cung bằng:", "lua_chon": ["Số đo cung bị chắn", "Nửa số đo cung bị chắn", "Gấp đôi cung bị chắn", "90°"], "dap_an": 1, "giai": "Số đo góc tạo bởi tia tiếp tuyến và dây cung bằng nửa số đo cung bị chắn."},
        {"hoi": "Kì 2 - Tứ giác ABCD nội tiếp đường tròn thì tổng hai góc đối bằng:", "lua_chon": ["90°", "120°", "180°", "360°"], "dap_an": 2, "giai": "Trong tứ giác nội tiếp, tổng hai góc đối diện bằng 180°."},
        {"hoi": "Kì 2 - Tứ giác nội tiếp có góc A = 70°. Góc C đối diện với góc A có số đo là:", "lua_chon": ["70°", "110°", "20°", "290°"], "dap_an": 1, "giai": "Góc C = 180° − 70° = 110°."},
        {"hoi": "Kì 2 - Độ dài cung tròn bán kính R, số đo n° được tính theo công thức:", "lua_chon": ["πRn / 180", "πRn / 360", "2πRn / 180", "πR²n / 360"], "dap_an": 0, "giai": "Công thức độ dài cung tròn: l = (π · R · n) / 180."},
        {"hoi": "Kì 2 - Diện tích hình quạt tròn bán kính R, cung n° là:", "lua_chon": ["πRn / 180", "πR²n / 360", "2πR²n / 360", "πRn / 90"], "dap_an": 1, "giai": "Công thức diện tích hình quạt tròn: S = (π · R² · n) / 360."},
        {"hoi": "Kì 2 - Trong một đường tròn, hai góc nội tiếp cùng chắn một cung thì:", "lua_chon": ["Bù nhau", "Phụ nhau", "Bằng nhau", "Kề bù"], "dap_an": 2, "giai": "Các góc nội tiếp cùng chắn một cung thì bằng nhau."},
        {"hoi": "Kì 2 - Diện tích xung quanh hình trụ có bán kính đáy r và chiều cao h là:", "lua_chon": ["πrh", "2πrh", "πr²h", "2πr(r + h)"], "dap_an": 1, "giai": "Diện tích xung quanh hình trụ bằng chu vi đáy nhân chiều cao: S_xq = 2πrh."},
        {"hoi": "Kì 2 - Diện tích toàn phần của hình trụ có bán kính r, chiều cao h là:", "lua_chon": ["2πrh + πr²", "2πrh + 2πr²", "πr²h + 2πr²", "2πr(h + 2r)"], "dap_an": 1, "giai": "S_tp = S_xq + 2·S_đáy = 2πrh + 2πr²."},
        {"hoi": "Kì 2 - Một hình nón có bán kính đáy r = 3 cm, đường sinh l = 5 cm. Diện tích xung quanh là:", "lua_chon": ["15π cm²", "30π cm²", "9π cm²", "45π cm²"], "dap_an": 0, "giai": "S_xq = πrl = π · 3 · 5 = 15π cm²."},
        {"hoi": "Kì 2 - Thể tích hình nón có bán kính r = 3 cm, chiều cao h = 4 cm là:", "lua_chon": ["36π cm³", "12π cm³", "48π cm³", "9π cm³"], "dap_an": 1, "giai": "V = (1/3)πr²h = (1/3)π · 9 · 4 = 12π cm³."},
        {"hoi": "Kì 2 - Một hình trụ và một hình nón có cùng bán kính đáy và cùng chiều cao. Thể tích hình trụ gấp mấy lần hình nón?", "lua_chon": ["2 lần", "3 lần", "4 lần", "1/3 lần"], "dap_an": 1, "giai": "V_trụ = πr²h và V_nón = (1/3)πr²h → V_trụ = 3 · V_nón."},
        {"hoi": "Kì 2 - Diện tích mặt cầu có bán kính R là:", "lua_chon": ["πR²", "2πR²", "4πR²", "(4/3)πR³"], "dap_an": 2, "giai": "Công thức diện tích mặt cầu: S = 4πR²."},
        {"hoi": "Kì 2 - Thể tích hình cầu có bán kính R = 3 cm là:", "lua_chon": ["12π cm³", "27π cm³", "36π cm³", "108π cm³"], "dap_an": 2, "giai": "V = (4/3)πR³ = (4/3)π · 27 = 36π cm³."},
        {"hoi": "Kì 2 - Nếu bán kính hình cầu tăng lên gấp đôi thì diện tích mặt cầu tăng lên:", "lua_chon": ["2 lần", "4 lần", "6 lần", "8 lần"], "dap_an": 1, "giai": "S tỉ lệ với R² → R tăng 2 lần thì S tăng 2² = 4 lần."},
        {"hoi": "Kì 2 - Nếu bán kính hình cầu tăng lên gấp đôi thì thể tích hình cầu tăng lên:", "lua_chon": ["2 lần", "4 lần", "6 lần", "8 lần"], "dap_an": 3, "giai": "V tỉ lệ với R³ → R tăng 2 lần thì V tăng 2³ = 8 lần."},
        {"hoi": "Kì 2 - Một hình nón có chiều cao h = 6 cm, bán kính đáy r = 8 cm. Độ dài đường sinh l là:", "lua_chon": ["10 cm", "14 cm", "2 cm", "100 cm"], "dap_an": 0, "giai": "l = √(r² + h²) = √(8² + 6²) = √100 = 10 cm."},
        {"hoi": "Kì 2 - Mặt phẳng cắt hình cầu theo một thiết diện là:", "lua_chon": ["Một tam giác", "Một hình tròn", "Một hình trụ", "Một đoạn thẳng"], "dap_an": 1, "giai": "Mọi mặt phẳng cắt hình cầu đều tạo ra thiết diện là hình tròn."},
        {"hoi": "Kì 2 - Cho phương trình x² − 2mx + m² − 1 = 0. Biệt thức Δ' của phương trình là:", "lua_chon": ["0", "1", "−1", "m²"], "dap_an": 1, "giai": "b' = −m → Δ' = (−m)² − (m² − 1) = 1 > 0 với mọi m."},
        {"hoi": "Kì 2 - Giá trị của biểu thức (√6 + √2) / √2 là:", "lua_chon": ["√3 + 1", "√3 − 1", "2√3", "4"], "dap_an": 0, "giai": "Tách tử: (√6 + √2)/√2 = √3 + 1."},
        {"hoi": "Kì 2 - Hai đường thẳng y = (m² − 1)x + 2 và y = 3x + 2 trùng nhau khi:", "lua_chon": ["m = 2", "m = −2", "m = ±2", "m = 3"], "dap_an": 2, "giai": "b = b' = 2; a = a' ⇔ m² − 1 = 3 ⇔ m² = 4 ⇔ m = ±2."},
        {"hoi": "Kì 2 - Một tứ giác nội tiếp có hai góc đối hơn kém nhau 40°. Số đo hai góc đó là:", "lua_chon": ["110° và 70°", "100° và 60°", "95° và 55°", "120° và 80°"], "dap_an": 0, "giai": "Tổng hai góc đối bằng 180° và hiệu bằng 40° → (180+40)/2 = 110° và 70°."},
        {"hoi": "Kì 2 - Rút gọn √(9 − 4√5) ta được:", "lua_chon": ["√5 − 2", "2 − √5", "√5 + 2", "3 − √5"], "dap_an": 0, "giai": "9 − 4√5 = (√5 − 2)²; vì √5 > 2 nên √((√5 − 2)²) = √5 − 2."},
        {"hoi": "Kì 2 - Cho đường tròn (O; 6 cm) và điểm A sao cho OA = 10 cm. Độ dài tiếp tuyến AB từ A tới (O) là:", "lua_chon": ["8 cm", "4 cm", "√136 cm", "16 cm"], "dap_an": 0, "giai": "Tam giác OBA vuông tại B → AB = √(10² − 6²) = √64 = 8 cm."},
        {"hoi": "Kì 2 - Tìm giá trị nhỏ nhất của biểu thức A = x² − 4x + 7:", "lua_chon": ["3", "7", "4", "−3"], "dap_an": 0, "giai": "A = (x − 2)² + 3 ≥ 3 với mọi x → GTNN là 3 khi x = 2."},
        {"hoi": "Kì 2 - Một chiếc nón lá có đường kính 40 cm (r = 20 cm), đường sinh l = 30 cm. Diện tích xung quanh mặt nón là:", "lua_chon": ["600π cm²", "1200π cm²", "300π cm²", "900π cm²"], "dap_an": 0, "giai": "S_xq = πrl = π · 20 · 30 = 600π cm²."},
        {"hoi": "Kì 1 - Căn bậc hai số học của 144 là:", "lua_chon": ["12", "−12", "±12", "72"], "dap_an": 0, "giai": "12² = 144 và 12 ≥ 0 nên căn bậc hai số học của 144 là 12."},
        {"hoi": "Kì 1 - Giá trị của √(0,09) + √(0,16) bằng:", "lua_chon": ["0,7", "0,25", "0,5", "1,2"], "dap_an": 0, "giai": "0,3 + 0,4 = 0,7."},
        {"hoi": "Kì 1 - Điều kiện xác định của căn thức √(4x − 8) là:", "lua_chon": ["x ≥ 2", "x > 2", "x ≤ 2", "x ≥ −2"], "dap_an": 0, "giai": "4x − 8 ≥ 0 ⇔ 4x ≥ 8 ⇔ x ≥ 2."},
        {"hoi": "Kì 1 - Biểu thức √(6 − 3x) có nghĩa khi nào?", "lua_chon": ["x ≤ 2", "x ≥ 2", "x < 2", "x > 2"], "dap_an": 0, "giai": "6 − 3x ≥ 0 ⇔ 3x ≤ 6 ⇔ x ≤ 2."},
        {"hoi": "Kì 1 - Giá trị của √((2 − √5)²) là:", "lua_chon": ["√5 − 2", "2 − √5", "√5 + 2", "−√5 − 2"], "dap_an": 0, "giai": "Vì √5 > 2 nên |2 − √5| = √5 − 2."},
        {"hoi": "Kì 1 - Giá trị của √((3 − √7)²) là:", "lua_chon": ["3 − √7", "√7 − 3", "3 + √7", "−3 − √7"], "dap_an": 0, "giai": "Vì √7 < 3 nên |3 − √7| = 3 − √7."},
        {"hoi": "Kì 1 - Rút gọn biểu thức √45 − √20 + √5 ta được:", "lua_chon": ["2√5", "4√5", "6√5", "√5"], "dap_an": 0, "giai": "3√5 − 2√5 + √5 = 2√5."},
        {"hoi": "Kì 1 - Rút gọn biểu thức 3√8 − √50 + √18 ta được:", "lua_chon": ["4√2", "2√2", "6√2", "8√2"], "dap_an": 0, "giai": "6√2 − 5√2 + 3√2 = 4√2."},
        {"hoi": "Kì 1 - Kết quả phép tính √(32 · 2) bằng:", "lua_chon": ["8", "16", "64", "4"], "dap_an": 0, "giai": "√(32 · 2) = √64 = 8."},
        {"hoi": "Kì 1 - Kết quả phép tính √(75 / 3) là:", "lua_chon": ["5", "25", "15", "√5"], "dap_an": 0, "giai": "√(75 / 3) = √25 = 5."},
        {"hoi": "Kì 1 - Trục căn thức ở mẫu của phân thức 8 / √2 được kết quả là:", "lua_chon": ["4√2", "8√2", "2√2", "4"], "dap_an": 0, "giai": "8 / √2 = 8√2 / 2 = 4√2."},
        {"hoi": "Kì 1 - Trục căn thức ở mẫu của 12 / (√6 − √2) ta được:", "lua_chon": ["3(√6 + √2)", "3(√6 − √2)", "6(√6 + √2)", "2(√6 + √2)"], "dap_an": 0, "giai": "12(√6 + √2) / (6 − 2) = 12(√6 + √2) / 4 = 3(√6 + √2)."},
        {"hoi": "Kì 1 - Giá trị của biểu thức 2 / (√5 + √3) − 2 / (√5 − √3) bằng:", "lua_chon": ["−2√3", "2√3", "−2√5", "2√5"], "dap_an": 0, "giai": "(√5 − √3) − (√5 + √3) = −2√3."},
        {"hoi": "Kì 1 - Với a > 0, rút gọn biểu thức a · √(9 / a²) ta được:", "lua_chon": ["3", "−3", "3a", "9"], "dap_an": 0, "giai": "Vì a > 0 nên a · (3/a) = 3."},
        {"hoi": "Kì 1 - Với x ≥ 0, rút gọn biểu thức 2√x + 5√x − 3√x ta được:", "lua_chon": ["4√x", "10√x", "4x", "2√x"], "dap_an": 0, "giai": "(2 + 5 − 3)√x = 4√x."},
        {"hoi": "Kì 1 - Với x ≥ 0, rút gọn biểu thức (√x − 2)(√x + 2) ta được:", "lua_chon": ["x − 4", "x + 4", "x − 2", "x² − 4"], "dap_an": 0, "giai": "Hằng đẳng thức: (√x)² − 2² = x − 4."},
        {"hoi": "Kì 1 - Phương trình √(4x) = 6 có nghiệm là:", "lua_chon": ["x = 9", "x = 3", "x = 18", "x = ±9"], "dap_an": 0, "giai": "4x = 36 (x ≥ 0) ⇒ x = 9."},
        {"hoi": "Kì 1 - Tìm x biết √(x² − 4x + 4) = 3:", "lua_chon": ["x = 5 hoặc x = −1", "x = 5", "x = −1", "x = 1 hoặc x = −5"], "dap_an": 0, "giai": "|x − 2| = 3 ⇒ x − 2 = 3 hoặc x − 2 = −3 ⇒ x = 5 hoặc x = −1."},
        {"hoi": "Kì 1 - Rút gọn √(16 + 6√7) ta được:", "lua_chon": ["3 + √7", "√7 − 3", "3 − √7", "4 + √7"], "dap_an": 0, "giai": "16 + 6√7 = (3 + √7)² và 3 + √7 > 0 → 3 + √7."},
        {"hoi": "Kì 1 - Rút gọn √(8 − 2√15) ta được:", "lua_chon": ["√5 − √3", "√5 + √3", "√3 − √5", "4 − √15"], "dap_an": 0, "giai": "8 − 2√15 = (√5 − √3)²; vì √5 > √3 nên kết quả là √5 − √3."},
        {"hoi": "Kì 1 - Hàm số y = (4 − 2m)x + 3 đồng biến trên ℝ khi:", "lua_chon": ["m < 2", "m > 2", "m = 2", "m ≠ 2"], "dap_an": 0, "giai": "Đồng biến khi a > 0 ⇔ 4 − 2m > 0 ⇔ m < 2."},
        {"hoi": "Kì 1 - Hàm số y = (m + 3)x − 1 nghịch biến trên ℝ khi:", "lua_chon": ["m < −3", "m > −3", "m = −3", "m ≠ −3"], "dap_an": 0, "giai": "Nghịch biến khi a < 0 ⇔ m + 3 < 0 ⇔ m < −3."},
        {"hoi": "Kì 1 - Đường thẳng y = 3x + b đi qua điểm M(2; 7). Khi đó b bằng:", "lua_chon": ["1", "13", "−1", "5"], "dap_an": 0, "giai": "7 = 3·2 + b ⇒ b = 1."},
        {"hoi": "Kì 1 - Đường thẳng y = ax − 4 đi qua điểm N(−2; 2). Hệ số a bằng:", "lua_chon": ["−3", "3", "−1", "1"], "dap_an": 0, "giai": "2 = a·(−2) − 4 ⇒ −2a = 6 ⇒ a = −3."},
        {"hoi": "Kì 1 - Đường thẳng y = −2x + 4 cắt trục hoành tại điểm có tọa độ là:", "lua_chon": ["(2; 0)", "(0; 4)", "(−2; 0)", "(4; 0)"], "dap_an": 0, "giai": "Cho y = 0: −2x + 4 = 0 ⇒ x = 2 → điểm (2; 0)."},
        {"hoi": "Kì 1 - Đường thẳng y = 4x − 5 cắt trục tung tại điểm có tọa độ là:", "lua_chon": ["(0; −5)", "(5/4; 0)", "(0; 5)", "(−5; 0)"], "dap_an": 0, "giai": "Cho x = 0: y = −5 → điểm (0; −5)."},
        {"hoi": "Kì 1 - Hai đường thẳng y = (2m − 1)x + 3 và y = 5x + 1 song song khi:", "lua_chon": ["m = 3", "m = −3", "m = 2", "m = 1"], "dap_an": 0, "giai": "a = a' ⇔ 2m − 1 = 5 ⇔ m = 3 (b ≠ b' thỏa mãn)."},
        {"hoi": "Kì 1 - Hai đường thẳng y = (k + 2)x − 3 và y = 4x − 3 trùng nhau khi:", "lua_chon": ["k = 2", "k = −2", "k = 4", "k ≠ 2"], "dap_an": 0, "giai": "a = a' và b = b' ⇒ k + 2 = 4 ⇒ k = 2."},
        {"hoi": "Kì 1 - Hai đường thẳng y = 3x − 2 và y = −1/3 x + 1 cắt nhau tại góc nào?", "lua_chon": ["Vuông góc (90°)", "Song song (0°)", "45°", "60°"], "dap_an": 0, "giai": "Tích hai hệ số góc: 3 · (−1/3) = −1 nên vuông góc nhau."},
        {"hoi": "Kì 1 - Góc tạo bởi đường thẳng y = √3 x + 1 với tia Ox có số đo là:", "lua_chon": ["60°", "30°", "45°", "120°"], "dap_an": 0, "giai": "tan α = √3 ⇒ α = 60°."},
        {"hoi": "Kì 1 - Góc tạo bởi đường thẳng y = (1/√3)x − 2 với tia Ox có số đo là:", "lua_chon": ["30°", "60°", "45°", "90°"], "dap_an": 0, "giai": "tan α = 1/√3 ⇒ α = 30°."},
        {"hoi": "Kì 1 - Đường thẳng y = ax + b đi qua hai điểm A(0; 2) và B(2; 6). Phương trình đường thẳng là:", "lua_chon": ["y = 2x + 2", "y = 3x + 2", "y = 2x − 2", "y = x + 2"], "dap_an": 0, "giai": "Qua (0; 2) ⇒ b = 2; qua (2; 6) ⇒ 2a + 2 = 6 ⇒ a = 2."},
        {"hoi": "Kì 1 - Hệ phương trình { 3x + y = 8 ; 2x − y = 2 } có nghiệm (x; y) là:", "lua_chon": ["(2; 2)", "(3; −1)", "(1; 5)", "(4; −4)"], "dap_an": 0, "giai": "Cộng hai phương trình: 5x = 10 ⇒ x = 2, thay vào ⇒ y = 2."},
        {"hoi": "Kì 1 - Nghiệm của hệ phương trình { x + 3y = 10 ; 2x − 3y = −1 } là:", "lua_chon": ["(3; 7/3)", "(2; 8/3)", "(4; 2)", "(1; 3)"], "dap_an": 0, "giai": "Cộng hai phương trình: 3x = 9 ⇒ x = 3; thay vào x + 3y = 10 ⇒ 3y = 7 ⇒ y = 7/3."},
        {"hoi": "Kì 1 - Hệ phương trình { 4x + 2y = 6 ; 2x + y = 3 } có:", "lua_chon": ["Vô số nghiệm", "Vô nghiệm", "Nghiệm duy nhất", "Hai nghiệm"], "dap_an": 0, "giai": "Chia phương trình đầu cho 2 được 2x + y = 3 trùng phương trình sau → vô số nghiệm."},
        {"hoi": "Kì 1 - Hệ phương trình { 3x − 2y = 4 ; 6x − 4y = 1 } có:", "lua_chon": ["Vô nghiệm", "Nghiệm duy nhất", "Vô số nghiệm", "Một nghiệm"], "dap_an": 0, "giai": "3/6 = (−2)/(−4) ≠ 4/1 nên hệ vô nghiệm."},
        {"hoi": "Kì 1 - Cho hệ { ax + y = 5 ; x + y = 3 } có nghiệm (2; 1). Giá trị của a là:", "lua_chon": ["2", "3", "1", "−2"], "dap_an": 0, "giai": "Thay x = 2, y = 1 vào ax + y = 5: 2a + 1 = 5 ⇒ a = 2."},
        {"hoi": "Kì 1 - Tổng hai số bằng 24, số lớn hơn số bé 6 đơn vị. Hai số đó là:", "lua_chon": ["15 và 9", "14 và 8", "16 và 10", "13 và 7"], "dap_an": 0, "giai": "Số lớn = (24 + 6)/2 = 15, số bé = 15 − 6 = 9."},
        {"hoi": "Kì 1 - Trong tam giác vuông có cạnh góc vuông 9 cm và 12 cm, độ dài cạnh huyền là:", "lua_chon": ["15 cm", "21 cm", "3 cm", "14 cm"], "dap_an": 0, "giai": "BC = √(9² + 12²) = √225 = 15 cm."},
        {"hoi": "Kì 1 - Trong tam giác vuông có cạnh huyền 13 cm và một cạnh góc vuông 5 cm, cạnh góc vuông kia dài:", "lua_chon": ["12 cm", "8 cm", "18 cm", "10 cm"], "dap_an": 0, "giai": "Cạnh góc vuông còn lại = √(13² − 5²) = √144 = 12 cm."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, đường cao AH. Biết AB = 8 cm, AC = 6 cm thì AH bằng:", "lua_chon": ["4,8 cm", "10 cm", "7 cm", "3,6 cm"], "dap_an": 0, "giai": "BC = 10 cm; AH = (AB · AC) / BC = (8 · 6) / 10 = 4,8 cm."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, đường cao AH. Biết BH = 2 cm, CH = 8 cm thì AB bằng:", "lua_chon": ["√20 cm", "4 cm", "10 cm", "2√2 cm"], "dap_an": 0, "giai": "BC = 10 cm; AB² = BH · BC = 2 · 10 = 20 ⇒ AB = √20 cm."},
        {"hoi": "Kì 1 - Cho tam giác MNP vuông tại M có MN = 6 cm, MP = 8 cm. Giá trị sin P bằng:", "lua_chon": ["3/5", "4/5", "3/4", "4/3"], "dap_an": 0, "giai": "NP = 10 cm; sin P = cạnh đối / huyền = MN / NP = 6 / 10 = 3/5."},
        {"hoi": "Kì 1 - Cho tam giác DEF vuông tại D có DE = 5 cm, DF = 12 cm. Giá trị tan E bằng:", "lua_chon": ["12/5", "5/12", "12/13", "5/13"], "dap_an": 0, "giai": "tan E = đối / kề = DF / DE = 12/5."},
        {"hoi": "Kì 1 - Giá trị của biểu thức sin 25° − cos 65° + tan 45° là:", "lua_chon": ["1", "0", "2", "1 + 2 sin 25°"], "dap_an": 0, "giai": "sin 25° = cos 65° nên hiệu bằng 0; cộng tan 45° = 1 được 1."},
        {"hoi": "Kì 1 - Rút gọn biểu thức cos 40° − sin 50° ta được:", "lua_chon": ["0", "2 cos 40°", "1", "−2 sin 50°"], "dap_an": 0, "giai": "cos 40° = sin 50° (vì 40° + 50° = 90°) nên hiệu bằng 0."},
        {"hoi": "Kì 1 - Biết cos α = 0,6 với α là góc nhọn. Giá trị của sin α là:", "lua_chon": ["0,8", "0,4", "0,36", "1,2"], "dap_an": 0, "giai": "sin² α = 1 − 0,6² = 0,64 ⇒ sin α = 0,8."},
        {"hoi": "Kì 1 - Cho đường tròn (O; 10 cm) và dây CD = 16 cm. Khoảng cách từ O tới dây CD là:", "lua_chon": ["6 cm", "8 cm", "4 cm", "2√41 cm"], "dap_an": 0, "giai": "Nửa dây = 8 cm; d = √(10² − 8²) = 6 cm."},
        {"hoi": "Kì 1 - Cho đường tròn (O; 5 cm), đường thẳng d cách tâm O một khoảng 5 cm. Vị trí tương đối của d và (O) là:", "lua_chon": ["Tiếp xúc nhau", "Cắt nhau", "Không giao nhau", "Đi qua tâm"], "dap_an": 0, "giai": "Khoảng cách d = R = 5 cm nên đường thẳng tiếp xúc với đường tròn."},
        {"hoi": "Kì 1 - Cho đường tròn (O; 4 cm) và đường thẳng a cách O một khoảng 7 cm. Số điểm chung của a và (O) là:", "lua_chon": ["0", "1", "2", "Vô số"], "dap_an": 0, "giai": "Vì d = 7 cm > R = 4 cm nên đường thẳng và đường tròn không giao nhau."},
        {"hoi": "Kì 1 - Hai đường tròn (O; 7 cm) và (O'; 2 cm) có OO' = 5 cm. Hai đường tròn này:", "lua_chon": ["Tiếp xúc trong", "Tiếp xúc ngoài", "Cắt nhau", "Đựng nhau"], "dap_an": 0, "giai": "OO' = 5 cm = 7 − 2 = R − r nên hai đường tròn tiếp xúc trong."},
        {"hoi": "Kì 1 - Hai đường tròn (O; 5 cm) và (O'; 3 cm) có OO' = 6 cm. Số điểm chung của hai đường tròn là:", "lua_chon": ["2", "1", "0", "3"], "dap_an": 0, "giai": "5 − 3 < 6 < 5 + 3 (2 < 6 < 8) nên hai đường tròn cắt nhau tại 2 điểm."},
        {"hoi": "Kì 1 - Từ điểm A nằm ngoài đường tròn (O; R), kẻ hai tiếp tuyến AB, AC (B, C là tiếp điểm). Tia AO là tia phân giác của:", "lua_chon": ["Góc BAC", "Góc ABC", "Góc ACB", "Góc OBC"], "dap_an": 0, "giai": "Theo tính chất hai tiếp tuyến cắt nhau, tia nối từ điểm đó tới tâm là tia phân giác của góc tạo bởi hai tiếp tuyến."},
        {"hoi": "Kì 1 - Một dây cung đi qua tâm của đường tròn bán kính R có độ dài là:", "lua_chon": ["2R", "R", "R/2", "πR"], "dap_an": 0, "giai": "Dây cung đi qua tâm chính là đường kính, có độ dài bằng 2R."},
        {"hoi": "Kì 1 - Trong một đường tròn, đường kính vuông góc với một dây thì:", "lua_chon": ["Đi qua trung điểm của dây ấy", "Chia dây thành hai cung không bằng nhau", "Song song với dây ấy", "Bằng độ dài dây ấy"], "dap_an": 0, "giai": "Định lý vuông góc giữa đường kính và dây: đi qua trung điểm của dây."},
        {"hoi": "Kì 1 - Một cây cột cao 6 m đổ bóng trên mặt đất dài 8 m. Góc nâng của tia nắng mặt trời xấp xỉ:", "lua_chon": ["37°", "53°", "45°", "30°"], "dap_an": 0, "giai": "tan α = 6/8 = 0,75 ⇒ α ≈ 36°52' ≈ 37°."},
        {"hoi": "Kì 2 - Cho hàm số y = 3x². Giá trị của hàm số tại x = −2 là:", "lua_chon": ["12", "−12", "6", "36"], "dap_an": 0, "giai": "y = 3 · (−2)² = 3 · 4 = 12."},
        {"hoi": "Kì 2 - Đồ thị hàm số y = ax² đi qua điểm B(−1; 3). Giá trị của a là:", "lua_chon": ["3", "−3", "1/3", "−1/3"], "dap_an": 0, "giai": "3 = a · (−1)² ⇒ a = 3."},
        {"hoi": "Kì 2 - Với a > 0, đồ thị hàm số y = ax² nằm ở phía nào của trục hoành?", "lua_chon": ["Phía trên trục Ox (trừ gốc O)", "Phía dưới trục Ox", "Trùng với trục Ox", "Bên trái trục Oy"], "dap_an": 0, "giai": "Khi a > 0 thì ax² ≥ 0 với mọi x, dấu '=' xảy ra tại O(0; 0)."},
        {"hoi": "Kì 2 - Với a < 0, hàm số y = ax² đồng biến trên khoảng nào?", "lua_chon": ["x < 0", "x > 0", "Mọi x ∈ ℝ", "x ≠ 0"], "dap_an": 0, "giai": "Khi a < 0, hàm số y = ax² đồng biến khi x < 0 và nghịch biến khi x > 0."},
        {"hoi": "Kì 2 - Phương trình x² − 9 = 0 có tập nghiệm là:", "lua_chon": ["{−3; 3}", "{3}", "{−3}", "{9}"], "dap_an": 0, "giai": "x² = 9 ⇔ x = 3 hoặc x = −3."},
        {"hoi": "Kì 2 - Phương trình 2x² + 7x = 0 có các nghiệm là:", "lua_chon": ["x = 0 và x = −7/2", "x = 0 và x = 7/2", "x = −7/2", "x = 7/2"], "dap_an": 0, "giai": "x(2x + 7) = 0 ⇔ x = 0 hoặc x = −7/2."},
        {"hoi": "Kì 2 - Phương trình x² − 6x + 9 = 0 có:", "lua_chon": ["Nghiệm kép x = 3", "Hai nghiệm phân biệt", "Nghiệm kép x = −3", "Vô nghiệm"], "dap_an": 0, "giai": "(x − 3)² = 0 ⇒ nghiệm kép x = 3."},
        {"hoi": "Kì 2 - Phương trình x² + 2x + 3 = 0 có biệt thức Δ' bằng:", "lua_chon": ["−2", "2", "4", "−4"], "dap_an": 0, "giai": "b' = 1 → Δ' = 1² − 1·3 = −2 < 0 (vô nghiệm)."},
        {"hoi": "Kì 2 - Nếu phương trình ax² + bx + c = 0 (a ≠ 0) có a + b + c = 0 thì hai nghiệm là:", "lua_chon": ["x₁ = 1 và x₂ = c/a", "x₁ = −1 và x₂ = −c/a", "x₁ = 1 và x₂ = −c/a", "x₁ = −1 và x₂ = c/a"], "dap_an": 0, "giai": "Hệ quả Vi-ét khi a + b + c = 0: một nghiệm là 1, nghiệm kia là c/a."},
        {"hoi": "Kì 2 - Nếu phương trình ax² + bx + c = 0 (a ≠ 0) có a − b + c = 0 thì hai nghiệm là:", "lua_chon": ["x₁ = −1 và x₂ = −c/a", "x₁ = 1 và x₂ = c/a", "x₁ = −1 và x₂ = c/a", "x₁ = 1 và x₂ = −c/a"], "dap_an": 0, "giai": "Hệ quả Vi-ét khi a − b + c = 0: một nghiệm là −1, nghiệm kia là −c/a."},
        {"hoi": "Kì 2 - Cho x₁, x₂ là hai nghiệm của phương trình x² − 5x − 6 = 0. Tổng x₁ + x₂ bằng:", "lua_chon": ["5", "−5", "6", "−6"], "dap_an": 0, "giai": "Theo Vi-ét: x₁ + x₂ = −b/a = 5."},
        {"hoi": "Kì 2 - Cho x₁, x₂ là hai nghiệm của phương trình 2x² − 8x + 6 = 0. Tích x₁ · x₂ bằng:", "lua_chon": ["3", "4", "−3", "6"], "dap_an": 0, "giai": "Theo Vi-ét: x₁ · x₂ = c/a = 6/2 = 3."},
        {"hoi": "Kì 2 - Hai số có tổng bằng 11 và tích bằng 28 là:", "lua_chon": ["4 và 7", "3 và 8", "2 và 9", "5 và 6"], "dap_an": 0, "giai": "Hai số là nghiệm của X² − 11X + 28 = 0 → 4 và 7."},
        {"hoi": "Kì 2 - Phương trình bậc hai có hai nghiệm x₁ = 2 và x₂ = 5 là:", "lua_chon": ["x² − 7x + 10 = 0", "x² + 7x + 10 = 0", "x² − 7x − 10 = 0", "x² + 3x + 10 = 0"], "dap_an": 0, "giai": "S = 7, P = 10 ⇒ phương trình là x² − Sx + P = 0 ⇔ x² − 7x + 10 = 0."},
        {"hoi": "Kì 2 - Tìm m để phương trình x² − 4x + m = 0 có nghiệm kép:", "lua_chon": ["m = 4", "m = −4", "m = 2", "m = 0"], "dap_an": 0, "giai": "Δ' = (−2)² − m = 4 − m = 0 ⇔ m = 4."},
        {"hoi": "Kì 2 - Tìm m để phương trình x² − 2x + m = 0 có hai nghiệm phân biệt:", "lua_chon": ["m < 1", "m > 1", "m ≤ 1", "m ≥ 1"], "dap_an": 0, "giai": "Δ' = 1 − m > 0 ⇔ m < 1."},
        {"hoi": "Kì 2 - Tìm m để phương trình x² − 6x + m = 0 vô nghiệm:", "lua_chon": ["m > 9", "m < 9", "m = 9", "m ≥ 9"], "dap_an": 0, "giai": "Δ' = 9 − m < 0 ⇔ m > 9."},
        {"hoi": "Kì 2 - Phương trình (x² − 1)(x² − 4) = 0 có bao nhiêu nghiệm thực?", "lua_chon": ["4 nghiệm", "2 nghiệm", "3 nghiệm", "1 nghiệm"], "dap_an": 0, "giai": "x = ±1 và x = ±2 → 4 nghiệm phân biệt."},
        {"hoi": "Kì 2 - Phương trình x² − 2(m + 1)x + m² + 2m = 0 có hai nghiệm là:", "lua_chon": ["x₁ = m và x₂ = m + 2", "x₁ = −m và x₂ = m + 2", "x₁ = m và x₂ = −m", "x₁ = 1 và x₂ = m"], "dap_an": 0, "giai": "Δ' = (m + 1)² − (m² + 2m) = 1 ⇒ x = (m + 1) ± 1 → x = m và x = m + 2."},
        {"hoi": "Kì 2 - Một mảnh vườn hình chữ nhật có chu vi 48 m, diện tích 135 m². Chiều dài và chiều rộng mảnh vườn là:", "lua_chon": ["15 m và 9 m", "18 m và 6 m", "14 m và 10 m", "16 m và 8 m"], "dap_an": 0, "giai": "Nửa chu vi = 24 m, tích = 135 m² → nghiệm của X² − 24X + 135 = 0 là 15 và 9."},
        {"hoi": "Kì 2 - Số đo của góc nội tiếp bằng:", "lua_chon": ["Nửa số đo cung bị chắn", "Bằng số đo cung bị chắn", "Gấp đôi số đo cung bị chắn", "180° trừ cung bị chắn"], "dap_an": 0, "giai": "Định lý về góc nội tiếp: số đo góc nội tiếp bằng nửa số đo cung bị chắn."},
        {"hoi": "Kì 2 - Trong một đường tròn, góc nội tiếp và góc ở tâm cùng chắn một cung thì:", "lua_chon": ["Góc nội tiếp bằng nửa góc ở tâm", "Góc nội tiếp bằng góc ở tâm", "Góc nội tiếp gấp đôi góc ở tâm", "Hai góc bù nhau"], "dap_an": 0, "giai": "Góc ở tâm bằng số đo cung, góc nội tiếp bằng nửa số đo cung đó."},
        {"hoi": "Kì 2 - Góc nội tiếp chắn cung 96° có số đo bằng:", "lua_chon": ["48°", "96°", "192°", "84°"], "dap_an": 0, "giai": "96° / 2 = 48°."},
        {"hoi": "Kì 2 - Cho đường tròn (O) có góc ở tâm AOB bằng 110°. Góc nội tiếp ACB cùng chắn cung AB bằng:", "lua_chon": ["55°", "110°", "220°", "70°"], "dap_an": 0, "giai": "Góc nội tiếp ACB = (1/2) góc ở tâm AOB = 110° / 2 = 55°."},
        {"hoi": "Kì 2 - Hai góc nội tiếp bằng nhau trong một đường tròn thì chắn:", "lua_chon": ["Hai cung bằng nhau", "Hai cung phụ nhau", "Cùng một cung", "Hai cung bù nhau"], "dap_an": 0, "giai": "Trong một đường tròn, hai góc nội tiếp bằng nhau chắn hai cung bằng nhau."},
        {"hoi": "Kì 2 - Góc tạo bởi tia tiếp tuyến và dây cung có đỉnh nằm ở đâu?", "lua_chon": ["Trên đường tròn", "Tại tâm đường tròn", "Bên trong đường tròn", "Bên ngoài đường tròn"], "dap_an": 0, "giai": "Đỉnh của góc tạo bởi tia tiếp tuyến và dây cung nằm trên đường tròn."},
        {"hoi": "Kì 2 - Góc có đỉnh ở bên trong đường tròn có số đo bằng:", "lua_chon": ["Nửa tổng số đo hai cung bị chắn", "Nửa hiệu số đo hai cung bị chắn", "Tổng số đo hai cung bị chắn", "Hiệu số đo hai cung bị chắn"], "dap_an": 0, "giai": "Số đo góc có đỉnh bên trong đường tròn bằng nửa tổng số đo hai cung bị chắn."},
        {"hoi": "Kì 2 - Góc có đỉnh ở bên ngoài đường tròn có số đo bằng:", "lua_chon": ["Nửa hiệu số đo hai cung bị chắn", "Nửa tổng số đo hai cung bị chắn", "Hiệu số đo hai cung bị chắn", "Tổng số đo hai cung bị chắn"], "dap_an": 0, "giai": "Số đo góc có đỉnh bên ngoài đường tròn bằng nửa hiệu số đo hai cung bị chắn."},
        {"hoi": "Kì 2 - Một tứ giác nội tiếp đường tròn nếu:", "lua_chon": ["Bốn đỉnh của tứ giác cùng nằm trên một đường tròn", "Tứ giác có hai cạnh song song", "Tứ giác có bốn cạnh bằng nhau", "Tứ giác có hai góc vuông"], "dap_an": 0, "giai": "Định nghĩa tứ giác nội tiếp đường tròn: có cả 4 đỉnh nằm trên một đường tròn."},
        {"hoi": "Kì 2 - Tứ giác ABCD nội tiếp có góc A = 80°, góc B = 100°. Số đo góc C và góc D lần lượt là:", "lua_chon": ["100° và 80°", "80° và 100°", "90° và 90°", "110° và 70°"], "dap_an": 0, "giai": "Góc C = 180° − 80° = 100°; góc D = 180° − 100° = 80°."},
        {"hoi": "Kì 2 - Hình nào sau đây luôn nội tiếp được một đường tròn?", "lua_chon": ["Hình chữ nhật", "Hình bình hành bất kì", "Hình thoi bất kì", "Hình thang thường"], "dap_an": 0, "giai": "Hình chữ nhật có giao điểm hai đường chéo cách đều 4 đỉnh nên luôn nội tiếp đường tròn."},
        {"hoi": "Kì 2 - Độ dài cung tròn bán kính R = 9 cm, số đo cung là 40° bằng:", "lua_chon": ["2π cm", "4π cm", "9π cm", "18π cm"], "dap_an": 0, "giai": "l = (π · 9 · 40) / 180 = 2π cm."},
        {"hoi": "Kì 2 - Diện tích hình quạt tròn bán kính R = 4 cm, góc ở tâm 45° là:", "lua_chon": ["2π cm²", "4π cm²", "8π cm²", "π cm²"], "dap_an": 0, "giai": "S = (π · 16 · 45) / 360 = 2π cm²."},
        {"hoi": "Kì 2 - Một hình trụ có bán kính đáy r = 5 cm, chiều cao h = 6 cm. Thể tích hình trụ là:", "lua_chon": ["150π cm³", "60π cm³", "30π cm³", "75π cm³"], "dap_an": 0, "giai": "V = πr²h = π · 25 · 6 = 150π cm³."},
        {"hoi": "Kì 2 - Một hình trụ có diện tích xung quanh 80π cm², chiều cao h = 8 cm. Bán kính đáy r là:", "lua_chon": ["5 cm", "10 cm", "4 cm", "8 cm"], "dap_an": 0, "giai": "S_xq = 2πrh ⇒ 80π = 2π · r · 8 ⇒ 16r = 80 ⇒ r = 5 cm."},
        {"hoi": "Kì 2 - Một hình trụ có bán kính đáy r = 3 cm, chiều cao h = 7 cm. Diện tích toàn phần là:", "lua_chon": ["60π cm²", "42π cm²", "51π cm²", "21π cm²"], "dap_an": 0, "giai": "S_tp = 2πrh + 2πr² = 42π + 18π = 60π cm²."},
        {"hoi": "Kì 2 - Công thức tính thể tích hình nón có bán kính đáy r và chiều cao h là:", "lua_chon": ["V = (1/3)πr²h", "V = πr²h", "V = (4/3)πr³", "V = πrl"], "dap_an": 0, "giai": "Thể tích hình nón bằng một phần ba diện tích đáy nhân chiều cao."},
        {"hoi": "Kì 2 - Một hình nón có bán kính đáy r = 5 cm, chiều cao h = 12 cm. Diện tích xung quanh là:", "lua_chon": ["65π cm²", "60π cm²", "130π cm²", "25π cm²"], "dap_an": 0, "giai": "l = √(5² + 12²) = 13 cm ⇒ S_xq = πrl = π · 5 · 13 = 65π cm²."},
        {"hoi": "Kì 2 - Một hình nón có bán kính đáy r = 6 cm, chiều cao h = 5 cm. Thể tích hình nón là:", "lua_chon": ["60π cm³", "180π cm³", "30π cm³", "120π cm³"], "dap_an": 0, "giai": "V = (1/3)π · 36 · 5 = 60π cm³."},
        {"hoi": "Kì 2 - Một quả bóng hình cầu có bán kính R = 10 cm. Diện tích mặt ngoài quả bóng là:", "lua_chon": ["400π cm²", "100π cm²", "200π cm²", "800π cm²"], "dap_an": 0, "giai": "S = 4πR² = 4π · 100 = 400π cm²."},
        {"hoi": "Kì 2 - Thể tích hình cầu có đường kính 6 cm là:", "lua_chon": ["36π cm³", "288π cm³", "144π cm³", "12π cm³"], "dap_an": 0, "giai": "R = 3 cm ⇒ V = (4/3)π · 3³ = 36π cm³."},
        {"hoi": "Kì 2 - Khi quay một tam giác vuông quanh một cạnh góc vuông cố định ta được hình gì?", "lua_chon": ["Hình nón", "Hình trụ", "Hình cầu", "Hình chóp"], "dap_an": 0, "giai": "Quay tam giác vuông quanh một cạnh góc vuông tạo thành hình nón."},
        {"hoi": "Kì 2 - Khi quay một hình chữ nhật quanh một cạnh cố định ta được hình gì?", "lua_chon": ["Hình trụ", "Hình nón", "Hình cầu", "Hình hộp"], "dap_an": 0, "giai": "Quay hình chữ nhật quanh một cạnh cố định tạo thành hình trụ."},
        {"hoi": "Kì 1 - Giá trị của biểu thức √(64) − √(36) + √(9) là:", "lua_chon": ["5", "11", "7", "1"], "dap_an": 0, "giai": "8 − 6 + 3 = 5."},
        {"hoi": "Kì 2 - Cho phương trình x² + 5x + 6 = 0 có hai nghiệm x₁, x₂. Tổng x₁ + x₂ và tích x₁·x₂ lần lượt là:", "lua_chon": ["−5 và 6", "5 và 6", "−5 và −6", "5 và −6"], "dap_an": 0, "giai": "Theo Vi-ét: x₁ + x₂ = −b/a = −5 và x₁·x₂ = c/a = 6."},
        {"hoi": "Kì 2 - Một đường tròn bán kính R = 8 cm có diện tích là:", "lua_chon": ["64π cm²", "16π cm²", "32π cm²", "128π cm²"], "dap_an": 0, "giai": "S = πR² = π · 8² = 64π cm²."},
    ]},
    "van": {"ten": "Ngữ văn", "icon": "📖", "thoi_gian": 15, "cau": [
{"hoi": "Kì 1 - Trong truyện ngắn hiện đại, tình huống truyện có vai trò gì?", "lua_chon": ["Làm câu chuyện dài thêm", "Tạo bước ngoặt để bộc lộ bản chất nhân vật và tư tưởng chủ đề", "Thay thế phần mở đầu", "Chỉ dùng để miêu tả thiên nhiên"], "dap_an": 1, "giai": "Tình huống truyện cô đọng, giàu kịch tính giúp nhân vật bộc lộ tính cách và làm nổi bật chủ đề."},
        {"hoi": "Kì 1 - Người kể chuyện ngôi thứ ba (ẩn danh) thường có ưu điểm gì?", "lua_chon": ["Chỉ biết suy nghĩ của một nhân vật", "Linh hoạt quan sát nhiều tuyến nhân vật và sự kiện khách quan", "Không thể miêu tả hành động", "Luôn kể theo trình tự ngược"], "dap_an": 1, "giai": "Ngôi thứ ba giúp bao quát rộng, linh hoạt và giữ độ khách quan cho câu chuyện."},
        {"hoi": "Kì 1 - Yếu tố nào giúp phân biệt văn bản thông tin với văn bản nghị luận?", "lua_chon": ["Văn bản thông tin cung cấp tri thức khách quan; văn bản nghị luận nêu ý kiến, lí lẽ và dẫn chứng thuyết phục", "Văn bản thông tin luôn có vần điệu", "Văn bản nghị luận không có luận điểm", "Hai loại văn bản hoàn toàn giống nhau"], "dap_an": 0, "giai": "Văn bản thông tin chú trọng thông tin chính xác, rõ ràng; văn bản nghị luận chú trọng thuyết phục bằng lập luận."},
        {"hoi": "Kì 1 - Trong văn bản thông tin, cước chú hoặc tài liệu tham khảo có tác dụng gì?", "lua_chon": ["Trang trí cho đẹp trang giấy", "Tăng tính xác thực, minh bạch và giúp người đọc tra cứu nguồn tin", "Thay thế phần sa pô", "Làm gián đoạn mạch đọc"], "dap_an": 1, "giai": "Cước chú và nguồn dẫn giúp kiểm chứng thông tin và mở rộng tri thức."},
        {"hoi": "Kì 1 - Khi đọc hiểu văn bản thông tin có sử dụng bảng biểu hoặc số liệu, ta cần chú ý điều gì?", "lua_chon": ["Bỏ qua số liệu vì khó nhớ", "Đọc kĩ đơn vị đo, xu hướng tăng giảm và mối liên hệ với nội dung chính", "Chỉ xem màu sắc của bảng", "Tự sửa số liệu cho tròn"], "dap_an": 1, "giai": "Hiểu đúng số liệu, đơn vị và xu hướng giúp nắm vững thông tin cốt lõi."},
        {"hoi": "Kì 1 - Điệp ngữ cách quãng có đặc điểm gì?", "lua_chon": ["Lặp lại liên tiếp ngay cạnh nhau", "Lặp lại một từ hoặc cụm từ cách nhau một vài từ ngữ khác", "Chỉ xuất hiện ở cuối mỗi khổ thơ", "Không tạo hiệu quả nhấn mạnh"], "dap_an": 1, "giai": "Điệp ngữ cách quãng lặp lại từ/cụm từ có xen kẽ từ ngữ khác để nhấn mạnh và tạo nhịp."},
        {"hoi": "Kì 1 - Điệp ngữ nối tiếp (điệp ngữ vòng) thường có dạng như thế nào?", "lua_chon": ["Từ cuối câu/vế trước được lặp lại ở đầu câu/vế sau", "Lặp lại ở giữa câu", "Chỉ dùng trong văn xuôi", "Luôn đi kèm dấu chấm than"], "dap_an": 0, "giai": "Điệp ngữ nối tiếp tạo sự liên kết chặt chẽ và gợi cảm giác tiếp nối liên tục."},
        {"hoi": "Kì 1 - Biện pháp đảo ngữ được sử dụng nhằm mục đích chính là gì?", "lua_chon": ["Làm sai ngữ pháp tiếng Việt", "Nhấn mạnh đặc điểm, trạng thái của sự vật và làm câu/thơ sinh động hơn", "Giảm số lượng từ trong câu", "Tránh sử dụng tính từ"], "dap_an": 1, "giai": "Đảo trật tự cú pháp giúp thu hút sự chú ý vào thành phần được đảo lên trước."},
        {"hoi": "Kì 1 - Câu hỏi tu từ thường dùng để:", "lua_chon": ["Hỏi lấy thông tin thực tế", "Khẳng định hoặc phủ định một ý kiến, bộc lộ cảm xúc mà không cần người nghe trả lời", "Kiểm tra trí nhớ người đọc", "Mở đầu cho cuộc phỏng vấn"], "dap_an": 1, "giai": "Câu hỏi tu từ mang sắc thái biểu cảm và khẳng định/phủ định ngầm."},
        {"hoi": "Kì 1 - Trong câu: \"Lòng mẹ bao la như biển Thái Bình\", từ \"như\" giữ vai trò gì?", "lua_chon": ["Quan hệ từ chỉ nguyên nhân", "Từ so sánh trong biện pháp tu từ so sánh", "Khởi ngữ", "Thành phần phụ chú"], "dap_an": 1, "giai": "'Như' là từ so sánh nối vế được so sánh với vế so sánh."},
        {"hoi": "Kì 1 - Thành phần gọi – đáp dùng để làm gì?", "lua_chon": ["Giải thích từ khó", "Mở đầu hoặc duy trì cuộc thoại, thể hiện thái độ giao tiếp", "Nêu đề tài của câu", "Thay thế vị ngữ"], "dap_an": 1, "giai": "Thành phần gọi – đáp hướng tới người đối thoại để bắt đầu hoặc giữ mạch giao tiếp."},
        {"hoi": "Kì 1 - Trong câu: \"Thưa cô, em xin phép trả lời câu hỏi ạ\", cụm từ \"Thưa cô\" là:", "lua_chon": ["Thành phần gọi – đáp", "Khởi ngữ", "Thành phần tình thái", "Thành phần phụ chú"], "dap_an": 0, "giai": "'Thưa cô' là lời gọi thể hiện sự lễ phép khi giao tiếp."},
        {"hoi": "Kì 1 - Từ ngữ nào dưới đây thường dùng làm thành phần tình thái?", "lua_chon": ["Chắc chắn, hình như, có lẽ", "A, ôi, than ôi", "Vâng, dạ, thưa", "Này, ơi"], "dap_an": 0, "giai": "Các từ như 'chắc chắn', 'hình như', 'có lẽ' biểu thị mức độ tin cậy của sự việc."},
        {"hoi": "Kì 1 - Phép liên tưởng trong liên kết câu dựa trên cơ sở nào?", "lua_chon": ["Lặp nguyên văn từ ngữ", "Liên kết các từ ngữ cùng trường nghĩa hoặc có quan hệ gần gũi về ý nghĩa/thực tế", "Chỉ dùng liên từ 'và', 'nhưng'", "Đảo ngược trật tự các câu"], "dap_an": 1, "giai": "Phép liên tưởng dùng từ ngữ có mối liên hệ ý nghĩa, trường từ vựng để gắn kết câu."},
        {"hoi": "Kì 1 - Đoạn văn: \"Mùa thu Hà Nội thật đẹp. Gió heo may khẽ lướt qua từng hàng cây cổ thụ\" sử dụng phép liên kết nào nổi bật?", "lua_chon": ["Phép lặp", "Phép liên tưởng (trường từ vựng mùa thu)", "Phép nối", "Không có liên kết"], "dap_an": 1, "giai": "'Mùa thu Hà Nội', 'gió heo may', 'hàng cây cổ thụ' gợi liên tưởng thống nhất về bức tranh mùa thu."},
        {"hoi": "Kì 1 - Khi viết đoạn văn nghị luận xã hội, lỗi \"lạc đề\" xảy ra khi nào?", "lua_chon": ["Dẫn chứng quá ngắn gọn", "Nội dung đoạn văn không tập trung giải quyết đúng vấn đề nghị luận đặt ra", "Sử dụng câu ghép", "Có sử dụng biện pháp so sánh"], "dap_an": 1, "giai": "Lạc đề là viết lệch hoặc không bám sát trọng tâm vấn đề cần bàn luận."},
        {"hoi": "Kì 1 - Trong nghị luận xã hội, giải pháp đề xuất cần đảm bảo yếu tố nào?", "lua_chon": ["Mơ hồ, chung chung", "Thiết thực, khả thi và gắn với nguyên nhân của vấn đề", "Chỉ đổ lỗi cho hoàn cảnh", "Không cần liên hệ thực tế"], "dap_an": 1, "giai": "Giải pháp thuyết phục phải cụ thể, khả thi và giải quyết trúng nguyên nhân."},
        {"hoi": "Kì 1 - Khi bàn về một hiện tượng đời sống có cả mặt tích cực và hạn chế, người viết cần:", "lua_chon": ["Chỉ nêu một phía cực đoan", "Nhìn nhận khách quan, toàn diện cả lợi ích và mặt trái/hạn chế", "Bỏ qua thực tế", "Dùng lời lẽ mỉa mai cá nhân"], "dap_an": 1, "giai": "Cách tiếp cận hai chiều, khách quan giúp lập luận sâu sắc và đáng tin cậy."},
        {"hoi": "Kì 1 - Trong bài nghị luận văn học về một nhân vật, luận điểm nào thường cần làm rõ?", "lua_chon": ["Giá bìa của cuốn sách", "Phẩm chất, tính cách, diễn biến tâm lí và ý nghĩa của nhân vật qua các chi tiết tiêu biểu", "Số trang in của tác phẩm", "Tên nhà in"], "dap_an": 1, "giai": "Phân tích nhân vật cần bám vào hành động, lời nói, tâm lí và nghệ thuật khắc họa."},
        {"hoi": "Kì 1 - Nhận xét \"Nghệ thuật xây dựng nhân vật sinh động, ngôn ngữ giàu hình ảnh\" thuộc phần nào trong phân tích tác phẩm?", "lua_chon": ["Khía cạnh nghệ thuật của vấn đề nghị luận", "Thông tin hành chính", "Danh mục từ điển", "Tóm tắt tiểu sử"], "dap_an": 0, "giai": "Đây là nhận định về phương diện nghệ thuật góp phần làm nổi bật nội dung."},
        {"hoi": "Kì 1 - Dấu ngoặc kép trong câu: \"Bác Hồ từng căn dặn: 'Non sông Việt Nam có trở nên tươi đẹp hay không...'\" dùng để:", "lua_chon": ["Đánh dấu lời dẫn trực tiếp", "Tách trạng ngữ", "Đánh dấu câu hỏi", "Kết thúc đoạn văn"], "dap_an": 0, "giai": "Dấu ngoặc kép đánh dấu lời nói trực tiếp được trích dẫn nguyên văn."},
        {"hoi": "Kì 1 - Dấu ngoặc kép còn có tác dụng nào sau đây?", "lua_chon": ["Đánh dấu từ ngữ được hiểu theo nghĩa đặc biệt, mỉa mai hoặc tên tác phẩm/báo chí", "Thay thế dấu chấm hết câu", "Ngăn cách chủ ngữ và vị ngữ", "Đánh dấu câu cảm thán"], "dap_an": 0, "giai": "Dấu ngoặc kép thường đánh dấu từ ngữ mang sắc thái đặc biệt hoặc tên gọi riêng."},
        {"hoi": "Kì 1 - Dấu gạch ngang trong câu: \"Lan – lớp trưởng lớp 9A – luôn gương mẫu trong học tập\" có tác dụng:", "lua_chon": ["Đánh dấu bộ phận chú thích/phụ chú trong câu", "Thay thế dấu chấm hỏi", "Nối hai câu độc lập không quan hệ", "Đánh dấu từ mượn"], "dap_an": 0, "giai": "Hai dấu gạch ngang tách thành phần phụ chú giải thích thêm về 'Lan'."},
        {"hoi": "Kì 1 - Khi đọc hiểu một văn bản truyện, câu hỏi \"Nhân vật chính bộc lộ phẩm chất gì qua chi tiết...?\" yêu cầu ta:", "lua_chon": ["Đoán mò ngẫu nhiên", "Chỉ ra ý nghĩa của chi tiết và suy luận phẩm chất nhân vật một cách hợp lí", "Chép lại toàn bộ đoạn văn", "Đổi tên nhân vật"], "dap_an": 1, "giai": "Cần kết nối chi tiết cụ thể trong văn bản với phẩm chất, thái độ của nhân vật."},
        {"hoi": "Kì 1 - Thông điệp của một văn bản văn học thường được rút ra từ đâu?", "lua_chon": ["Chỉ từ nhan đề", "Từ hệ thống sự kiện, nhân vật, hình ảnh và tư tưởng mà tác giả gửi gắm", "Từ số lượng câu văn", "Từ trang mục lục"], "dap_an": 1, "giai": "Thông điệp là bài học, tư tưởng sâu sắc kết tinh từ toàn bộ nội dung và nghệ thuật tác phẩm."},
        {"hoi": "Kì 1 - Khi trả lời câu hỏi đọc hiểu \"Em có đồng tình với quan điểm của tác giả không? Vì sao?\", cách làm tốt nhất là:", "lua_chon": ["Chỉ ghi 'Có' hoặc 'Không'", "Nêu rõ quan điểm (đồng tình/không đồng tình/đồng tình một phần) và đưa ra lí lẽ thuyết phục, hợp lí", "Viết lan man ngoài chủ đề", "Sao chép nguyên văn câu cuối"], "dap_an": 1, "giai": "Câu hỏi nêu ý kiến cần thái độ rõ ràng kèm lí giải chặt chẽ, nhân văn."},
        {"hoi": "Kì 1 - Từ \"ngọt\" trong \"lời nói ngọt ngào\" thuộc loại nghĩa nào?", "lua_chon": ["Nghĩa gốc", "Nghĩa chuyển (ẩn dụ chuyển đổi cảm giác)", "Từ đồng âm", "Từ Hán Việt"], "dap_an": 1, "giai": "'Ngọt' vốn chỉ vị giác, chuyển sang chỉ lời nói dễ nghe, dịu dàng là ẩn dụ chuyển đổi cảm giác."},
        {"hoi": "Kì 1 - Từ \"tay\" trong \"tay vợt xuất sắc\" là hiện tượng:", "lua_chon": ["Từ đồng âm", "Từ chuyển nghĩa (hoán dụ chỉ người chơi thể thao)", "Nghĩa gốc", "Từ láy"], "dap_an": 1, "giai": "'Tay vợt' dùng bộ phận/vật gắn với hoạt động để chỉ người chơi môn thể thao đó."},
        {"hoi": "Kì 1 - Hiện tượng đồng âm khác với từ nhiều nghĩa ở điểm nào?", "lua_chon": ["Từ đồng âm có các nghĩa không liên quan đến nhau; từ nhiều nghĩa có mối liên hệ từ nghĩa gốc", "Từ đồng âm viết khác nhau", "Từ nhiều nghĩa không có nghĩa gốc", "Không có sự khác biệt"], "dap_an": 0, "giai": "Từ nhiều nghĩa có sự liên kết nội tại giữa nghĩa gốc và nghĩa chuyển; từ đồng âm trùng âm nhưng khác nghĩa hẳn."},
        {"hoi": "Kì 1 - Cặp từ nào sau đây là từ đồng âm?", "lua_chon": ["Đường (con đường) – đường (chất ngọt)", "Mũi (bộ phận cơ thể) – mũi (mũi thuyền)", "Chân (chân người) – chân (chân núi)", "Sáng (ánh sáng) – sáng (buổi sáng)"], "dap_an": 0, "giai": "'Đường' (đường đi) và 'đường' (gia vị) là hai từ đồng âm khác nghĩa, không liên hệ nguồn gốc."},
        {"hoi": "Kì 1 - Trong thơ ca, việc dùng từ ngữ gợi hình, gợi cảm giúp ích gì?", "lua_chon": ["Làm câu thơ khó hiểu hơn", "Tái hiện rõ nét hình ảnh, âm thanh, sắc thái và khơi gợi cảm xúc thẩm mĩ", "Giảm tính nhạc của bài thơ", "Thay thế mạch cảm xúc"], "dap_an": 1, "giai": "Từ gợi hình, gợi cảm làm tăng sức biểu đạt, giúp người đọc hình dung và rung động sâu hơn."},
        {"hoi": "Kì 1 - Nhịp thơ có vai trò gì trong việc thể hiện nội dung bài thơ?", "lua_chon": ["Chỉ để trang trí hình thức", "Góp phần diễn tả tâm trạng, nhịp điệu cảm xúc và tạo nhạc tính cho bài thơ", "Không liên quan đến cảm xúc", "Chỉ có ở thơ tự do"], "dap_an": 1, "giai": "Nhịp thơ linh hoạt hoặc dồn dập thường gắn chặt với trạng thái tâm lí của nhân vật trữ tình."},
        {"hoi": "Kì 1 - Hình ảnh thơ mang tính biểu tượng thường có đặc điểm gì?", "lua_chon": ["Chỉ mang nghĩa đen đơn thuần", "Chứa đựng tầng ý nghĩa sâu xa, khái quát về tư tưởng hoặc tâm trạng của tác giả", "Không có giá trị gợi liên tưởng", "Chỉ dùng trong văn xuôi"], "dap_an": 1, "giai": "Hình ảnh biểu tượng kết tinh nhiều tầng nghĩa, làm giàu chiều sâu tư tưởng cho câu thơ."},
        {"hoi": "Kì 1 - Khi tóm tắt một văn bản tự sự, yêu cầu quan trọng nhất là gì?", "lua_chon": ["Kể thêm tình tiết mới", "Trình bày ngắn gọn, trung thành với cốt truyện, giữ đúng sự kiện chính và nhân vật quan trọng", "Chép lại nguyên văn từng câu", "Bỏ qua kết thúc truyện"], "dap_an": 1, "giai": "Tóm tắt cần ngắn gọn, cô đọng nhưng đủ ý chính và đúng bản chất văn bản."},
        {"hoi": "Kì 1 - Trong văn bản nghị luận, nếu thiếu dẫn chứng hoặc dẫn chứng không phù hợp sẽ dẫn đến hậu quả gì?", "lua_chon": ["Bài viết thêm sinh động", "Lập luận thiếu sức thuyết phục, dễ bị cho là suy đoán chủ quan", "Tăng tính khách quan", "Mở rộng được luận điểm"], "dap_an": 1, "giai": "Dẫn chứng là cơ sở thực tế củng cố lí lẽ; thiếu hoặc sai lệch sẽ làm giảm sức thuyết phục."},
        {"hoi": "Kì 1 - Câu ghép \"Tuy đường xa và trời tối, nhưng các chiến sĩ vẫn hành quân đúng giờ\" biểu thị quan hệ gì?", "lua_chon": ["Tương phản (nhượng bộ – tăng tiến/đối lập)", "Nguyên nhân – kết quả", "Điều kiện – kết quả", "Liệt kê"], "dap_an": 0, "giai": "Cặp quan hệ từ 'Tuy... nhưng...' biểu thị quan hệ tương phản."},
        {"hoi": "Kì 1 - Câu ghép \"Nếu trời tạnh ráo, chúng tôi sẽ đi dã ngoại\" biểu thị quan hệ gì?", "lua_chon": ["Điều kiện – kết quả", "Nguyên nhân – kết quả", "Tương phản", "Tăng tiến"], "dap_an": 0, "giai": "'Nếu... (thì)...' biểu thị quan hệ điều kiện – kết quả."},
        {"hoi": "Kì 1 - Câu ghép \"Vì trời mưa lớn nên đường bị ngập sâu\" biểu thị quan hệ gì?", "lua_chon": ["Nguyên nhân – kết quả", "Tương phản", "Điều kiện – kết quả", "Tăng tiến"], "dap_an": 0, "giai": "'Vì... nên...' nêu rõ nguyên nhân dẫn đến kết quả."},
        {"hoi": "Kì 1 - Trong câu văn, dấu phẩy có tác dụng gì khi đứng sau trạng ngữ?", "lua_chon": ["Tách trạng ngữ với các thành phần chính của câu", "Kết thúc câu văn", "Đánh dấu lời thoại", "Thay thế dấu ngoặc kép"], "dap_an": 0, "giai": "Dấu phẩy ngăn cách trạng ngữ giúp câu rõ ràng, dễ đọc và ngắt nhịp hợp lí."},
        {"hoi": "Kì 1 - Khi viết đoạn văn nghị luận, phần mở đoạn cần làm được điều gì?", "lua_chon": ["Trình bày toàn bộ dẫn chứng chi tiết", "Giới thiệu vấn đề nghị luận một cách tự nhiên, rõ ràng", "Kể lại một câu chuyện dài", "Liệt kê tài liệu tham khảo"], "dap_an": 1, "giai": "Mở đoạn nêu đúng vấn đề cần bàn luận và tạo sự dẫn dắt cho toàn đoạn."},
        {"hoi": "Kì 1 - Phần kết đoạn của đoạn văn nghị luận xã hội thường có nhiệm vụ gì?", "lua_chon": ["Mở ra một vấn đề hoàn toàn khác", "Khẳng định lại vấn đề, rút ra bài học nhận thức và hành động cho bản thân", "Chép lại nguyên văn mở đoạn", "Đặt câu hỏi bỏ ngỏ không giải đáp"], "dap_an": 1, "giai": "Kết đoạn chốt lại vấn đề và gửi gắm định hướng hành động, thông điệp tích cực."},
        {"hoi": "Kì 1 - Trong văn bản thông tin, nhan đề có vai trò gì quan trọng?", "lua_chon": ["Chỉ để chiếm chỗ ở đầu trang", "Khái quát nội dung chính và thu hút sự chú ý của người đọc", "Thay thế phần kết luận", "Là lời đối thoại giữa nhân vật"], "dap_an": 1, "giai": "Nhan đề tốt giúp người đọc nắm nhanh chủ đề và tạo hứng thú đọc văn bản."},
        {"hoi": "Kì 1 - Sa pô (đoạn giới thiệu ngắn dưới nhan đề báo chí/văn bản thông tin) có tác dụng gì?", "lua_chon": ["Tóm tắt thông tin cốt lõi, nêu bật ý chính để dẫn dắt vào bài", "Giải thích từ ngữ cuối bài", "Thay thế bảng số liệu", "Là phần kết thúc văn bản"], "dap_an": 0, "giai": "Sa pô nêu tóm lược trọng tâm và kích thích người đọc tiếp tục theo dõi."},
        {"hoi": "Kì 1 - Khi phân tích biện pháp tu từ trong một câu thơ/câu văn, trình tự nào đầy đủ và hiệu quả?", "lua_chon": ["Chỉ gọi tên biện pháp", "Chỉ ra từ ngữ/hình ảnh tạo biện pháp → gọi tên biện pháp → phân tích tác dụng gợi hình, gợi cảm và nhấn mạnh ý", "Đếm số chữ trong câu", "Viết cảm nghĩ chung chung không dẫn từ ngữ"], "dap_an": 1, "giai": "Đủ 3 bước: chỉ rõ biểu hiện – gọi tên – phân tích tác dụng nội dung và nghệ thuật."},
        {"hoi": "Kì 1 - Điểm giống nhau giữa ẩn dụ và hoán dụ là gì?", "lua_chon": ["Đều là phương thức chuyển nghĩa dựa trên sự liên tưởng và đều làm tăng sức gợi hình, gợi cảm", "Đều dựa trên sự tương đồng về hình dáng", "Đều dùng từ 'như' hoặc 'tựa'", "Đều là từ đồng âm"], "dap_an": 0, "giai": "Cả hai đều chuyển nghĩa qua liên tưởng và tăng giá trị biểu đạt; khác ở cơ sở liên tưởng (tương đồng vs gần gũi)."},
        {"hoi": "Kì 1 - Điểm khác nhau cơ bản giữa ẩn dụ và hoán dụ là gì?", "lua_chon": ["Ẩn dụ dựa trên nét tương đồng; hoán dụ dựa trên mối quan hệ gần gũi (bộ phận – toàn thể, vật chứa – vật bị chứa...)", "Ẩn dụ luôn có từ so sánh; hoán dụ không có", "Hoán dụ chỉ dùng trong thơ; ẩn dụ chỉ dùng trong văn xuôi", "Không có điểm khác nhau"], "dap_an": 0, "giai": "Phân biệt rõ ẩn dụ (tương đồng) và hoán dụ (gần gũi) giúp giải bài tập tiếng Việt chính xác."},
        {"hoi": "Kì 1 - Trong câu: \"Cả lớp vỗ tay rào rào chúc mừng bạn Minh\", từ \"Cả lớp\" là hình ảnh:", "lua_chon": ["Hoán dụ (chỉ toàn thể học sinh trong lớp)", "Ẩn dụ", "So sánh", "Nói quá"], "dap_an": 0, "giai": "'Cả lớp' chỉ tập thể học sinh đang có mặt trong lớp học."},
        {"hoi": "Kì 1 - Liệt kê tăng tiến khác liệt kê không tăng tiến ở điểm nào?", "lua_chon": ["Các vế/yếu tố được sắp xếp theo mức độ tăng dần hoặc giảm dần về ý nghĩa, quy mô, sắc thái", "Không dùng dấu phẩy", "Chỉ dùng hai từ", "Chỉ dùng trong văn bản khoa học"], "dap_an": 0, "giai": "Liệt kê tăng tiến có sự sắp xếp theo thang bậc mức độ/sắc thái."},
        {"hoi": "Kì 1 - Trong câu: \"Sức mạnh của đoàn kết có thể vượt qua mọi khó khăn, thử thách, gian nan\", cách sắp xếp từ ngữ tạo hiệu quả gì?", "lua_chon": ["Nhấn mạnh sắc thái và mức độ thử thách", "Làm câu văn rời rạc", "Giảm ý nghĩa câu", "Thay đổi chủ ngữ"], "dap_an": 0, "giai": "Liệt kê giúp nhấn mạnh tính chất thử thách và sức mạnh vượt qua."},
        {"hoi": "Kì 1 - Khi trình bày ý kiến phản biện trong thảo luận hoặc nghị luận, thái độ nào cần được giữ vững?", "lua_chon": ["Tôn trọng, khách quan, lập luận dựa trên lí lẽ và bằng chứng", "Công kích cá nhân người có ý kiến khác", "Gạt bỏ mọi ý kiến trái chiều mà không giải thích", "Nói lan man lạc đề"], "dap_an": 0, "giai": "Phản biện xây dựng luôn tôn trọng đối thoại và dựa trên lí lẽ, dẫn chứng xác đáng."},
        {"hoi": "Kì 1 - Yếu tố nào giúp đoạn văn nghị luận đảm bảo tính mạch lạc?", "lua_chon": ["Các câu cùng hướng về chủ đề và sắp xếp theo trình tự hợp lí", "Mỗi câu nói một chuyện khác nhau", "Dùng thật nhiều từ khó", "Không có dấu câu"], "dap_an": 0, "giai": "Mạch lạc thể hiện ở sự thống nhất chủ đề và trình tự sắp xếp ý rõ ràng, logic."},
        {"hoi": "Kì 1 - Yếu tố nào giúp đoạn văn nghị luận đảm bảo tính liên kết?", "lua_chon": ["Sử dụng hợp lí các phép liên kết (lặp, thế, nối, liên tưởng) giữa câu với câu, đoạn với đoạn", "Viết thật dài trên 500 chữ", "Lặp lại một câu ở đầu và cuối", "Tránh dùng từ nối"], "dap_an": 0, "giai": "Liên kết giúp các câu, đoạn nối kết chặt chẽ về mặt ngôn ngữ và ý nghĩa."},
        {"hoi": "Kì 1 - Khi đọc một văn bản có yếu tố miêu tả kết hợp biểu cảm, người đọc cần chú ý:", "lua_chon": ["Cảnh vật/sự việc được miêu tả như thế nào và bộc lộ tình cảm gì của người viết", "Chỉ đếm số tính từ", "Bỏ qua phần cảm xúc", "Tóm tắt thành một từ"], "dap_an": 0, "giai": "Miêu tả làm nền cho cảm xúc; nhận ra sự hòa quyện ấy giúp hiểu sâu tâm hồn người viết."},
        {"hoi": "Kì 1 - Từ ngữ địa phương trong tác phẩm văn học thường có tác dụng gì?", "lua_chon": ["Gợi không gian vùng miền, tính cách nhân vật hoặc sắc thái văn hóa đặc trưng", "Luôn làm người đọc không hiểu gì", "Thay thế toàn bộ tiếng Việt phổ thông", "Là lỗi chính tả"], "dap_an": 0, "giai": "Từ địa phương đúng chỗ giúp tác phẩm đậm màu sắc vùng miền và chân thực hơn."},
        {"hoi": "Kì 1 - Biệt ngữ xã hội thường xuất hiện ở đối tượng hoặc nhóm nào?", "lua_chon": ["Một tầng lớp, nhóm tuổi, nghề nghiệp hoặc cộng đồng nhất định", "Tất cả mọi người trong mọi hoàn cảnh", "Chỉ trong từ điển cổ", "Chỉ trong văn bản pháp luật"], "dap_an": 0, "giai": "Biệt ngữ xã hội gắn với đặc trưng giao tiếp của một nhóm người hoặc lĩnh vực cụ thể."},
        {"hoi": "Kì 1 - Khi gặp từ ngữ chuyên ngành hoặc thuật ngữ trong văn bản đọc hiểu, ta nên:", "lua_chon": ["Dựa vào ngữ cảnh, giải thích từ hoặc tra cứu để hiểu đúng khái niệm gắn với lĩnh vực đó", "Đoán đại theo cảm tính", "Bỏ qua toàn bộ câu chứa từ đó", "Thay bằng từ tiếng Anh ngẫu nhiên"], "dap_an": 0, "giai": "Hiểu đúng thuật ngữ giúp nắm chính xác nội dung chuyên môn của văn bản."},
        {"hoi": "Kì 1 - Trong thơ trữ tình, \"nhân vật trữ tình\" là ai?", "lua_chon": ["Người trực tiếp bộc lộ cảm xúc, suy nghĩ và tâm trạng trong bài thơ", "Nhân vật phản diện trong truyện dài", "Người in sách", "Nhân vật chỉ xuất hiện ở lời tựa"], "dap_an": 0, "giai": "Nhân vật trữ tình là chủ thể cảm xúc, suy tư xuyên suốt bài thơ (không đồng nhất hoàn toàn với tác giả)."},
        {"hoi": "Kì 1 - Khi phân tích một khổ thơ, việc gắn hình ảnh thơ với hoàn cảnh sáng tác giúp gì?", "lua_chon": ["Hiểu sâu hơn bối cảnh lịch sử, tâm thế và chiều sâu ý nghĩa của câu thơ", "Làm sai lệch nội dung bài thơ", "Không cần đọc câu thơ nữa", "Chỉ để nhớ năm sinh tác giả"], "dap_an": 0, "giai": "Bối cảnh sáng tác giúp làm sáng tỏ tầng ý nghĩa gắn với thời đại và tâm trạng nhà thơ."},
        {"hoi": "Kì 1 - Trong bài nghị luận xã hội về \"lòng biết ơn\", dẫn chứng nào phù hợp và giàu sức thuyết phục?", "lua_chon": ["Trân trọng công lao cha mẹ, thầy cô, thế hệ đi trước và thể hiện bằng những việc làm thiết thực hằng ngày", "Chỉ nói suông không có hành động", "So sánh hơn thua vật chất", "Kể chuyện cười không liên quan"], "dap_an": 0, "giai": "Lòng biết ơn gắn với sự trân trọng và hành động đền đáp thiết thực trong đời sống."},
        {"hoi": "Kì 1 - Trong bài nghị luận xã hội về \"tinh thần tự học\", ý nào là luận điểm cốt lõi?", "lua_chon": ["Tự học giúp chủ động chiếm lĩnh tri thức, rèn tính kiên trì và thích ứng với sự thay đổi", "Tự học nghĩa là không cần thầy cô và bạn bè", "Chỉ học khi sắp kiểm tra", "Học vẹt cho qua chuyện"], "dap_an": 0, "giai": "Tự học là quá trình chủ động, bền bỉ tiếp thu và vận dụng kiến thức."},
        {"hoi": "Kì 1 - Lỗi dùng từ phổ biến khi làm bài viết là gì?", "lua_chon": ["Dùng từ không đúng nghĩa, sai sắc thái biểu cảm hoặc lặp từ không cần thiết", "Dùng từ đúng ngữ cảnh", "Có sử dụng từ ghép", "Có dùng dấu câu hợp lí"], "dap_an": 0, "giai": "Dùng sai nghĩa, sai sắc thái hoặc lặp từ vụng về làm câu văn thiếu chính xác, thiếu tự nhiên."},
        {"hoi": "Kì 1 - Lỗi ngữ pháp thường gặp trong bài viết của học sinh là:", "lua_chon": ["Câu thiếu chủ ngữ hoặc vị ngữ, sắp xếp sai trật tự từ, dùng sai quan hệ từ", "Câu đầy đủ thành phần nòng cốt", "Câu có trạng ngữ chỉ thời gian", "Câu có giải thích rõ ràng"], "dap_an": 0, "giai": "Thiếu thành phần chính hoặc nối sai quan hệ từ khiến câu mơ hồ, khó hiểu."},
        {"hoi": "Kì 1 - Khi soát lỗi bài viết trước khi nộp, bước nào nên làm?", "lua_chon": ["Đọc lại toàn bộ bài để kiểm tra chính tả, dùng từ, ngữ pháp, dấu câu và mức độ bám đề", "Gấp vở nộp ngay không xem lại", "Xóa hết phần kết bài", "Viết thêm ý lạc đề"], "dap_an": 0, "giai": "Rà soát kĩ giúp phát hiện và sửa kịp thời các lỗi diễn đạt, chính tả và bám sát yêu cầu đề."},
        {"hoi": "Kì 1 - Trong truyện kể, điểm nhìn trần thuật có thể dịch chuyển như thế nào?", "lua_chon": ["Từ người kể chuyện sang nhân vật, từ bên ngoài sang bên trong tâm lí nhân vật", "Không bao giờ thay đổi", "Chỉ nằm ở dấu chấm câu", "Chỉ xuất hiện ở tên truyện"], "dap_an": 0, "giai": "Dịch chuyển điểm nhìn giúp câu chuyện đa chiều, sinh động và giàu chiều sâu tâm lí."},
        {"hoi": "Kì 1 - Khi đọc một văn bản có yếu tố trữ tình trong văn xuôi, ta cảm nhận được:", "lua_chon": ["Chất thơ, sự rung động tinh tế và vẻ đẹp cảm xúc ẩn sau sự việc, cảnh vật", "Sự khô khan, liệt kê máy móc", "Chỉ có số liệu thống kê", "Không có hình ảnh"], "dap_an": 0, "giai": "Chất trữ tình tạo nên sự mềm mại, sâu lắng và giàu cảm xúc cho văn xuôi."},
        {"hoi": "Kì 1 - Trong một đoạn văn nghị luận, nếu đưa quá nhiều dẫn chứng mà thiếu phân tích, lập luận sẽ ra sao?", "lua_chon": ["Dẫn chứng bị rời rạc, khó làm nổi bật luận điểm", "Luận điểm tự sáng tỏ mà không cần lí lẽ", "Bài viết ngắn hơn", "Không ảnh hưởng gì"], "dap_an": 0, "giai": "Dẫn chứng cần được phân tích gắn với luận điểm để chứng minh rõ ràng thay vì liệt kê thô."},
        {"hoi": "Kì 1 - Ngược lại, nếu chỉ có lí lẽ chung chung mà thiếu dẫn chứng cụ thể, đoạn văn sẽ:", "lua_chon": ["Khô khan, thiếu tính thực tiễn và sức thuyết phục", "Rất sinh động và hấp dẫn", "Đầy đủ mọi yêu cầu", "Tăng tính khách quan"], "dap_an": 0, "giai": "Lí lẽ kết hợp dẫn chứng tiêu biểu mới tạo nên sức nặng lập luận."},
        {"hoi": "Kì 1 - Khi viết bài phân tích một tác phẩm văn học, cách mở bài trực tiếp là:", "lua_chon": ["Đi thẳng vào giới thiệu tác giả, tác phẩm và vấn đề cần nghị luận", "Kể một câu chuyện dài 10 câu không liên quan", "Đặt câu hỏi vô nghĩa", "Đưa phần kết luận lên đầu"], "dap_an": 0, "giai": "Mở bài trực tiếp ngắn gọn, rõ ràng, nêu trúng vấn đề trọng tâm ngay từ đầu."},
        {"hoi": "Kì 1 - Cách mở bài gián tiếp có ưu điểm gì?", "lua_chon": ["Tạo sự lôi cuốn, gợi mở tự nhiên từ một ý tưởng, câu danh ngôn hoặc trải nghiệm liên quan trước khi dẫn vào vấn đề", "Không cần nêu tên tác phẩm hoặc vấn đề", "Luôn dài hơn thân bài", "Khó hiểu với người đọc"], "dap_an": 0, "giai": "Mở bài gián tiếp khéo léo dẫn dắt vào chủ đề nhưng vẫn phải đảm bảo rõ ràng, không lan man."},
        {"hoi": "Kì 1 - Trong văn bản thông tin giới thiệu một di tích, danh thắng hoặc hiện tượng tự nhiên, yếu tố nào thường xuất hiện?", "lua_chon": ["Vị trí, đặc điểm nổi bật, giá trị lịch sử – văn hóa – khoa học và thông tin minh họa", "Cốt truyện hư cấu có yếu tố phép thuật", "Lời thoại nhân vật tưởng tượng", "Khổ thơ lục bát"], "dap_an": 0, "giai": "Văn bản thông tin giới thiệu đối tượng thường cung cấp đặc điểm, giá trị và thông tin xác thực."},
        {"hoi": "Kì 1 - Khi đọc văn bản nghị luận, việc xác định \"luận điểm\" giúp ta:", "lua_chon": ["Nắm được hệ thống ý chính, tư tưởng chủ đạo mà người viết muốn khẳng định", "Biết được số trang của sách", "Đếm số dấu phẩy", "Đổi nội dung văn bản"], "dap_an": 0, "giai": "Luận điểm là xương sống của văn bản nghị luận, giúp người đọc nắm bắt mạch tư duy."},
        {"hoi": "Kì 1 - Trong câu: \"Dường như tiếng suối reo đang hòa cùng tiếng hát của núi rừng\", từ \"Dường như\" cho biết:", "lua_chon": ["Ấn tượng, cảm nhận mang tính phỏng đoán, rung cảm của người nghe", "Sự khẳng định tuyệt đối bằng số liệu", "Lời gọi người khác", "Dấu hiệu kết thúc đoạn"], "dap_an": 0, "giai": "'Dường như' diễn tả cảm nhận tinh tế, chưa khẳng định tuyệt đối."},
        {"hoi": "Kì 1 - Khi viết văn bản nghị luận, việc sử dụng từ ngữ chuyển ý ở đầu đoạn/câu có tác dụng gì?", "lua_chon": ["Giúp mạch lập luận trôi chảy, rõ ràng các bước triển khai ý", "Làm đứt gãy mạch văn", "Tăng số lượng từ thừa", "Thay thế dẫn chứng"], "dap_an": 0, "giai": "Từ ngữ chuyển ý giúp người đọc theo dõi dễ dàng sự phát triển của luận điểm."},
        {"hoi": "Kì 1 - Trong đọc hiểu văn bản truyện, khi nhân vật rơi vào hoàn cảnh khó khăn, việc phân tích hành động của nhân vật giúp:", "lua_chon": ["Hiểu rõ bản lĩnh, tính cách và thông điệp sống của tác giả", "Bỏ qua diễn biến cốt truyện", "Thay đổi kết thúc truyện", "Chỉ chú ý ngoại hình"], "dap_an": 0, "giai": "Hành động trong thử thách thường bộc lộ rõ nhất phẩm chất và giá trị sống của nhân vật."},
        {"hoi": "Kì 1 - Trong tiếng Việt, khi nào cần sử dụng dấu hai chấm?", "lua_chon": ["Trước lời dẫn trực tiếp, lời giải thích/liệt kê làm rõ ý cho phần trước", "Giữa chủ ngữ và vị ngữ ngắn", "Sau mỗi danh từ", "Thay cho dấu phẩy thông thường"], "dap_an": 0, "giai": "Dấu hai chấm báo hiệu phần giải thích, liệt kê hoặc lời dẫn trực tiếp."},
        {"hoi": "Kì 1 - Trong văn bản nghị luận xã hội về \"tinh thần trách nhiệm\", biểu hiện nào cho thấy một người có trách nhiệm?", "lua_chon": ["Dám nhận phần việc của mình, làm đến cùng và chịu trách nhiệm về kết quả, không đổ lỗi", "Né tránh khi gặp sự cố", "Đùn đẩy việc khó cho người khác", "Làm qua loa cho xong"], "dap_an": 0, "giai": "Tinh thần trách nhiệm thể hiện qua sự chủ động, cam kết và dám chịu trách nhiệm với hành động của mình."},
        {"hoi": "Kì 1 - Trong văn bản văn học, nhan đề đôi khi mang nghĩa hàm ẩn. Cách hiểu nhan đề chính xác là:", "lua_chon": ["Kết hợp cả nghĩa bề mặt và tầng nghĩa sâu xa gắn với chủ đề, hình tượng trung tâm của tác phẩm", "Chỉ dịch nghĩa từng từ tách rời", "Bỏ qua nhan đề khi đọc", "Suy diễn hoàn toàn không căn cứ"], "dap_an": 0, "giai": "Nhan đề thường cô đọng chủ đề hoặc hình tượng cốt lõi của tác phẩm."},
        {"hoi": "Kì 1 - Khi đọc một đoạn thơ có nhiều hình ảnh tương phản (sáng – tối, lạnh – ấm, chia xa – sum họp), tác dụng thường thấy là:", "lua_chon": ["Làm nổi bật sự đối lập về hoàn cảnh hoặc tâm trạng, tăng sức gợi cảm", "Làm mờ nhạt ý thơ", "Khiến câu thơ thiếu vần", "Không mang ý nghĩa gì"], "dap_an": 0, "giai": "Tương phản làm bật lên sự chênh lệch, khắc khoải hoặc niềm khát khao mãnh liệt."},
        {"hoi": "Kì 1 - Trong bài viết nghị luận văn học, để tránh kể lại cốt truyện quá dài, ta cần:", "lua_chon": ["Chỉ nhắc ngắn gọn sự kiện/chi tiết phục vụ trực tiếp cho việc làm sáng tỏ luận điểm", "Kể lại từ đầu đến cuối mọi chi tiết nhỏ", "Bỏ hết dẫn chứng từ văn bản", "Viết thành một truyện ngắn khác"], "dap_an": 0, "giai": "Phân tích văn học lấy sự kiện/chi tiết làm căn cứ lập luận chứ không biến thành bài tóm tắt truyện."},
        {"hoi": "Kì 1 - Khi trả lời câu hỏi đọc hiểu \"Nêu tác dụng của biện pháp tu từ...\", lỗi cần tránh là:", "lua_chon": ["Chỉ nêu tác dụng chung chung mà không gắn với hình ảnh, từ ngữ và nội dung cụ thể của câu thơ/câu văn", "Có chỉ ra từ ngữ tạo biện pháp", "Có phân tích gợi hình, gợi cảm", "Có liên hệ với ý nghĩa đoạn"], "dap_an": 0, "giai": "Cần gắn chặt tác dụng với ngữ cảnh cụ thể của câu/đoạn để bài làm sâu và đạt điểm cao."},
        {"hoi": "Kì 1 - Trong giao tiếp hằng ngày, việc lựa chọn ngữ điệu và thái độ phù hợp giúp:", "lua_chon": ["Truyền đạt thông điệp rõ ràng, tôn trọng người nghe và tránh hiểu lầm", "Khiến người nghe khó chịu", "Làm mất trọng tâm câu nói", "Không có tác dụng gì"], "dap_an": 0, "giai": "Ngữ điệu và thái độ phù hợp quyết định sự hiệu quả và văn hóa trong giao tiếp."},
        {"hoi": "Kì 1 - Trong một đoạn văn nghị luận, \"lí lẽ\" là gì?", "lua_chon": ["Những lập luận, giải thích, sự phân tích logic để làm rõ và bảo vệ luận điểm", "Chỉ là các con số ngẫu nhiên", "Lời kể chuyện đời thường", "Tên tác giả"], "dap_an": 0, "giai": "Lí lẽ là sự suy luận, giải thích chặt chẽ nhằm thuyết phục người đọc tin vào luận điểm."},
        {"hoi": "Kì 1 - Khi đọc một văn bản có sự kết hợp giữa tự sự, miêu tả và biểu cảm, yếu tố tự sự thường giữ vai trò:", "lua_chon": ["Dẫn dắt chuỗi sự việc, hành động để câu chuyện có diễn biến và cốt truyện", "Chỉ nêu cảm xúc thuần túy", "Thay thế phần phân tích", "Không cần thiết"], "dap_an": 0, "giai": "Tự sự tạo khung sự kiện, giúp miêu tả và biểu cảm có điểm tựa cụ thể."},
        {"hoi": "Kì 2 - Phương trình bậc hai một ẩn có dạng tổng quát là:", "lua_chon": ["ax + b = 0 (a ≠ 0)", "ax² + bx + c = 0 (a ≠ 0)", "ax³ + bx² + cx + d = 0", "a/x + b = 0"], "dap_an": 1, "giai": "Phương trình bậc hai một ẩn có dạng ax² + bx + c = 0 với a, b, c là các số thực và a ≠ 0."},
        {"hoi": "Kì 2 - Công thức biệt thức Delta (Δ) của phương trình ax² + bx + c = 0 (a ≠ 0) là:", "lua_chon": ["Δ = b² - 4ac", "Δ = b² + 4ac", "Δ = 2b - 4ac", "Δ = b - 4ac"], "dap_an": 0, "giai": "Biệt thức Delta tính theo công thức Δ = b² - 4ac."},
        {"hoi": "Kì 2 - Khi Δ > 0, phương trình bậc hai ax² + bx + c = 0 (a ≠ 0) có:", "lua_chon": ["Vô nghiệm", "Hai nghiệm phân biệt", "Một nghiệm kép", "Vô số nghiệm"], "dap_an": 1, "giai": "Với Δ > 0, phương trình có hai nghiệm phân biệt."},
        {"hoi": "Kì 2 - Khi Δ = 0, phương trình bậc hai ax² + bx + c = 0 (a ≠ 0) có:", "lua_chon": ["Hai nghiệm phân biệt", "Nghiệm kép x₁ = x₂ = -b/(2a)", "Vô nghiệm", "Ba nghiệm"], "dap_an": 1, "giai": "Với Δ = 0, phương trình có nghiệm kép x₁ = x₂ = -b/(2a)."},
        {"hoi": "Kì 2 - Khi Δ < 0, phương trình bậc hai ax² + bx + c = 0 (a ≠ 0):", "lua_chon": ["Vô nghiệm", "Có hai nghiệm phân biệt", "Có nghiệm kép", "Luôn có nghiệm nguyên"], "dap_an": 0, "giai": "Với Δ < 0, phương trình bậc hai vô nghiệm (trên tập số thực)."},
        {"hoi": "Kì 2 - Theo định lí Viète, nếu x₁, x₂ là hai nghiệm của phương trình ax² + bx + c = 0 (a ≠ 0) thì:", "lua_chon": ["x₁ + x₂ = -b/a và x₁·x₂ = c/a", "x₁ + x₂ = b/a và x₁·x₂ = -c/a", "x₁ + x₂ = c/a và x₁·x₂ = b/a", "x₁ + x₂ = -c/a và x₁·x₂ = b/a"], "dap_an": 0, "giai": "Hệ thức Viète: tổng hai nghiệm bằng -b/a, tích hai nghiệm bằng c/a."},
        {"hoi": "Kì 2 - Góc nội tiếp chắn nửa đường tròn có số đo bằng:", "lua_chon": ["45°", "60°", "90°", "180°"], "dap_an": 2, "giai": "Góc nội tiếp chắn nửa đường tròn là góc vuông, có số đo 90°."},
        {"hoi": "Kì 2 - Số đo của góc nội tiếp bằng:", "lua_chon": ["Bằng số đo cung bị chắn", "Một nửa số đo cung bị chắn", "Gấp đôi số đo cung bị chắn", "180° trừ số đo cung bị chắn"], "dap_an": 1, "giai": "Trong một đường tròn, số đo góc nội tiếp bằng nửa số đo cung bị chắn."},
        {"hoi": "Kì 2 - Góc ở tâm và góc nội tiếp cùng chắn một cung thì:", "lua_chon": ["Bằng nhau", "Góc ở tâm gấp đôi góc nội tiếp", "Góc nội tiếp gấp đôi góc ở tâm", "Phụ nhau"], "dap_an": 1, "giai": "Góc ở tâm có số đo bằng cung bị chắn, còn góc nội tiếp bằng nửa cung đó nên góc ở tâm gấp đôi."},
        {"hoi": "Kì 2 - Dấu hiệu nhận biết tứ giác nội tiếp đường tròn thường dùng là:", "lua_chon": ["Tứ giác có tổng hai góc đối bằng 180°", "Tứ giác có bốn cạnh bằng nhau", "Tứ giác có hai đường chéo vuông góc", "Tứ giác có hai cạnh song song"], "dap_an": 0, "giai": "Tứ giác có tổng hai góc đối bằng 180° (hoặc hai đỉnh kề cùng nhìn một cạnh dưới góc bằng nhau) nội tiếp được đường tròn."},
        {"hoi": "Kì 2 - Độ dài cung tròn bán kính R, góc ở tâm n° được tính theo công thức:", "lua_chon": ["l = (π·R·n) / 180", "l = 2·π·R·n", "l = π·R²·n / 360", "l = (π·R·n) / 90"], "dap_an": 0, "giai": "Độ dài cung tròn l = (πRn)/180 (hoặc 2πRn/360)."},
        {"hoi": "Kì 2 - Diện tích hình quạt tròn bán kính R, cung n° là:", "lua_chon": ["S = (π·R²·n) / 360", "S = 2·π·R·n", "S = (π·R·n) / 180", "S = π·R²"], "dap_an": 0, "giai": "Diện tích hình quạt tròn bằng (πR²n)/360 hoặc (l·R)/2."},
        {"hoi": "Kì 2 - Diện tích xung quanh của hình trụ có bán kính đáy r và chiều cao h là:", "lua_chon": ["Sxq = 2·π·r·h", "Sxq = π·r²·h", "Sxq = (1/3)·π·r²·h", "Sxq = 4·π·r²"], "dap_an": 0, "giai": "Diện tích xung quanh hình trụ bằng chu vi đáy nhân chiều cao: Sxq = 2πrh."},
        {"hoi": "Kì 2 - Thể tích của hình trụ có bán kính đáy r và chiều cao h là:", "lua_chon": ["V = π·r²·h", "V = (1/3)·π·r²·h", "V = 2·π·r·h", "V = (4/3)·π·r³"], "dap_an": 0, "giai": "Thể tích hình trụ bằng diện tích đáy nhân chiều cao: V = πr²h."},
        {"hoi": "Kì 2 - Thể tích của hình nón có bán kính đáy r và chiều cao h là:", "lua_chon": ["V = (1/3)·π·r²·h", "V = π·r²·h", "V = (4/3)·π·r³", "V = π·r·l"], "dap_an": 0, "giai": "Thể tích hình nón bằng 1/3 thể tích hình trụ cùng đáy và chiều cao: V = (1/3)πr²h."},
        {"hoi": "Kì 2 - Diện tích mặt cầu bán kính R được tính theo công thức:", "lua_chon": ["S = 4·π·R²", "S = (4/3)·π·R³", "S = 2·π·R", "S = π·R²"], "dap_an": 0, "giai": "Diện tích mặt cầu bán kính R là S = 4πR²."},
        {"hoi": "Kì 2 - Thể tích hình cầu bán kính R là:", "lua_chon": ["V = (4/3)·π·R³", "V = 4·π·R²", "V = (1/3)·π·R³", "V = 2·π·R³"], "dap_an": 0, "giai": "Thể tích hình cầu bán kính R là V = (4/3)πR³."},
        {"hoi": "Kì 2 - Hàm số y = ax² (a ≠ 0) có đồ thị là một parabol nhận trục nào làm trục đối xứng?", "lua_chon": ["Trục tung Oy", "Trục hoành Ox", "Đường thẳng y = x", "Không có trục đối xứng"], "dap_an": 0, "giai": "Parabol y = ax² (a ≠ 0) có đỉnh tại gốc tọa độ O(0;0) và nhận trục Oy làm trục đối xứng."},
        {"hoi": "Kì 2 - Với hàm số y = ax² (a ≠ 0), khi a > 0 thì hàm số:", "lua_chon": ["Nghịch biến khi x < 0 và đồng biến khi x > 0", "Đồng biến khi x < 0 và nghịch biến khi x > 0", "Luôn đồng biến trên R", "Luôn nghịch biến trên R"], "dap_an": 0, "giai": "Khi a > 0, đồ thị hướng lên trên, hàm số giảm khi x < 0 và tăng khi x > 0."},
        {"hoi": "Kì 2 - Với hàm số y = ax² (a ≠ 0), khi a < 0 thì điểm cao nhất của đồ thị là:", "lua_chon": ["Gốc tọa độ O(0; 0)", "Điểm có tung độ âm nhất", "Không có điểm cao nhất", "Điểm trên trục Ox có x = 1"], "dap_an": 0, "giai": "Khi a < 0, parabol úp xuống, đạt giá trị lớn nhất y = 0 tại O(0; 0)."},
        {"hoi": "Kì 2 - Trong một đường tròn, đường kính vuông góc với một dây thì:", "lua_chon": ["Đi qua trung điểm của dây ấy", "Chia đôi cung lớn nhưng không chia đôi cung nhỏ", "Bằng độ dài dây ấy", "Song song với dây ấy"], "dap_an": 0, "giai": "Đường kính vuông góc với dây đi qua trung điểm của dây (nếu dây không đi qua tâm)."},
        {"hoi": "Kì 2 - Tiếp tuyến của đường tròn có tính chất gì đối với bán kính đi qua tiếp điểm?", "lua_chon": ["Vuông góc với bán kính tại tiếp điểm", "Song song với bán kính", "Cắt bán kính tại góc 45°", "Trùng với bán kính"], "dap_an": 0, "giai": "Tiếp tuyến luôn vuông góc với bán kính tại tiếp điểm."},
        {"hoi": "Kì 2 - Nếu hai tiếp tuyến của một đường tròn cắt nhau tại một điểm thì:", "lua_chon": ["Khoảng cách từ điểm đó đến hai tiếp điểm bằng nhau", "Tia nối từ điểm đó đến tâm là tia phân giác của góc tạo bởi hai tiếp tuyến", "Tia nối từ tâm đến điểm đó là tia phân giác của góc tạo bởi hai bán kính qua tiếp điểm", "Cả ba ý trên đều đúng"], "dap_an": 3, "giai": "Tính chất hai tiếp tuyến cắt nhau bao gồm cả ba kết luận trên."},
        {"hoi": "Kì 2 - Khi giải bài toán thực tế bằng cách lập phương trình hoặc hệ phương trình, bước đầu tiên là:", "lua_chon": ["Chọn ẩn số và đặt điều kiện thích hợp cho ẩn", "Thay số ngẫu nhiên vào đáp án", "Vẽ hình tròn", "Bỏ qua đơn vị"], "dap_an": 0, "giai": "Cần xác định ẩn, đơn vị và điều kiện xác định của ẩn trước khi lập phương trình/hệ phương trình."},
        {"hoi": "Kì 2 - Sau khi tìm được nghiệm của phương trình/hệ phương trình trong bài toán thực tế, ta cần làm gì?", "lua_chon": ["Đối chiếu điều kiện của ẩn và trả lời sát với yêu cầu đề bài", "Nhận mọi giá trị tìm được", "Bỏ qua phần kết luận", "Đổi dấu nghiệm"], "dap_an": 0, "giai": "Phải kiểm tra nghiệm có thỏa mãn điều kiện thực tế (ví dụ số người/số sản phẩm nguyên dương) hay không."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10 môn Ngữ văn, khi phân tích một đoạn trích thơ hoặc truyện, luận điểm cần:", "lua_chon": ["Bám sát ngữ liệu được cho trong đề và triển khai rõ ràng, có chiều sâu", "Nói lan man sang tác phẩm khác không liên quan", "Chép lại nguyên văn ngữ liệu", "Chỉ nêu cảm nhận một dòng"], "dap_an": 0, "giai": "Luận điểm phải gắn chặt với đoạn trích/tác phẩm đề bài yêu cầu và có lí lẽ, dẫn chứng cụ thể."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận xã hội khoảng 200 chữ ở giai đoạn ôn thi vào 10, phân bổ thời gian và dung lượng hợp lí giúp:", "lua_chon": ["Đảm bảo đủ mở đoạn – triển khai luận điểm, lí lẽ, dẫn chứng – kết đoạn trong giới hạn độ dài", "Dồn toàn bộ thời gian cho mở đoạn", "Viết quá dài vượt xa yêu cầu", "Bỏ qua dẫn chứng"], "dap_an": 0, "giai": "Bố cục chặt chẽ và kiểm soát độ dài tốt giúp đoạn văn cô đọng, giàu sức thuyết phục."},
        {"hoi": "Kì 2 - Trong câu hỏi đọc hiểu yêu cầu \"Chỉ ra và nêu tác dụng của một phép tu từ\", nếu có hai cách hiểu hợp lí thì nên:", "lua_chon": ["Chọn cách rõ ràng, thuyết phục nhất và trình bày đầy đủ cả hai bước gọi tên – phân tích tác dụng", "Viết mâu thuẫn tự bác bỏ nhau", "Chỉ ghi một từ duy nhất", "Bỏ trống"], "dap_an": 0, "giai": "Trình bày rõ ràng, nhất quán và phân tích sát ngữ cảnh sẽ tối ưu điểm số."},
        {"hoi": "Kì 2 - Khi gặp câu hỏi đọc hiểu vận dụng liên hệ thực tiễn (ví dụ: \"Từ văn bản, em rút ra bài học gì cho bản thân?\"), cần tránh:", "lua_chon": ["Nói sáo rỗng, chung chung không gắn với nội dung văn bản và đời sống thực tế", "Nêu bài học cụ thể, chân thành", "Liên hệ hành động thiết thực", "Giữ giọng văn nghiêm túc, tích cực"], "dap_an": 0, "giai": "Bài học rút ra cần gắn với thông điệp văn bản và có ý nghĩa thực tế với học sinh."},
        {"hoi": "Kì 2 - Trong ôn tập tiếng Việt cuối năm, phân biệt rõ \"nghĩa gốc\" và \"nghĩa chuyển\" giúp:", "lua_chon": ["Giải nghĩa từ chính xác và nhận diện đúng các biện pháp ẩn dụ, hoán dụ từ vựng", "Tăng số lượng từ vựng thừa", "Không cần đọc ngữ cảnh", "Viết câu dài hơn"], "dap_an": 0, "giai": "Nắm chắc nghĩa gốc/nghĩa chuyển hỗ trợ tốt cả phần tiếng Việt lẫn đọc hiểu – nghị luận."},
        {"hoi": "Kì 2 - Khi chuyển lời dẫn trực tiếp sang lời dẫn gián tiếp có đại từ nhân xưng, ta cần chú ý:", "lua_chon": ["Điều chỉnh ngôi xưng cho phù hợp với người thuật lại và ngữ cảnh của câu", "Giữ nguyên ngôi 'tôi' trong mọi trường hợp", "Xóa luôn chủ ngữ", "Thêm dấu ngoặc kép"], "dap_an": 0, "giai": "Ngôi xưng cần được điều chỉnh linh hoạt để câu dẫn gián tiếp tự nhiên, đúng ngữ cảnh."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản nghị luận, để tóm tắt luận điểm của tác giả, ta cần:", "lua_chon": ["Tìm các ý khái quát, câu chủ đề và lập luận trọng tâm của từng đoạn/phần", "Liệt kê toàn bộ ví dụ phụ", "Thay đổi quan điểm của tác giả", "Chỉ chép câu đầu tiên của bài"], "dap_an": 0, "giai": "Tóm tắt luận điểm cần chắt lọc các ý lớn mang tính định hướng tư tưởng của văn bản."},
        {"hoi": "Kì 2 - Khi đọc văn bản thông tin có nhiều đề mục con, các đề mục con giúp gì cho người đọc?", "lua_chon": ["Phân chia hệ thống thông tin rõ ràng, dễ tìm kiếm và nắm bắt cấu trúc văn bản", "Làm rối bố cục", "Che giấu nội dung chính", "Thay thế phần kết luận"], "dap_an": 0, "giai": "Đề mục giúp tổ chức thông tin khoa học, trực quan và thuận tiện tra cứu."},
        {"hoi": "Kì 2 - Trong bài nghị luận xã hội, nếu dẫn chứng lấy từ đời sống hằng ngày, điều quan trọng nhất là gì?", "lua_chon": ["Dẫn chứng có thật hoặc mang tính phổ quát, sát với vấn đề và được phân tích đúng trọng tâm", "Kể chuyện dài dòng không liên quan", "Dùng từ ngữ thô tục", "Không giải thích ý nghĩa dẫn chứng"], "dap_an": 0, "giai": "Dẫn chứng đời sống gần gũi nhưng phải xác đáng và gắn với luận điểm mới tạo sức thuyết phục."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, nếu dùng quá nhiều câu cảm thán hoặc câu hỏi tu từ sẽ dễ gây ra điều gì?", "lua_chon": ["Làm bài viết thiên về cảm xúc bề mặt, giảm tính chặt chẽ và khách quan của lập luận", "Tăng tính khoa học cho bài viết", "Giúp lập luận rõ ràng hơn", "Không ảnh hưởng gì"], "dap_an": 0, "giai": "Nghị luận cần giữ sự cân bằng giữa lí lẽ, dẫn chứng và sắc thái biểu cảm vừa phải."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận, câu chốt/câu kết đoạn nên hướng tới điều gì?", "lua_chon": ["Khẳng định lại vấn đề và gợi mở suy nghĩ, hành động tích cực, gọn gàng", "Mở thêm một luận điểm mới chưa bàn", "Đặt câu hỏi không rõ nghĩa", "Lặp lại nguyên văn hai câu trước"], "dap_an": 0, "giai": "Câu kết đoạn gọn, rõ và có sức đọng sẽ giúp đoạn văn hoàn chỉnh hơn."},
        {"hoi": "Kì 2 - Khi đọc hiểu một bài thơ trữ tình, việc xác định \"mạch cảm xúc\" giúp ta:", "lua_chon": ["Theo dõi sự vận động, phát triển tình cảm của nhân vật trữ tình từ đầu đến cuối bài", "Biết số chữ của mỗi dòng", "Tìm lỗi chính tả", "Đếm số dấu phẩy"], "dap_an": 0, "giai": "Mạch cảm xúc là sợi dây xuyên suốt giúp hiểu sự chuyển biến tâm trạng trong bài thơ."},
        {"hoi": "Kì 2 - Khi mạch cảm xúc trong bài thơ chuyển từ bâng khuâng, trầm lắng sang niềm tin, hi vọng, điều đó thể hiện:", "lua_chon": ["Sự vận động nội tâm tích cực, vươn lên trước hoàn cảnh hoặc thời gian", "Sự mâu thuẫn không có ý nghĩa", "Lỗi bố cục của bài thơ", "Sự lặp lại đơn điệu"], "dap_an": 0, "giai": "Sự chuyển biến cảm xúc thường phản ánh chiều sâu tâm hồn và tư tưởng của tác giả."},
        {"hoi": "Kì 2 - Trong truyện ngắn, chi tiết lặp lại nhiều lần hoặc mang tính biểu tượng thường có ý nghĩa gì?", "lua_chon": ["Gợi mở chủ đề, tâm trạng nhân vật hoặc bước ngoặt quan trọng của câu chuyện", "Chỉ để lấp đầy trang giấy", "Không liên quan đến cốt truyện", "Là lỗi đánh máy"], "dap_an": 0, "giai": "Chi tiết lặp lại hoặc mang tính biểu tượng thường giữ vai trò nhấn mạnh tư tưởng tác phẩm."},
        {"hoi": "Kì 2 - Khi so sánh hai nhân vật hoặc hai chi tiết trong cùng một tác phẩm hoặc hai văn bản, bước đầu tiên là:", "lua_chon": ["Xác định rõ tiêu chí so sánh (phẩm chất, hoàn cảnh, nghệ thuật, thông điệp...)", "Liệt kê ngẫu nhiên không có tiêu chí", "Chỉ nêu điểm khác nhau", "Bỏ qua nội dung văn bản"], "dap_an": 0, "giai": "Có tiêu chí rõ ràng giúp chỉ ra chính xác điểm tương đồng và khác biệt."},
        {"hoi": "Kì 2 - Sau khi chỉ ra điểm giống và khác nhau, phần có giá trị nhất của thao tác so sánh là gì?", "lua_chon": ["Lí giải nguyên nhân của sự giống/khác nhau và nêu ý nghĩa đối với việc làm sáng tỏ vấn đề", "Đếm số câu văn", "Chép lại nguyên văn", "Kết thúc đột ngột"], "dap_an": 0, "giai": "Lí giải ý nghĩa của sự so sánh giúp bài phân tích sâu sắc hơn chứ không dừng ở liệt kê."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, bảng thống kê hoặc biểu đồ giúp người đọc:", "lua_chon": ["Trực quan hóa dữ liệu, dễ so sánh và nhận diện nhanh quy luật/xu hướng", "Thay thế toàn bộ chữ viết", "Tạo yếu tố hư cấu", "Làm giảm tính chính xác"], "dap_an": 0, "giai": "Bảng biểu và biểu đồ hỗ trợ tiếp nhận thông tin định lượng nhanh và trực quan."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản thông tin về môi trường hoặc công nghệ, câu hỏi \"Tác giả có thái độ như thế nào đối với vấn đề...?\" yêu cầu ta:", "lua_chon": ["Nhận diện quan điểm, sự trân trọng, cảnh báo hay kêu gọi hành động thể hiện qua từ ngữ và lập luận", "Đoán theo sở thích cá nhân không dựa vào văn bản", "Chỉ chép tên tác giả", "Bỏ qua phần kết"], "dap_an": 0, "giai": "Thái độ của tác giả bộc lộ qua cách chọn từ, lập luận và thông điệp gửi gắm trong văn bản."},
        {"hoi": "Kì 2 - Trong viết đoạn văn nghị luận xã hội, cách mở đoạn bằng một câu nhận định/câu chủ đề rõ ràng phù hợp nhất khi:", "lua_chon": ["Cần đi thẳng vào trọng tâm và kiểm soát tốt độ dài khoảng 200 chữ", "Muốn viết thành bài văn dài 5 trang", "Không có luận điểm rõ ràng", "Muốn kể chuyện dài"], "dap_an": 0, "giai": "Mở đoạn bằng câu chủ đề giúp định hướng mạch viết chặt chẽ, tiết kiệm chữ."},
        {"hoi": "Kì 2 - Khi phân tích một hình ảnh thơ đẹp, ta cần làm rõ cả hai phương diện:", "lua_chon": ["Giá trị gợi hình (cảnh sắc, đường nét, màu sắc) và giá trị gợi cảm (tâm trạng, tình cảm, tư tưởng)", "Chỉ nói về số vần", "Chỉ chép lại câu thơ", "Bỏ qua cảm xúc người đọc"], "dap_an": 0, "giai": "Hình ảnh thơ đẹp luôn gắn kết chặt chẽ giữa bức tranh gợi hình và tầng cảm xúc gợi cảm."},
        {"hoi": "Kì 2 - Trong câu văn, dấu phẩy dùng để ngăn cách các vế của câu ghép khi:", "lua_chon": ["Các vế câu có quan hệ chặt chẽ và cần ngắt nhịp rõ ràng", "Câu chỉ có một cụm từ", "Muốn kết thúc đoạn văn", "Thay thế dấu chấm hết câu"], "dap_an": 0, "giai": "Dấu phẩy giúp phân tách các vế câu ghép hoặc các thành phần đồng chức rõ ràng."},
        {"hoi": "Kì 2 - Khi viết bài nghị luận về một vấn đề văn học, việc trích dẫn ngắn gọn câu thơ/câu văn tiêu biểu có tác dụng gì?", "lua_chon": ["Làm bằng chứng trực tiếp, tăng tính xác thực và sức thuyết phục cho lập luận", "Kéo dài số dòng vô ích", "Thay thế phần phân tích", "Làm người đọc khó theo dõi"], "dap_an": 0, "giai": "Dẫn chứng trích đúng và ngắn gọn giúp lập luận có căn cứ vững chắc từ văn bản."},
        {"hoi": "Kì 2 - Sau khi trích dẫn một câu thơ hoặc câu văn trong bài nghị luận văn học, ta cần:", "lua_chon": ["Phân tích từ ngữ, hình ảnh, biện pháp nghệ thuật và ý nghĩa của câu dẫn để làm rõ luận điểm", "Bỏ mặc câu dẫn không bình luận", "Trích liền 10 câu không phân tích", "Đổi nội dung câu dẫn"], "dap_an": 0, "giai": "Trích dẫn phải đi đôi với phân tích thì mới phát huy giá trị chứng minh."},
        {"hoi": "Kì 2 - Trong văn bản nghị luận xã hội về \"tính trung thực\", biểu hiện nào trái với đức tính này?", "lua_chon": ["Gian lận trong học tập, giấu giếm khuyết điểm hoặc nói dối để trục lợi", "Thừa nhận sai sót và sửa chữa", "Nói đúng sự thật một cách chân thành", "Giữ lời hứa"], "dap_an": 0, "giai": "Trung thực là tôn trọng sự thật và ngay thẳng; gian lận, dối trá đi ngược lại phẩm chất này."},
        {"hoi": "Kì 2 - Trong văn bản nghị luận xã hội về \"sự kiên trì\", nhận định nào đúng?", "lua_chon": ["Kiên trì giúp vượt qua trở ngại ban đầu để đạt mục tiêu dài hạn, khác với sự bảo thủ mù quáng", "Kiên trì là cố chấp làm sai dù đã biết rõ", "Chỉ cần kiên trì khi mọi việc thuận lợi", "Kiên trì không cần kế hoạch"], "dap_an": 0, "giai": "Kiên trì gắn với mục tiêu đúng đắn và nỗ lực bền bỉ, phân biệt với sự cố chấp mù quáng."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản có yếu tố tự sự kết hợp nghị luận, người đọc cần nhận ra:", "lua_chon": ["Câu chuyện/sự việc gợi ra suy ngẫm hay bài học tư tưởng nào mà người viết muốn nhấn mạnh", "Chỉ có hành động không có suy nghĩ", "Không có nhân vật nào cả", "Chỉ là bảng kê khai"], "dap_an": 0, "giai": "Sự kết hợp tự sự và nghị luận giúp câu chuyện vừa sinh động vừa giàu tính triết lí."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, thuật ngữ chuyên ngành thường được giải thích để:", "lua_chon": ["Giúp người đọc phổ thông hiểu chính xác khái niệm mà không bị vướng rào cản ngôn ngữ", "Làm văn bản dài hơn", "Thay đổi số liệu", "Tạo yếu tố gây cười"], "dap_an": 0, "giai": "Giải thích thuật ngữ giúp thông tin khoa học, chuyên môn trở nên dễ tiếp cận hơn."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, lỗi \"lặp ý\" xảy ra khi nào?", "lua_chon": ["Các câu trong đoạn diễn đạt lại cùng một nội dung bằng cách nói khác mà không phát triển thêm ý mới", "Mỗi câu triển khai một khía cạnh của luận điểm", "Có sử dụng dẫn chứng cụ thể", "Có câu kết đoạn"], "dap_an": 0, "giai": "Lặp ý làm đoạn văn dậm chân tại chỗ, thiếu sự phát triển chiều sâu lập luận."},
        {"hoi": "Kì 2 - Trong bài nghị luận xã hội, nếu đề cập đến giải pháp, giải pháp đó nên:", "lua_chon": ["Hướng tới cá nhân, gia đình, nhà trường hoặc cộng đồng tùy theo phạm vi vấn đề", "Chỉ nêu chung chung không có đối tượng thực hiện", "Mâu thuẫn với luận điểm", "Bỏ qua tính khả thi"], "dap_an": 0, "giai": "Xác định đúng chủ thể thực hiện giúp giải pháp cụ thể và sát thực tế hơn."},
        {"hoi": "Kì 2 - Khi đọc một đoạn thơ, nếu thấy câu thơ sử dụng nhiều động từ mạnh, tác dụng thường là:", "lua_chon": ["Tạo sự vận động, mạnh mẽ, dứt khoát hoặc khắc họa hành động, khí thế nổi bật", "Làm câu thơ tĩnh lặng hoàn toàn", "Không có tác dụng biểu đạt", "Làm mất nghĩa của câu"], "dap_an": 0, "giai": "Động từ mạnh giúp diễn tả rõ hành động, chuyển động hoặc khí thế của sự vật, con người."},
        {"hoi": "Kì 2 - Trong văn bản văn học, sự đối lập giữa khung cảnh thiên nhiên yên bình và tâm trạng xao xuyến của nhân vật thường tạo hiệu quả:", "lua_chon": ["Làm nổi bật chiều sâu tâm trạng nội tâm và tăng tính gợi cảm cho bức tranh", "Làm giảm giá trị thẩm mĩ", "Sai ngữ pháp", "Khiến câu chuyện thiếu mạch lạc"], "dap_an": 0, "giai": "Cảnh và tình tương phản hoặc hòa quyện đều góp phần khắc họa tâm trạng tinh tế."},
        {"hoi": "Kì 2 - Khi trả lời câu hỏi đọc hiểu \"Theo văn bản, vì sao...\", cách làm đúng là:", "lua_chon": ["Tìm trực tiếp hoặc suy luận hợp lí từ thông tin có trong văn bản, không tự bịa thêm ngoài văn bản", "Trả lời theo suy đoán không căn cứ", "Chép câu hỏi làm đáp án", "Bỏ qua từ khóa 'vì sao'"], "dap_an": 0, "giai": "Câu hỏi 'vì sao' bám vào văn bản yêu cầu chỉ ra nguyên nhân/lí do đúng với nội dung đã cho."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, việc luyện giải đề theo thời gian thực giúp ích gì?", "lua_chon": ["Rèn tâm lí bình tĩnh, phân bổ thời gian hợp lí giữa các phần và phát hiện lỗ hổng kiến thức", "Không cần học kiến thức nền", "Chỉ để xem điểm số ngẫu nhiên", "Thay thế việc đọc kĩ đề"], "dap_an": 0, "giai": "Luyện đề có bấm giờ giúp làm quen áp lực phòng thi và quản lí thời gian hiệu quả."},
        {"hoi": "Kì 2 - Khi làm bài thi vào 10, nguyên tắc quan trọng khi gặp câu hỏi khó là:", "lua_chon": ["Không sa đà quá lâu vào một câu, làm chắc các câu vừa sức trước rồi quay lại câu khó", "Bỏ trắng toàn bộ phần còn lại", "Làm bừa không suy nghĩ", "Nộp bài sớm khi chưa kiểm tra"], "dap_an": 0, "giai": "Phân bổ sức lực hợp lí giúp tối ưu điểm số ở những câu chắc chắn trước khi dồn sức cho câu phân hóa."},
        {"hoi": "Kì 2 - Trong viết đoạn văn nghị luận xã hội, nếu dùng câu danh ngôn làm ý dẫn, ta cần:", "lua_chon": ["Giải thích ngắn gọn ý nghĩa câu danh ngôn và gắn chặt với vấn đề đang bàn luận", "Chép câu danh ngôn rồi bỏ đó không liên hệ", "Dùng câu danh ngôn trái nghĩa với luận điểm", "Viết dài 10 dòng chỉ để giải thích danh ngôn"], "dap_an": 0, "giai": "Câu danh ngôn chỉ thực sự phát huy tác dụng khi được giải thích và nối đúng với luận điểm."},
        {"hoi": "Kì 2 - Khi phân tích nhân vật trong truyện ngắn, việc chú ý đến sự thay đổi của nhân vật ở cuối truyện giúp:", "lua_chon": ["Nhận ra sự trưởng thành, thức tỉnh hoặc thông điệp sâu sắc mà tác giả gửi gắm", "Bỏ qua diễn biến trước đó", "Đổi cốt truyện", "Không cần chú ý chi tiết"], "dap_an": 0, "giai": "Sự vận động của nhân vật thường chứa đựng ý nghĩa tư tưởng quan trọng của tác phẩm."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, tính khách quan thể hiện rõ nhất ở điểm nào?", "lua_chon": ["Trình bày thông tin dựa trên sự thật, số liệu, nguồn dẫn rõ ràng, hạn chế cảm xúc chủ quan áp đặt", "Dùng toàn từ ngữ cảm thán", "Bịa đặt thông tin cho hấp dẫn", "Chỉ nêu ý kiến cá nhân"], "dap_an": 0, "giai": "Khách quan là nền tảng của văn bản thông tin đáng tin cậy."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản nghị luận, nhận ra \"luận cứ\" giúp ta phân biệt được:", "lua_chon": ["Đâu là ý kiến chính (luận điểm), đâu là lí lẽ và dẫn chứng làm rõ cho ý kiến đó", "Số từ trong từng câu", "Tên phông chữ", "Số trang của tài liệu"], "dap_an": 0, "giai": "Phân biệt luận điểm với lí lẽ, dẫn chứng giúp đọc hiểu cấu trúc lập luận mạch lạc."},
        {"hoi": "Kì 2 - Trong câu: \"Thật vậy, đọc sách mở ra cho ta những chân trời mới\", cụm từ \"Thật vậy\" có tác dụng:", "lua_chon": ["Khẳng định, nối tiếp và củng cố tính xác đáng cho ý vừa nêu hoặc sắp nêu", "Phủ nhận toàn bộ câu trước", "Hỏi lại người đọc", "Ngắt câu vô nghĩa"], "dap_an": 0, "giai": "'Thật vậy' tạo sự đồng tình, khẳng định và nối mạch lập luận tự nhiên."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, viết sai chính tả tên riêng hoặc thuật ngữ quan trọng sẽ gây ra điều gì?", "lua_chon": ["Làm giảm sự chỉn chu, độ chính xác và ấn tượng tốt của bài làm", "Tăng điểm trình bày", "Không ảnh hưởng gì", "Giúp câu văn rõ nghĩa hơn"], "dap_an": 0, "giai": "Chính tả chuẩn xác thể hiện sự cẩn thận và giúp người chấm đọc trôi chảy."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản văn học, khi gặp một hình ảnh thiên nhiên gắn với tâm trạng con người, ta thường phân tích theo hướng:", "lua_chon": ["Thiên nhiên vừa là bức tranh thực tế vừa là tấm gương phản chiếu tâm trạng, nỗi niềm nhân vật", "Thiên nhiên chỉ là vật trang trí ngẫu nhiên", "Tách rời hoàn toàn khỏi con người", "Chỉ liệt kê tên cây cỏ"], "dap_an": 0, "giai": "Trong văn học, thiên nhiên thường cộng hưởng và soi chiếu đời sống nội tâm con người."},
        {"hoi": "Kì 2 - Khi viết bài phân tích một đoạn trích văn học, luận điểm phụ cần đảm bảo:", "lua_chon": ["Phục vụ trực tiếp cho luận điểm chính, không trùng lặp và sắp xếp có trật tự", "Mỗi luận điểm nói một chủ đề tách rời", "Không có dẫn chứng đi kèm", "Quá dài dòng lan man"], "dap_an": 0, "giai": "Hệ thống luận điểm phụ rõ ràng, không trùng lặp giúp bài viết có khung sườn vững chắc."},
        {"hoi": "Kì 2 - Trong nghị luận xã hội về \"ý thức bảo vệ môi trường\", hành động nào thể hiện trách nhiệm bền vững?", "lua_chon": ["Phân loại rác, hạn chế đồ nhựa dùng một lần, tiết kiệm điện nước và lan tỏa thói quen xanh trong cộng đồng", "Xả rác bừa bãi khi không có ai nhìn", "Làm theo phong trào một ngày rồi bỏ", "Đổ hết trách nhiệm cho người khác"], "dap_an": 0, "giai": "Bảo vệ môi trường hiệu quả cần xuất phát từ thói quen nhỏ hằng ngày và duy trì lâu dài."},
        {"hoi": "Kì 2 - Khi ôn tập toàn diện cho kì thi tuyển sinh vào lớp 10, cách học hiệu quả nhất là:", "lua_chon": ["Kết hợp nắm chắc kiến thức nền tảng, luyện kĩ năng đọc hiểu – viết đoạn/bài và rút kinh nghiệm sau từng đề làm", "Học tủ một vài dạng bài duy nhất", "Học dồn sát ngày thi mà không ôn lại lỗi sai", "Chỉ đọc lướt đáp án mà không tự làm"], "dap_an": 0, "giai": "Học có hệ thống, luyện kĩ năng thực hành và sửa lỗi sai đều đặn giúp tiến bộ vững chắc."},
        {"hoi": "Kì 2 - Khi đọc hiểu một văn bản bất kì trong đề thi, bước đầu tiên luôn là:", "lua_chon": ["Đọc kĩ toàn bộ văn bản và câu hỏi để xác định đúng yêu cầu, từ khóa và ngữ liệu liên quan", "Viết đáp án ngay khi chưa đọc hết câu hỏi", "Bỏ qua phần chú thích dưới chân trang", "Đổi nội dung câu hỏi"], "dap_an": 0, "giai": "Đọc kĩ văn bản và câu hỏi giúp tránh hiểu nhầm yêu cầu và xác định đúng trọng tâm trả lời."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận, sự gắn kết giữa \"luận điểm – lí lẽ – dẫn chứng\" tạo nên điều gì?", "lua_chon": ["Một lập luận hoàn chỉnh, có định hướng, có giải thích và có bằng chứng thuyết phục", "Một đoạn văn thiếu cấu trúc", "Chỉ có cảm xúc cá nhân", "Sự liệt kê rời rạc"], "dap_an": 0, "giai": "Ba yếu tố này bổ trợ cho nhau để tạo nên sức thuyết phục của đoạn văn nghị luận."},
        {"hoi": "Kì 2 - Khi viết kết bài cho bài văn nghị luận, điều nên làm là:", "lua_chon": ["Khái quát lại vấn đề, khẳng định giá trị/ý nghĩa và gửi gắm thông điệp hoặc liên hệ gọn gàng", "Đưa ra một luận điểm hoàn toàn mới chưa phân tích", "Chép lại y nguyên mở bài", "Kết thúc cụt ngủn không có ý khái quát"], "dap_an": 0, "giai": "Kết bài gọn, chặt và có dư âm giúp bài văn khép lại trọn vẹn."},
        {"hoi": "Kì 2 - Trong giao tiếp và viết lách, sử dụng câu văn rõ ràng, mạch lạc, đúng ngữ pháp thể hiện:", "lua_chon": ["Tư duy logic và khả năng làm chủ ngôn ngữ của người viết", "Sự cứng nhắc không cần thiết", "Thiếu sáng tạo", "Khó tiếp cận người đọc"], "dap_an": 0, "giai": "Ngôn ngữ trong sáng, chuẩn mực là nền tảng để diễn đạt tư tưởng rõ ràng và thuyết phục."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, khi làm sai một câu trắc nghiệm hoặc tự luận, việc ghi chú lại lí do sai giúp:", "lua_chon": ["Nhận diện đúng điểm yếu (hổng kiến thức, đọc sót từ khóa hay tính nhầm) để không lặp lại ở đề sau", "Tăng số trang vở ghi chép", "Không cần làm lại câu đó", "Chỉ để xem lại cho vui"], "dap_an": 0, "giai": "Phân tích lỗi sai theo từng nguyên nhân giúp lấp đúng lỗ hổng kiến thức và kĩ năng làm bài."},
        {"hoi": "Kì 2 - Khi phân tích một đoạn văn tự sự hoặc trữ tình, việc chú ý tới giọng điệu của người kể/nhân vật giúp:", "lua_chon": ["Cảm nhận rõ sắc thái tình cảm (tha thiết, sâu lắng, trầm tư, hào sảng...) của văn bản", "Đếm số lượng từ đơn", "Bỏ qua mạch truyện", "Thay đổi chủ đề"], "dap_an": 0, "giai": "Giọng điệu phản ánh thái độ và tâm thế cảm xúc của người viết đối với sự việc, con người."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, nếu số liệu thống kê được trích dẫn không rõ nguồn hoặc thiếu mốc thời gian, điều đó ảnh hưởng thế nào?", "lua_chon": ["Làm giảm độ tin cậy và tính chính xác của thông tin", "Làm thông tin thuyết phục hơn", "Không ảnh hưởng gì", "Tăng giá trị văn học"], "dap_an": 0, "giai": "Số liệu cần có nguồn và thời điểm rõ ràng để đảm bảo tính xác thực."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận xã hội, việc dùng từ ngữ khẳng định quá tuyệt đối khi chưa đủ cơ sở dễ dẫn đến:", "lua_chon": ["Lập luận phiến diện, dễ bị phản bác", "Bài viết sâu sắc hơn", "Tăng dẫn chứng thực tế", "Rút ngắn độ dài"], "dap_an": 0, "giai": "Diễn đạt chừng mực, có căn cứ giúp lập luận vững vàng và khách quan hơn."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản, khi đề bài hỏi \"Xác định phương thức biểu đạt chính\", ta cần:", "lua_chon": ["Nhận diện mục đích chủ đạo của cả văn bản (tự sự, miêu tả, biểu cảm, nghị luận, thuyết minh/thông tin)", "Chọn ngẫu nhiên một phương thức", "Liệt kê đủ cả 6 phương thức", "Chỉ nhìn vào câu đầu tiên"], "dap_an": 0, "giai": "Phương thức biểu đạt chính chi phối cấu trúc và cách triển khai toàn văn bản."},
        {"hoi": "Kì 2 - Khi một văn bản tự sự có lồng ghép yếu tố biểu cảm, đoạn biểu cảm thường xuất hiện ở đâu?", "lua_chon": ["Những khoảnh khắc bộc lộ tâm trạng, nỗi niềm, sự xúc động hoặc suy ngẫm sâu của nhân vật/người kể", "Chỉ ở mục lục", "Ở phần chú thích nguồn", "Không bao giờ xuất hiện"], "dap_an": 0, "giai": "Yếu tố biểu cảm làm nổi bật chiều sâu tâm hồn và cảm xúc trước sự biến cố hoặc cảnh vật."},
        {"hoi": "Kì 2 - Trong bài viết nghị luận văn học, khi đánh giá khái quát giá trị của một tác phẩm, ta thường nhìn vào:", "lua_chon": ["Giá trị nội dung tư tưởng và giá trị nghệ thuật đặc sắc của tác phẩm", "Số lượng trang sách", "Màu sắc bìa sách", "Giá bán của tác phẩm"], "dap_an": 0, "giai": "Đánh giá tác phẩm luôn gắn kết cả phương diện nội dung lẫn nghệ thuật."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận về một vấn đề gần gũi với học sinh (như áp lực học tập, sử dụng mạng xã hội...), cách lập luận hiệu quả là:", "lua_chon": ["Xuất phát từ thực tế gần gũi, chỉ ra nguyên nhân – tác động và đề xuất cách ứng xử cân bằng, tích cực", "Nói chung chung không liên quan đời sống học sinh", "Chỉ liệt kê tiêu cực mà không có hướng giải quyết", "Viết lan man sang chuyện khác"], "dap_an": 0, "giai": "Bám sát thực tế đời sống học đường và đưa ra hướng tiếp cận cân bằng sẽ rất thuyết phục."},
        {"hoi": "Kì 2 - Trong quá trình ôn thi vào 10, việc hệ thống hóa kiến thức theo sơ đồ hoặc bảng tóm tắt giúp:", "lua_chon": ["Nhìn bao quát mối liên hệ giữa các phần kiến thức và ghi nhớ lâu hơn", "Thay thế hoàn toàn việc luyện đề", "Làm rối kiến thức", "Chỉ dùng để trang trí"], "dap_an": 0, "giai": "Hệ thống hóa giúp liên kết kiến thức rời rạc thành mạng lưới rõ ràng, dễ ôn lại trước kì thi."},
        {"hoi": "Kì 2 - Trong câu hỏi đọc hiểu yêu cầu \"Tìm từ ngữ/hình ảnh trong văn bản...\", nguyên tắc quan trọng nhất là:", "lua_chon": ["Trích đúng, đủ từ ngữ hoặc hình ảnh có mặt trong ngữ liệu được cung cấp", "Tự nghĩ từ mới không có trong văn bản", "Đổi từ ngữ sang đồng nghĩa rồi nhận là có trong văn bản", "Bỏ qua yêu cầu trích dẫn"], "dap_an": 0, "giai": "Câu hỏi trích xuất từ ngữ/hình ảnh đòi hỏi bám sát chính xác ngữ liệu của đề."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận xã hội, việc kiểm tra xem đoạn văn đã \"đủ một đoạn\" chưa có nghĩa là:", "lua_chon": ["Viết lùi đầu dòng ở đầu đoạn, không xuống dòng giữa đoạn và kết thúc bằng dấu chấm ở cuối đoạn", "Xuống dòng liên tục sau mỗi câu", "Chia thành 3 đoạn nhỏ", "Không cần dấu chấm kết thúc"], "dap_an": 0, "giai": "Hình thức một đoạn văn chuẩn đảm bảo liền mạch, không ngắt dòng giữa chừng."},
        {"hoi": "Kì 2 - Trong văn bản nghị luận, khi phản bác một quan điểm sai lệch hoặc phiến diện, ta nên:", "lua_chon": ["Nêu rõ quan điểm cần phản bác, dùng lí lẽ và dẫn chứng chỉ ra điểm bất hợp lí rồi khẳng định quan điểm đúng", "Dùng lời lẽ xúc phạm cá nhân", "Bỏ qua không nhắc tới", "Nói vòng vo không rõ ý"], "dap_an": 0, "giai": "Phản bác chặt chẽ dựa trên lí lẽ và dẫn chứng giúp lập luận sắc bén và khách quan."},
        {"hoi": "Kì 2 - Khi đọc một văn bản có yếu tố nghị luận xen lẫn tự sự, người đọc cần phân biệt:", "lua_chon": ["Đâu là sự việc/câu chuyện được kể, đâu là ý kiến/bài học rút ra từ câu chuyện đó", "Chỉ xem dấu chấm câu", "Không cần phân biệt", "Đếm số dòng"], "dap_an": 0, "giai": "Phân biệt sự việc và ý kiến bàn luận giúp nắm đúng bản chất từng phần trong văn bản."},
        {"hoi": "Kì 2 - Trong bài viết nghị luận văn học, khi phân tích một hình tượng hoặc chi tiết, tránh lối viết \"diễn xuôi ý thơ/ý truyện\" nghĩa là:", "lua_chon": ["Không chỉ kể/dịch lại nội dung câu thơ/câu văn mà phải phân tích nghệ thuật, ý nghĩa và tác dụng biểu đạt", "Không cần nhắc đến nội dung câu thơ/câu văn", "Chỉ viết một câu ngắn", "Bỏ qua phần kết"], "dap_an": 0, "giai": "Phân tích phải đi sâu vào cách thể hiện và tầng ý nghĩa chứ không dừng ở kể lại nội dung."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận xã hội, nếu dẫn chứng quá cũ hoặc không còn phù hợp bối cảnh hiện tại, ta nên:", "lua_chon": ["Ưu tiên dẫn chứng xác thực, thời sự hoặc phổ quát, phù hợp với vấn đề cần chứng minh", "Dùng dẫn chứng sai lệch thông tin", "Bỏ hoàn toàn dẫn chứng", "Kể chuyện dài dòng không liên quan"], "dap_an": 0, "giai": "Dẫn chứng phù hợp thời điểm và bám sát luận điểm sẽ tăng tính thuyết phục."},
        {"hoi": "Kì 2 - Khi làm bài kiểm tra hoặc thi thử vào 10, việc dành 5–10 phút cuối giờ để rà soát lại toàn bộ bài giúp:", "lua_chon": ["Phát hiện lỗi bỏ sót câu hỏi, sai chính tả, nhầm đáp án hoặc thiếu ý quan trọng", "Làm rối thêm bài đã làm", "Không có tác dụng gì", "Phải viết lại từ đầu"], "dap_an": 0, "giai": "Rà soát cuối giờ là bước quan trọng để tránh mất điểm đáng tiếc vì sơ suất."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản, khi gặp một từ ngữ mang sắc thái biểu cảm mạnh (như \"xót xa\", \"nhói lòng\", \"rạng rỡ\", \"bừng sáng\"), ta cần chú ý:", "lua_chon": ["Sắc thái tình cảm và mức độ cảm xúc mà từ ngữ đó góp phần tạo nên trong câu/đoạn", "Chỉ tìm độ dài từ", "Bỏ qua không phân tích", "Đổi thành từ trung tính"], "dap_an": 0, "giai": "Từ giàu sắc thái biểu cảm là chìa khóa giúp nhận diện tâm trạng và thái độ của người viết."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận về một giá trị sống tích cực (như lòng nhân ái, sự sẻ chia, tinh thần cầu tiến), điểm mấu chốt để bài viết hay là:", "lua_chon": ["Nói chân thành, cụ thể, có dẫn chứng sống động và liên hệ được với hành động thực tế của bản thân", "Dùng lời lẽ sáo rỗng, hô hào chung chung", "Kể chuyện dài dòng không chốt ý", "Thiếu sự gắn kết giữa các câu"], "dap_an": 0, "giai": "Sự chân thành, lập luận rõ ràng và dẫn chứng thiết thực luôn tạo sức thuyết phục bền vững."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận, nếu thiếu câu chủ đề hoặc câu chủ đề đặt chưa rõ ràng, người đọc dễ:", "lua_chon": ["Khó nắm bắt ngay luận điểm chính mà đoạn văn đang tập trung làm rõ", "Hiểu sâu hơn ý tác giả", "Tăng tính khách quan", "Không ảnh hưởng gì"], "dap_an": 0, "giai": "Câu chủ đề rõ ràng giúp định hướng mạch lập luận ngay từ đầu hoặc chốt ý trọng tâm."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, việc luyện tập viết đoạn văn nghị luận xã hội đều đặn giúp rèn kĩ năng gì?", "lua_chon": ["Tư duy phản biện, lập luận chặt chẽ, diễn đạt cô đọng và kiểm soát tốt dung lượng khoảng 200 chữ", "Chỉ rèn tốc độ chép bài", "Giảm khả năng phân tích", "Không cần chú ý bố cục"], "dap_an": 0, "giai": "Luyện viết thường xuyên giúp trình bày ý kiến mạch lạc, ngắn gọn và giàu sức thuyết phục."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản văn học, việc đặt câu hỏi \"Vì sao tác giả lại chọn hình ảnh/chi tiết này?\" giúp:", "lua_chon": ["Đi sâu vào dụng ý nghệ thuật và tầng ý nghĩa tư tưởng đằng sau chi tiết", "Bỏ qua chi tiết đó", "Làm câu trả lời dài dòng vô ích", "Thay đổi nội dung truyện"], "dap_an": 0, "giai": "Câu hỏi về dụng ý nghệ thuật giúp kết nối chi tiết cụ thể với chủ đề chung của tác phẩm."},
        {"hoi": "Kì 2 - Trong một văn bản thông tin, nếu có nhiều số liệu phức tạp, cách trình bày dễ hiểu nhất khi tóm tắt là:", "lua_chon": ["Nêu bật con số tiêu biểu, xu hướng chính và ý nghĩa của số liệu thay vì chép lại toàn bộ bảng số", "Chép từng con số rời rạc không giải thích", "Tự làm tròn sai lệch bản chất", "Bỏ qua toàn bộ số liệu"], "dap_an": 0, "giai": "Tóm tắt thông tin định lượng cần chắt lọc xu hướng và ý nghĩa cốt lõi."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, việc giữ sự thống nhất về ngôi xưng và thái độ trình bày giúp:", "lua_chon": ["Đoạn văn liền mạch, nhất quán và chuyên nghiệp hơn", "Làm câu văn rời rạc", "Giảm tính thuyết phục", "Gây khó hiểu"], "dap_an": 0, "giai": "Sự nhất quán trong cách diễn đạt giúp mạch văn trôi chảy và dễ theo dõi."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, khi đã nắm vững phương pháp làm từng dạng câu hỏi (nhận biết, thông hiểu, vận dụng), bước tiếp theo nên làm là:", "lua_chon": ["Luyện đề tổng hợp sát cấu trúc, rà soát lại các dạng câu hay sai và trau dồi thêm vốn dẫn chứng, từ vựng", "Ngừng ôn tập hoàn toàn", "Chỉ học mẹo không hiểu bản chất", "Bỏ qua phần tự luận"], "dap_an": 0, "giai": "Luyện đề tổng hợp kết hợp bù đắp phần hay sai sẽ giúp bạn tự tin và ổn định phong độ khi vào phòng thi."}
    ]},
    "anh": {"ten": "Tiếng Anh", "icon": "🇬🇧", "thoi_gian": 15, "cau": [
{"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: c[a]ke, n[a]me, m[a]p, l[a]ke.", "lua_chon": ["cake", "name", "map", "lake"], "dap_an": 2, "giai": "'Map' phát âm là /æ/, các từ còn lại phát âm là /eɪ/."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: w[a]nt, w[a]sh, w[a]tch, w[a]ter.", "lua_chon": ["want", "wash", "watch", "water"], "dap_an": 3, "giai": "'Water' phát âm là /ɔː/ hoặc /ɑː/, các từ còn lại thường phát âm là /ɒ/ (Anh-Anh)."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: book[s], pen[s], lamp[s], hat[s].", "lua_chon": ["books", "pens", "lamps", "hats"], "dap_an": 1, "giai": "'Pens' kết thúc bằng phụ âm hữu thanh /n/ nên '-s' đọc là /z/; các từ còn lại đọc là /s/."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: play[ed], watch[ed], wash[ed], stopp[ed].", "lua_chon": ["played", "watched", "washed", "stopped"], "dap_an": 0, "giai": "'Played' đọc là /d/; 'watched', 'washed', 'stopped' đọc là /t/."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: [th]ank, [th]ink, [th]ey, [th]ing.", "lua_chon": ["thank", "think", "they", "thing"], "dap_an": 2, "giai": "'They' phát âm là /ð/, các từ còn lại phát âm là /θ/."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: visit, happen, enjoy, open.", "lua_chon": ["visit", "happen", "enjoy", "open"], "dap_an": 2, "giai": "'Enjoy' nhấn trọng âm âm tiết 2; 'visit', 'happen', 'open' nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: student, teacher, invite, farmer.", "lua_chon": ["student", "teacher", "invite", "farmer"], "dap_an": 2, "giai": "'Invite' nhấn âm tiết 2; các danh từ còn lại nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: history, library, important, family.", "lua_chon": ["history", "library", "important", "family"], "dap_an": 2, "giai": "'Important' nhấn âm tiết 2; các từ còn lại nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: festival, tradition, celebrate, cultural.", "lua_chon": ["festival", "tradition", "celebrate", "cultural"], "dap_an": 1, "giai": "'Tradition' nhấn âm tiết 2; các từ còn lại nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: pollution, recycle, environment, festival.", "lua_chon": ["pollution", "recycle", "environment", "festival"], "dap_an": 3, "giai": "'Festival' nhấn âm tiết 1; các từ còn lại nhấn âm tiết 2."},
        {"hoi": "Kì 1 - Nam ______ in this neighborhood since 2018.", "lua_chon": ["lives", "lived", "has lived", "is living"], "dap_an": 2, "giai": "Có 'since 2018' và hành động kéo dài đến hiện tại -> thì Hiện tại hoàn thành (has lived)."},
        {"hoi": "Kì 1 - When I arrived at the station, the train ______.", "lua_chon": ["leaves", "has left", "had left", "was leaving"], "dap_an": 2, "giai": "Hành động tàu rời ga xảy ra trước một thời điểm/hành động trong quá khứ -> Quá khứ hoàn thành (had left)."},
        {"hoi": "Kì 1 - While we ______ in the park, it started to rain heavily.", "lua_chon": ["walk", "walked", "were walking", "have walked"], "dap_an": 2, "giai": "Hành động đang diễn ra trong quá khứ thì hành động khác xen vào -> Quá khứ tiếp diễn (were walking)."},
        {"hoi": "Kì 1 - She asked me where I ______ my summer holiday.", "lua_chon": ["spend", "will spend", "spent", "am spending"], "dap_an": 2, "giai": "Câu gián tiếp tường thuật ở thì quá khứ ('asked') -> lùi thì về Quá khứ đơn (spent)."},
        {"hoi": "Kì 1 - The teacher told us ______ noise in the classroom.", "lua_chon": ["not make", "not to make", "don't make", "making not"], "dap_an": 1, "giai": "Câu mệnh lệnh gián tiếp phủ định dùng cấu trúc 'tell someone not to do something'."},
        {"hoi": "Kì 1 - If you don't hurry, you ______ the school bus.", "lua_chon": ["miss", "missed", "will miss", "would miss"], "dap_an": 2, "giai": "Câu điều kiện loại 1 diễn tả sự việc có thể xảy ra ở hiện tại/tương lai: If + S + V(hiện tại), S + will + V."},
        {"hoi": "Kì 1 - This is the most interesting book ______ I have ever read.", "lua_chon": ["who", "whom", "which", "that"], "dap_an": 3, "giai": "Sau so sánh nhất ('the most interesting') ưu tiên dùng đại từ quan hệ 'that'."},
        {"hoi": "Kì 1 - The girl ______ is standing next to Lan is our new classmate.", "lua_chon": ["which", "who", "whom", "whose"], "dap_an": 1, "giai": "'The girl' là người và làm chủ ngữ cho mệnh đề quan hệ -> dùng 'who'."},
        {"hoi": "Kì 1 - English ______ widely in many countries around the world.", "lua_chon": ["speaks", "spoke", "is spoken", "has spoken"], "dap_an": 2, "giai": "Chủ ngữ 'English' chịu tác động của hành động và là sự thật hiển nhiên -> Bị động hiện tại đơn (is spoken)."},
        {"hoi": "Kì 1 - A new library ______ in our town last year.", "lua_chon": ["builds", "built", "was built", "has built"], "dap_an": 2, "giai": "Dấu hiệu 'last year' + nghĩa bị động -> Quá khứ đơn bị động (was built)."},
        {"hoi": "Kì 1 - My brother is interested in ______ old stamps.", "lua_chon": ["collect", "collecting", "collected", "to collect"], "dap_an": 1, "giai": "Sau giới từ 'in' dùng danh động từ (V-ing): collecting."},
        {"hoi": "Kì 1 - We suggest ______ public transport to reduce air pollution.", "lua_chon": ["use", "to use", "using", "used"], "dap_an": 2, "giai": "Cấu trúc 'suggest + V-ing' dùng để đề xuất một hành động chung."},
        {"hoi": "Kì 1 - Lan is ______ than her sister at playing the piano.", "lua_chon": ["good", "better", "best", "well"], "dap_an": 1, "giai": "So sánh hơn của tính từ bất quy tắc 'good' là 'better'."},
        {"hoi": "Kì 1 - Today is ______ than yesterday because of the cold wind.", "lua_chon": ["cold", "colder", "coldest", "more cold"], "dap_an": 1, "giai": "So sánh hơn với tính từ ngắn 'cold' thêm '-er' -> colder."},
        {"hoi": "Kì 1 - There isn't ______ milk left in the fridge.", "lua_chon": ["some", "any", "many", "few"], "dap_an": 1, "giai": "'Milk' là danh từ không đếm được và câu ở thể phủ định -> dùng 'any'."},
        {"hoi": "Kì 1 - How ______ students are there in your class?", "lua_chon": ["much", "many", "long", "often"], "dap_an": 1, "giai": "'Students' là danh từ đếm được số nhiều -> hỏi số lượng dùng 'How many'."},
        {"hoi": "Kì 1 - You ______ wear a helmet when riding a motorbike in Vietnam.", "lua_chon": ["must", "may", "might", "could"], "dap_an": 0, "giai": "'Must' diễn tả quy định, sự bắt buộc rõ ràng."},
        {"hoi": "Kì 1 - You ______ stay up too late before an important exam.", "lua_chon": ["should", "shouldn't", "must", "can"], "dap_an": 1, "giai": "Lời khuyên không nên làm gì -> 'shouldn't'."},
        {"hoi": "Kì 1 - Ba: \"Would you like a cup of tea?\" - Minh: \"______\"", "lua_chon": ["Yes, I would like.", "Yes, please. That sounds nice.", "No, I don't.", "I'm fine, thanks."], "dap_an": 1, "giai": "Đáp lại lời mời lịch sự một cách tự nhiên -> 'Yes, please. That sounds nice.'"},
        {"hoi": "Kì 1 - Mai: \"Thank you very much for helping me with my homework.\" - Hoa: \"______\"", "lua_chon": ["You're welcome.", "Yes, I do.", "No problem at all is wrong.", "I don't mind."], "dap_an": 0, "giai": "Đáp lại lời cảm ơn phổ biến và lịch sự nhất -> 'You're welcome.'"},
        {"hoi": "Kì 1 - Local artisans help ______ traditional crafts in our village.", "lua_chon": ["preserve", "destroy", "forget", "waste"], "dap_an": 0, "giai": "'Preserve' nghĩa là bảo tồn, gìn giữ nghề thủ công truyền thống."},
        {"hoi": "Kì 1 - Air ______ is a serious problem in big cities with heavy traffic.", "lua_chon": ["pollution", "solution", "celebration", "decoration"], "dap_an": 0, "giai": "'Air pollution' là ô nhiễm không khí."},
        {"hoi": "Kì 1 - Turning off lights when leaving a room helps ______ electricity.", "lua_chon": ["save", "spend", "lose", "pollute"], "dap_an": 0, "giai": "'Save electricity' nghĩa là tiết kiệm điện."},
        {"hoi": "Kì 1 - A good ______ between study and relaxation helps students stay healthy.", "lua_chon": ["balance", "problem", "noise", "mistake"], "dap_an": 0, "giai": "'Balance between A and B' nghĩa là sự cân bằng giữa A và B."},
        {"hoi": "Kì 1 - She has a very ______ lifestyle; she exercises every morning and eats healthy food.", "lua_chon": ["healthy", "lazy", "careless", "noisy"], "dap_an": 0, "giai": "Lối sống lành mạnh, tốt cho sức khỏe -> 'healthy lifestyle'."},
        {"hoi": "Kì 1 - Teenagers sometimes feel ______ when exams are coming soon.", "lua_chon": ["stressed", "relaxing", "boredom", "peace"], "dap_an": 0, "giai": "'Stressed' (tính từ) diễn tả cảm giác căng thẳng, áp lực."},
        {"hoi": "Kì 1 - We should ______ plastic bags and use reusable shopping bags instead.", "lua_chon": ["reduce", "increase", "throw", "burn"], "dap_an": 0, "giai": "'Reduce plastic bags' nghĩa là giảm sử dụng túi ni-lông."},
        {"hoi": "Kì 1 - ______ is the process of making used materials into new products.", "lua_chon": ["Recycling", "Farming", "Traveling", "Camping"], "dap_an": 0, "giai": "'Recycling' là tái chế."},
        {"hoi": "Kì 1 - The museum is famous for its ______ artifacts from ancient times.", "lua_chon": ["valuable", "empty", "broken", "cheap"], "dap_an": 0, "giai": "'Valuable artifacts' là những hiện vật có giá trị."},
        {"hoi": "Kì 1 - He works very ______ so that he can pass the entrance exam.", "lua_chon": ["hard", "hardly", "harder", "hardest"], "dap_an": 0, "giai": "'Hard' (trạng từ) nghĩa là chăm chỉ, tích cực; 'hardly' mang nghĩa phủ định 'hầu như không'."},
        {"hoi": "Kì 1 - They ______ to Da Nang for their family vacation two weeks ago.", "lua_chon": ["go", "went", "have gone", "are going"], "dap_an": 1, "giai": "'Two weeks ago' là mốc thời gian quá khứ xác định -> Quá khứ đơn (went)."},
        {"hoi": "Kì 1 - I haven't seen my cousin ______ last Tet holiday.", "lua_chon": ["for", "since", "in", "at"], "dap_an": 1, "giai": "'Since + mốc thời gian' (last Tet holiday)."},
        {"hoi": "Kì 1 - We have been best friends ______ five years.", "lua_chon": ["since", "for", "during", "from"], "dap_an": 1, "giai": "'For + khoảng thời gian' (five years)."},
        {"hoi": "Kì 1 - The man ______ car was parked outside is our new neighbor.", "lua_chon": ["who", "whom", "whose", "which"], "dap_an": 2, "giai": "Chỉ sự sở hữu ('car' thuộc về người đàn ông) -> dùng 'whose'."},
        {"hoi": "Kì 1 - Do you know the place ______ they held the festival last month?", "lua_chon": ["where", "which", "who", "when"], "dap_an": 0, "giai": "'The place' chỉ địa điểm, trong mệnh đề có chủ ngữ và động từ hoàn chỉnh -> dùng 'where'."},
        {"hoi": "Kì 1 - If we plant more trees, the air ______ fresher.", "lua_chon": ["becomes", "became", "will become", "would become"], "dap_an": 2, "giai": "Câu điều kiện loại 1: If + S + V(hiện tại), S + will + V."},
        {"hoi": "Kì 1 - Neither Peter nor his brothers ______ at home right now.", "lua_chon": ["is", "are", "was", "be"], "dap_an": 1, "giai": "Với 'Neither... nor...', động từ chia theo chủ ngữ gần nhất ('his brothers' số nhiều) -> 'are'."},
        {"hoi": "Kì 1 - Both Lan and Nga ______ to the English club every Friday.", "lua_chon": ["go", "goes", "going", "gone"], "dap_an": 0, "giai": "'Both A and B' luôn đi với động từ số nhiều -> 'go'."},
        {"hoi": "Kì 1 - She spoke so ______ that everyone in the room could hear her clearly.", "lua_chon": ["loudly", "loud", "louder", "loudness"], "dap_an": 0, "giai": "Bổ nghĩa cho động từ 'spoke' dùng trạng từ 'loudly'."},
        {"hoi": "Kì 1 - It was such a ______ movie that we watched it twice.", "lua_chon": ["fascinating", "fascinated", "fascinate", "fascination"], "dap_an": 0, "giai": "Tính từ đuôi '-ing' ('fascinating') miêu tả tính chất của bộ phim."},
        {"hoi": "Kì 1 - We were ______ by the beauty of the sunset over the mountains.", "lua_chon": ["amazed", "amazing", "amaze", "amazement"], "dap_an": 0, "giai": "Tính từ đuôi '-ed' ('amazed') diễn tả cảm xúc của con người."},
        {"hoi": "Kì 1 - Could you give me some ______ on how to learn vocabulary effectively?", "lua_chon": ["advice", "advices", "advise", "adviser"], "dap_an": 0, "giai": "'Advice' (lời khuyên) là danh từ không đếm được, không thêm '-s'."},
        {"hoi": "Kì 1 - Please ______ the form carefully before submitting it.", "lua_chon": ["fill in", "look for", "turn off", "give up"], "dap_an": 0, "giai": "'Fill in (the form)' nghĩa là điền thông tin vào mẫu đơn."},
        {"hoi": "Kì 1 - Don't ______ hope; keep practicing and you will improve.", "lua_chon": ["give up", "put on", "take off", "wake up"], "dap_an": 0, "giai": "'Give up' nghĩa là từ bỏ."},
        {"hoi": "Kì 1 - Public libraries provide free ______ to books and digital resources.", "lua_chon": ["access", "accident", "activity", "address"], "dap_an": 0, "giai": "'Access to something' nghĩa là quyền/sự tiếp cận với điều gì."},
        {"hoi": "Kì 1 - Traditional festivals are an important part of our cultural ______.", "lua_chon": ["heritage", "weather", "traffic", "furniture"], "dap_an": 0, "giai": "'Cultural heritage' là di sản văn hóa."},
        {"hoi": "Kì 1 - The local community organized a clean-up day to ______ the beach.", "lua_chon": ["protect", "damage", "pollute", "ignore"], "dap_an": 0, "giai": "'Protect the beach' nghĩa là bảo vệ bãi biển."},
        {"hoi": "Kì 1 - Learning a foreign language requires patience and regular ______.", "lua_chon": ["practice", "noise", "trouble", "delay"], "dap_an": 0, "giai": "'Regular practice' là sự luyện tập thường xuyên."},
        {"hoi": "Kì 1 - He forgot to set his alarm, so he ______ late for school.", "lua_chon": ["woke up", "got up", "turned up", "gave up"], "dap_an": 1, "giai": "'Get up late' (hoặc 'wake up late') diễn tả dậy muộn; ở đây 'get up late' sát nghĩa dậy trễ giờ học."},
        {"hoi": "Kì 1 - This smartphone is much ______ than the old one I used last year.", "lua_chon": ["modern", "more modern", "most modern", "modernly"], "dap_an": 1, "giai": "Tính từ dài 'modern' dùng so sánh hơn với 'more modern'."},
        {"hoi": "Kì 1 - Among the three students, Linh runs the ______.", "lua_chon": ["fast", "faster", "fastest", "more fast"], "dap_an": 2, "giai": "So sánh nhất trong nhóm 3 người dùng 'the fastest'."},
        {"hoi": "Kì 1 - \"Let's go to the bookshop this afternoon.\" - \"______\"", "lua_chon": ["That's a great idea!", "Yes, I can.", "No, I haven't.", "It's five kilometers."], "dap_an": 0, "giai": "Đồng tình với lời rủ/đề xuất -> 'That's a great idea!'."},
        {"hoi": "Kì 1 - \"How far is it from your house to school?\" - \"______\"", "lua_chon": ["About two kilometers.", "For two hours.", "Every morning.", "By bicycle."], "dap_an": 0, "giai": "Câu hỏi khoảng cách ('How far') trả lời bằng quãng đường -> 'About two kilometers.'."},
        {"hoi": "Kì 1 - \"How often do you go to the library?\" - \"______\"", "lua_chon": ["Twice a week.", "Last Sunday.", "Very interesting.", "At the corner."], "dap_an": 0, "giai": "Câu hỏi tần suất ('How often') trả lời bằng mức độ thường xuyên -> 'Twice a week.'."},
        {"hoi": "Kì 1 - \"Why don't we take part in the green campaign?\" - \"______\"", "lua_chon": ["Good idea! Count me in.", "Yes, I am.", "Two days ago.", "It's over there."], "dap_an": 0, "giai": "Đáp lại lời gợi ý tham gia hoạt động một cách hào hứng -> 'Good idea! Count me in.'."},
        {"hoi": "Kì 1 - The ______ of living in the countryside is peace and fresh air.", "lua_chon": ["advantage", "disadvantage", "crowdedness", "pollution"], "dap_an": 0, "giai": "Không khí trong lành và yên bình là ưu điểm ('advantage')."},
        {"hoi": "Kì 1 - Heavy traffic during rush hour is a common ______ in big cities.", "lua_chon": ["issue", "holiday", "gift", "song"], "dap_an": 0, "giai": "'Issue' (vấn đề) phù hợp với tình trạng ùn tắc giờ cao điểm."},
        {"hoi": "Kì 1 - Students should manage their time ______ to avoid last-minute stress.", "lua_chon": ["effectively", "effect", "effective", "effectiveness"], "dap_an": 0, "giai": "Bổ nghĩa cho động từ 'manage' dùng trạng từ 'effectively'."},
        {"hoi": "Kì 1 - Reading English stories is a helpful way to ______ your vocabulary.", "lua_chon": ["expand", "lose", "hide", "break"], "dap_an": 0, "giai": "'Expand vocabulary' nghĩa là mở rộng vốn từ vựng."},
        {"hoi": "Kì 1 - The festival attracts thousands of ______ every spring.", "lua_chon": ["visitors", "drivers", "doctors", "farmers"], "dap_an": 0, "giai": "Lễ hội thu hút hàng nghìn du khách/khách tham quan ('visitors')."},
        {"hoi": "Kì 1 - We need to ______ more information before making a final decision.", "lua_chon": ["gather", "waste", "forget", "cancel"], "dap_an": 0, "giai": "'Gather information' nghĩa là thu thập thông tin."},
        {"hoi": "Kì 1 - She is very ______; she always helps classmates who struggle with lessons.", "lua_chon": ["helpful", "selfish", "impolite", "careless"], "dap_an": 0, "giai": "Hay giúp đỡ bạn bè là người tốt bụng, hay giúp đỡ ('helpful')."},
        {"hoi": "Kì 1 - If it rains tomorrow, the outdoor match ______ postponed.", "lua_chon": ["is", "was", "will be", "has been"], "dap_an": 2, "giai": "Câu điều kiện loại 1 dạng bị động: If + S + V(hiện tại), S + will be + V3/ed."},
        {"hoi": "Kì 1 - My dad ______ in a bank for more than fifteen years.", "lua_chon": ["works", "worked", "has worked", "is working"], "dap_an": 2, "giai": "'For more than fifteen years' chỉ khoảng thời gian kéo dài tới hiện tại -> Hiện tại hoàn thành."},
        {"hoi": "Kì 1 - Tom said he ______ visit his grandparents the following weekend.", "lua_chon": ["will", "would", "can", "may"], "dap_an": 1, "giai": "Câu gián tiếp lùi thì 'will' -> 'would' ('the following weekend')."},
        {"hoi": "Kì 1 - The cake ______ by my mother looks delicious.", "lua_chon": ["making", "made", "make", "makes"], "dap_an": 1, "giai": "Rút gọn mệnh đề quan hệ bị động ('which was made') -> 'made'."},
        {"hoi": "Kì 1 - People who live in noisy areas may suffer from ______ problems.", "lua_chon": ["hearing", "cooking", "gardening", "painting"], "dap_an": 0, "giai": "Tiếng ồn lớn lâu ngày có thể gây ảnh hưởng đến thính giác ('hearing problems')."},
        {"hoi": "Kì 1 - Using solar energy helps reduce our dependence on ______ fuels.", "lua_chon": ["fossil", "fresh", "sweet", "soft"], "dap_an": 0, "giai": "'Fossil fuels' nghĩa là nhiên liệu hóa thạch."},
        {"hoi": "Kì 1 - A ______ is someone who travels to different places for pleasure.", "lua_chon": ["tourist", "mechanic", "architect", "chemist"], "dap_an": 0, "giai": "Người đi du lịch tham quan gọi là 'tourist'."},
        {"hoi": "Kì 1 - Good communication skills are essential for ______ teamwork.", "lua_chon": ["effective", "effectively", "effect", "ineffective"], "dap_an": 0, "giai": "Trước danh từ 'teamwork' cần tính từ 'effective'."},
        {"hoi": "Kì 1 - You should ______ attention to the teacher's instructions in class.", "lua_chon": ["pay", "make", "do", "take"], "dap_an": 0, "giai": "Cụm cố định 'pay attention to' nghĩa là chú ý tới."},
        {"hoi": "Kì 1 - We decided to ______ a picnic in the hills this Sunday.", "lua_chon": ["have", "do", "make", "get"], "dap_an": 0, "giai": "Cụm từ 'have a picnic' nghĩa là đi dã ngoại."},
        {"hoi": "Kì 1 - That song always ______ me of my childhood memories.", "lua_chon": ["reminds", "remembers", "thinks", "recalls"], "dap_an": 0, "giai": "'Remind someone of something' nghĩa là gợi cho ai nhớ tới điều gì."},
        {"hoi": "Kì 1 - Saving water is everyone's ______.", "lua_chon": ["responsibility", "responsible", "responsibly", "irresponsible"], "dap_an": 0, "giai": "Sau sở hữu cách 'everyone's' cần danh từ 'responsibility' (trách nhiệm)."},
        {"hoi": "Kì 1 - He apologized ______ arriving late for the meeting.", "lua_chon": ["for", "to", "with", "on"], "dap_an": 0, "giai": "Cấu trúc 'apologize to someone for doing something'."},
        {"hoi": "Kì 1 - The air in the mountains is ______ than in the city center.", "lua_chon": ["cleaner", "clean", "cleanest", "more clean"], "dap_an": 0, "giai": "So sánh hơn của tính từ ngắn 'clean' là 'cleaner'."},
        {"hoi": "Kì 1 - There are ______ apples in the basket; let's make an apple pie.", "lua_chon": ["a few", "a little", "much", "any"], "dap_an": 0, "giai": "'Apples' là danh từ đếm được số nhiều và mang nghĩa tích cực ('có một vài quả') -> 'a few'."},
        {"hoi": "Kì 1 - We have very ______ time left before the bell rings.", "lua_chon": ["little", "few", "many", "several"], "dap_an": 0, "giai": "'Time' không đếm được và mang nghĩa 'rất ít' -> 'little'."},
        {"hoi": "Kì 1 - She enjoys ______ books in a quiet corner of the library.", "lua_chon": ["reading", "read", "to reading", "readed"], "dap_an": 0, "giai": "'Enjoy + V-ing'."},
        {"hoi": "Kì 1 - They promised ______ us as soon as they arrived.", "lua_chon": ["calling", "to call", "call", "called"], "dap_an": 1, "giai": "'Promise + to V' (hứa làm gì)."},
        {"hoi": "Kì 1 - The project was ______ because of the bad weather.", "lua_chon": ["delayed", "improved", "celebrated", "invented"], "dap_an": 0, "giai": "'Delayed' nghĩa là bị trì hoãn."},
        {"hoi": "Kì 1 - Practicing speaking English every day helps build ______.", "lua_chon": ["confidence", "confident", "confidently", "unconfident"], "dap_an": 0, "giai": "Sau động từ 'build' cần danh từ 'confidence' (sự tự tin)."},
        {"hoi": "Kì 1 - People should ______ wild animals and their natural habitats.", "lua_chon": ["protect", "hunt", "harm", "destroy"], "dap_an": 0, "giai": "'Protect wild animals and their natural habitats' nghĩa là bảo vệ động vật hoang dã và môi trường sống tự nhiên."},
        {"hoi": "Kì 1 - The local market is ______ on weekends than on weekdays.", "lua_chon": ["busier", "busy", "busiest", "more busy"], "dap_an": 0, "giai": "Tính từ tận cùng '-y' đổi thành '-ier' trong so sánh hơn -> 'busier'."},
        {"hoi": "Kì 1 - \"What do you do in your free time?\" - \"______\"", "lua_chon": ["I usually listen to music and read.", "I'm twelve years old.", "It's next to the post office.", "Yes, I'd love to."], "dap_an": 0, "giai": "Trả lời câu hỏi về sở thích/hoạt động rảnh rỗi -> 'I usually listen to music and read.'."},
        {"hoi": "Kì 1 - \"Can you show me the way to the bus stop?\" - \"______\"", "lua_chon": ["Sure. Go straight and turn left.", "No, I don't like buses.", "Two dollars, please.", "Yesterday evening."], "dap_an": 0, "giai": "Đáp lại lời hỏi đường lịch sự -> 'Sure. Go straight and turn left.'."},
        {"hoi": "Kì 1 - Keeping your study desk tidy helps you ______ better.", "lua_chon": ["focus", "waste", "forget", "panic"], "dap_an": 0, "giai": "'Focus better' nghĩa là tập trung tốt hơn."},
        {"hoi": "Kì 1 - Which of the following is a renewable source of energy?", "lua_chon": ["Solar power", "Coal", "Petrol", "Natural gas"], "dap_an": 0, "giai": "'Solar power' (năng lượng mặt trời) là năng lượng tái tạo."},
        {"hoi": "Kì 1 - A ______ is a person who writes articles for newspapers or magazines.", "lua_chon": ["journalist", "dentist", "carpenter", "pilot"], "dap_an": 0, "giai": "Nhà báo/phóng viên viết bài cho báo chí là 'journalist'."},
        {"hoi": "Kì 1 - When reading a multiple-choice passage, looking for keywords in the question helps you ______.", "lua_chon": ["locate relevant information quickly", "skip the whole passage", "ignore the options", "change the title"], "dap_an": 0, "giai": "Xác định từ khóa giúp tìm nhanh đoạn chứa thông tin liên quan trong bài đọc."},
        {"hoi": "Kì 2 - I wish I ______ speak English as fluently as a native speaker.", "lua_chon": ["can", "could", "will", "am"], "dap_an": 1, "giai": "Câu ước ở hiện tại diễn tả điều chưa có thật ở hiện tại: S + wish + S + V(quá khứ đơn / could)."},
        {"hoi": "Kì 2 - She wishes she ______ more time to review for the entrance exam.", "lua_chon": ["has", "had", "will have", "is having"], "dap_an": 1, "giai": "Ước ở hiện tại ('more time' chưa có) -> dùng quá khứ đơn 'had'."},
        {"hoi": "Kì 2 - If I ______ a bird, I would fly around the world.", "lua_chon": ["am", "was", "were", "will be"], "dap_an": 2, "giai": "Câu điều kiện loại 2 (giả định trái thực tế ở hiện tại): trong văn chuẩn thường dùng 'were' cho mọi ngôi."},
        {"hoi": "Kì 2 - If he studied harder, he ______ better exam results.", "lua_chon": ["gets", "got", "will get", "would get"], "dap_an": 3, "giai": "Câu điều kiện loại 2: If + S + V(quá khứ đơn), S + would/could + V."},
        {"hoi": "Kì 2 - Although it rained heavily, they went on a camping trip. (Closest meaning)", "lua_chon": ["Despite the heavy rain, they went on a camping trip.", "Because it rained heavily, they stayed home.", "If it rained heavily, they would go.", "They didn't go because of the rain."], "dap_an": 0, "giai": "'Although + mệnh đề' tương đương với 'Despite/In spite of + cụm danh từ' ('Despite the heavy rain')."},
        {"hoi": "Kì 2 - Because the traffic was bad, we arrived late for school. (Closest meaning)", "lua_chon": ["Because of the bad traffic, we arrived late for school.", "Although the traffic was bad, we arrived on time.", "We arrived early because the traffic was good.", "If the traffic is bad, we arrive early."], "dap_an": 0, "giai": "'Because + mệnh đề' tương đương với 'Because of + cụm danh từ' ('Because of the bad traffic')."},
        {"hoi": "Kì 2 - The book ______ I bought yesterday is about science discoveries.", "lua_chon": ["who", "whom", "which", "where"], "dap_an": 2, "giai": "'The book' là vật -> dùng đại từ quan hệ 'which' (hoặc 'that')."},
        {"hoi": "Kì 2 - Da Nang, ______ is a coastal city in central Vietnam, attracts many tourists.", "lua_chon": ["which", "that", "who", "what"], "dap_an": 0, "giai": "Mệnh đề quan hệ không xác định (có dấu phẩy) chỉ vật -> dùng 'which', không dùng 'that'."},
        {"hoi": "Kì 2 - My father, ______ has taught math for 20 years, is very patient.", "lua_chon": ["who", "whom", "which", "whose"], "dap_an": 0, "giai": "Mệnh đề quan hệ có dấu phẩy chỉ người làm chủ ngữ -> dùng 'who'."},
        {"hoi": "Kì 2 - He asked me if I ______ to the concert the night before.", "lua_chon": ["go", "went", "had gone", "have gone"], "dap_an": 2, "giai": "'The night before' là dấu hiệu chuyển từ 'last night' trong lời nói gián tiếp -> lùi về Quá khứ hoàn thành (had gone)."},
        {"hoi": "Kì 2 - \"Why don't we plant more trees around the schoolyard?\" means:", "lua_chon": ["Let's plant more trees around the schoolyard.", "We mustn't plant trees.", "We planted trees yesterday.", "Trees are not necessary."], "dap_an": 0, "giai": "'Why don't we + V...?' là cấu trúc gợi ý/rủ rê tương đương 'Let's + V...'."},
        {"hoi": "Kì 2 - \"How about ______ a survey on students' reading habits?\"", "lua_chon": ["do", "to do", "doing", "did"], "dap_an": 2, "giai": "Cấu trúc 'How about + V-ing' dùng để đưa ra lời đề nghị."},
        {"hoi": "Kì 2 - Unless we protect the environment, natural resources ______ quickly.", "lua_chon": ["run out", "ran out", "will run out", "would run out"], "dap_an": 2, "giai": "'Unless' ≈ 'If... not'; mệnh đề chính dùng tương lai đơn 'will run out'."},
        {"hoi": "Kì 2 - \"Unless you work hard, you won't pass the test\" means:", "lua_chon": ["If you don't work hard, you won't pass the test.", "If you work hard, you won't pass the test.", "Because you work hard, you fail the test.", "You passed the test without working."], "dap_an": 0, "giai": "'Unless + mệnh đề khẳng định' = 'If + mệnh đề phủ định'."},
        {"hoi": "Kì 2 - It takes me about 30 minutes ______ to school every day. (Closest meaning)", "lua_chon": ["I spend about 30 minutes going to school every day.", "I take 30 minutes to go to school every week.", "Going to school takes me 30 hours.", "I don't go to school."], "dap_an": 0, "giai": "'It takes + sb + time + to V' ≈ 'S + spend + time + V-ing'."},
        {"hoi": "Kì 2 - The weather was so cold that we couldn't go swimming. (Closest meaning)", "lua_chon": ["It was such cold weather that we couldn't go swimming.", "The weather was too warm to swim.", "We went swimming because it was cold.", "The weather wasn't cold enough to swim."], "dap_an": 0, "giai": "'So + adj + that' tương đương với 'Such + (a/an) + adj + N + that'."},
        {"hoi": "Kì 2 - She is too young ______ this heavy box.", "lua_chon": ["carry", "carrying", "to carry", "carried"], "dap_an": 2, "giai": "Cấu trúc 'too + adj/adv + (for someone) + to V' (quá... để có thể làm gì)."},
        {"hoi": "Kì 2 - He is old enough ______ a motorbike safely.", "lua_chon": ["ride", "riding", "to ride", "rode"], "dap_an": 2, "giai": "Cấu trúc 'adj/adv + enough + (for someone) + to V' (đủ... để làm gì)."},
        {"hoi": "Kì 2 - I ______ to bed early last night so that I would feel refreshed today.", "lua_chon": ["go", "went", "have gone", "was going"], "dap_an": 1, "giai": "'Last night' + sự việc đã xảy ra -> Quá khứ đơn 'went'."},
        {"hoi": "Kì 2 - While my mother ______ dinner, my father was watering the plants.", "lua_chon": ["cooked", "was cooking", "cooks", "has cooked"], "dap_an": 1, "giai": "Hai hành động diễn ra song song trong quá khứ -> dùng Quá khứ tiếp diễn 'was cooking'."},
        {"hoi": "Kì 2 - The report ______ by the team before the deadline yesterday.", "lua_chon": ["finished", "was finished", "had been finished", "has finished"], "dap_an": 2, "giai": "Hành động hoàn tất trước một mốc trong quá khứ ('before the deadline yesterday') ở dạng bị động -> 'had been finished'."},
        {"hoi": "Kì 2 - All plastic waste must ______ properly to protect marine life.", "lua_chon": ["sort", "be sorted", "sorting", "sorted"], "dap_an": 1, "giai": "Động từ khuyết thiếu 'must' ở dạng bị động: 'must be + V3/ed' ('must be sorted')."},
        {"hoi": "Kì 2 - We are looking forward to ______ the entrance exam results.", "lua_chon": ["receive", "receiving", "received", "be received"], "dap_an": 1, "giai": "'Look forward to + V-ing' (mong chờ làm gì)."},
        {"hoi": "Kì 2 - She used ______ in a small village before moving to the city.", "lua_chon": ["live", "to live", "living", "lived"], "dap_an": 1, "giai": "'Used to + V' diễn tả thói quen hoặc trạng thái từng tồn tại trong quá khứ."},
        {"hoi": "Kì 2 - My sister is used to ______ up early for her morning classes.", "lua_chon": ["get", "getting", "got", "to get"], "dap_an": 1, "giai": "'Be used to + V-ing' diễn tả sự quen thuộc với việc gì ở hiện tại."},
        {"hoi": "Kì 2 - The more you practice reading comprehension, ______ you become at identifying main ideas.", "lua_chon": ["the good", "the better", "better", "the best"], "dap_an": 1, "giai": "So sánh kép: 'The + so sánh hơn + S + V, the + so sánh hơn + S + V'."},
        {"hoi": "Kì 2 - The harder we work now, ______ prepared we will be for Grade 10.", "lua_chon": ["more", "the more", "most", "much"], "dap_an": 1, "giai": "Cấu trúc so sánh kép 'The harder..., the more prepared...'."},
        {"hoi": "Kì 2 - Climate change has a negative ______ on agriculture and coastal areas.", "lua_chon": ["impact", "benefit", "celebration", "invention"], "dap_an": 0, "giai": "'Have an impact on' nghĩa là có tác động/ảnh hưởng tới."},
        {"hoi": "Kì 2 - Students should develop ______ thinking skills to solve problems logically.", "lua_chon": ["critical", "empty", "noisy", "careless"], "dap_an": 0, "giai": "'Critical thinking skills' nghĩa là kĩ năng tư duy phản biện."},
        {"hoi": "Kì 2 - Time management is a vital ______ for secondary school students.", "lua_chon": ["skill", "weather", "fruit", "ticket"], "dap_an": 0, "giai": "Quản lí thời gian là một kĩ năng quan trọng ('a vital skill')."},
        {"hoi": "Kì 2 - We can ______ energy by using LED bulbs and unplugging unused devices.", "lua_chon": ["conserve", "waste", "pollute", "destroy"], "dap_an": 0, "giai": "'Conserve energy' nghĩa là bảo tồn/tiết kiệm năng lượng."},
        {"hoi": "Kì 2 - Volunteering at a local shelter is a ______ experience for teenagers.", "lua_chon": ["meaningful", "meaningless", "harmful", "boring"], "dap_an": 0, "giai": "Hoạt động tình nguyện mang lại trải nghiệm ý nghĩa ('meaningful experience')."},
        {"hoi": "Kì 2 - Rapid urbanization can lead to overcrowding and ______ of infrastructure.", "lua_chon": ["pressure", "happiness", "silence", "vacation"], "dap_an": 0, "giai": "Đô thị hóa nhanh có thể tạo áp lực ('pressure') lên cơ sở hạ tầng."},
        {"hoi": "Kì 2 - Digital learning platforms make it easier for students to ______ study materials anytime.", "lua_chon": ["access", "lose", "hide", "break"], "dap_an": 0, "giai": "'Access study materials' nghĩa là truy cập tài liệu học tập."},
        {"hoi": "Kì 2 - Staying calm during a test helps you ______ careless mistakes.", "lua_chon": ["avoid", "make", "increase", "repeat"], "dap_an": 0, "giai": "'Avoid careless mistakes' nghĩa là tránh mắc lỗi bất cẩn."},
        {"hoi": "Kì 2 - He showed great ______ when facing unexpected difficulties in the competition.", "lua_chon": ["determination", "hesitation", "laziness", "confusion"], "dap_an": 0, "giai": "'Determination' nghĩa là sự quyết tâm, kiên định."},
        {"hoi": "Kì 2 - A balanced diet includes enough protein, vitamins, and ______.", "lua_chon": ["minerals", "rubbish", "traffic", "noise"], "dap_an": 0, "giai": "Chế độ ăn cân bằng cần đạm, vitamin và khoáng chất ('minerals')."},
        {"hoi": "Kì 2 - Doing regular physical exercise improves both physical health and ______ well-being.", "lua_chon": ["mental", "wooden", "plastic", "loud"], "dap_an": 0, "giai": "'Mental well-being' nghĩa là sức khỏe tinh thần."},
        {"hoi": "Kì 2 - The school organized a workshop to raise students' ______ about cyber safety.", "lua_chon": ["awareness", "pollution", "distance", "price"], "dap_an": 0, "giai": "'Raise awareness about' nghĩa là nâng cao nhận thức về."},
        {"hoi": "Kì 2 - If we don't stop cutting down forests, many species will lose their ______.", "lua_chon": ["habitats", "tickets", "menus", "uniforms"], "dap_an": 0, "giai": "Phá rừng khiến nhiều loài mất môi trường sống ('habitats')."},
        {"hoi": "Kì 2 - \"I've just passed the mock exam with a high score!\" - \"______\"", "lua_chon": ["Congratulations! You worked so hard.", "I'm sorry to hear that.", "It doesn't matter.", "No, thanks."], "dap_an": 0, "giai": "Chúc mừng khi bạn đạt kết quả tốt -> 'Congratulations! You worked so hard.'."},
        {"hoi": "Kì 2 - \"I'm afraid I can't join the trip this Sunday because I'm sick.\" - \"______\"", "lua_chon": ["Oh, I'm sorry to hear that. Get well soon!", "Great! See you there.", "Yes, I do.", "Two hours ago."], "dap_an": 0, "giai": "Thể hiện sự cảm thông và chúc mau khỏe khi người khác bị ốm -> 'Oh, I'm sorry to hear that. Get well soon!'."},
        {"hoi": "Kì 2 - \"Do you mind if I open the window? It's a bit stuffy here.\" - \"______\"", "lua_chon": ["Not at all. Go ahead.", "Yes, I would love to.", "Two kilometers.", "Last Monday."], "dap_an": 0, "giai": "'Not at all. Go ahead.' nghĩa là 'Không phiền đâu, cứ tự nhiên.'."},
        {"hoi": "Kì 2 - \"What do you think about learning English through songs and movies?\" - \"______\"", "lua_chon": ["I find it really engaging and effective.", "It's twenty past ten.", "At the bus station.", "Yes, I have."], "dap_an": 0, "giai": "Nêu quan điểm tích cực về phương pháp học -> 'I find it really engaging and effective.'."},
        {"hoi": "Kì 2 - In a reading passage, the word \"it\" in \"It helps students save time\" usually refers to:", "lua_chon": ["a noun or activity mentioned earlier in the sentence/preceding sentence", "the final punctuation mark", "the author's signature", "an unrelated topic"], "dap_an": 0, "giai": "Đại từ 'it' thường thay thế cho danh từ số ít hoặc hành động/sự việc đã nhắc tới trước đó."},
        {"hoi": "Kì 2 - When a reading question asks for the \"main idea\" of a paragraph, you should look for:", "lua_chon": ["the central message or topic that covers most of the sentences in the paragraph", "only a single minor detail", "the last word of the paragraph", "a guess outside the text"], "dap_an": 0, "giai": "Ý chính bao quát nội dung trọng tâm của đoạn văn chứ không chỉ là một chi tiết nhỏ."},
        {"hoi": "Kì 2 - If a word in a reading text is unfamiliar, what is a smart first step?", "lua_chon": ["Guess its meaning from the surrounding context and word parts before panicking", "Stop reading the entire passage", "Replace it with a random word", "Skip all questions"], "dap_an": 0, "giai": "Đoán nghĩa dựa vào ngữ cảnh xung quanh là kĩ năng quan trọng trong đọc hiểu tiếng Anh."},
        {"hoi": "Kì 2 - When a question asks \"Which of the following is NOT true according to the passage?\", you need to:", "lua_chon": ["find the statement that contradicts or is not supported by the text", "choose the first option immediately", "find the statement that matches the text", "ignore the passage"], "dap_an": 0, "giai": "Câu hỏi có 'NOT true' yêu cầu tìm phương án sai hoặc không đúng với nội dung bài đọc."},
        {"hoi": "Kì 2 - Why should you be careful with \"extreme words\" like \"always\", \"never\", or \"all\" in true/false/not given questions?", "lua_chon": ["Because absolute statements are often false unless clearly stated in the text", "Because they never appear in English tests", "Because they always mean the answer is A", "Because they change the verb tense"], "dap_an": 0, "giai": "Các từ mang tính tuyệt đối ('always', 'never', 'all') dễ làm câu khẳng định trở nên sai nếu bài đọc chỉ nêu mức độ tương đối."},
        {"hoi": "Kì 2 - She has lived in Hanoi ______ she graduated from university.", "lua_chon": ["for", "since", "when", "while"], "dap_an": 1, "giai": "'Since + mệnh đề quá khứ đơn' ('she graduated...') chỉ mốc thời điểm bắt đầu."},
        {"hoi": "Kì 2 - By the time we got to the cinema, the movie ______.", "lua_chon": ["starts", "started", "had started", "has started"], "dap_an": 2, "giai": "'By the time + S + V(quá khứ đơn)' -> mệnh đề còn lại dùng Quá khứ hoàn thành 'had started'."},
        {"hoi": "Kì 2 - This is the first time I ______ such a breathtaking view.", "lua_chon": ["see", "saw", "have seen", "had seen"], "dap_an": 2, "giai": "Cấu trúc 'This is the first time + S + have/has + V3/ed'."},
        {"hoi": "Kì 2 - You had better ______ an umbrella; it looks like rain.", "lua_chon": ["take", "to take", "taking", "took"], "dap_an": 0, "giai": "'Had better + V(nguyên mẫu không to)' diễn tả lời khuyên mạnh/nên làm gì."},
        {"hoi": "Kì 2 - I'd rather ______ at home and read than go out in this cold weather.", "lua_chon": ["stay", "to stay", "staying", "stayed"], "dap_an": 0, "giai": "'Would rather + V(nguyên mẫu không to)' (khi nói về bản thân ở hiện tại/tương lai)."},
        {"hoi": "Kì 2 - People ______ trees to prevent soil erosion and landslides.", "lua_chon": ["plant", "cut", "burn", "waste"], "dap_an": 0, "giai": "Trồng cây giúp chống xói mòn đất và sạt lở ('prevent soil erosion and landslides')."},
        {"hoi": "Kì 2 - Smart phones and laptops have changed the way we ______ and communicate.", "lua_chon": ["learn", "sleep", "eat", "walk"], "dap_an": 0, "giai": "Thiết bị số thay đổi cách con người học tập và giao tiếp ('learn and communicate')."},
        {"hoi": "Kì 2 - To improve your writing, you should check grammar, spelling, and ______.", "lua_chon": ["punctuation", "weather", "luggage", "furniture"], "dap_an": 0, "giai": "Khi soát bài viết cần kiểm tra ngữ pháp, chính tả và dấu câu ('punctuation')."},
        {"hoi": "Kì 2 - The teacher praised Minh for his ______ improvement in English.", "lua_chon": ["remarkable", "careless", "weak", "noisy"], "dap_an": 0, "giai": "'Remarkable improvement' nghĩa là sự tiến bộ đáng kể, nổi bật."},
        {"hoi": "Kì 2 - Renewable energy sources are ______ because they do not run out easily.", "lua_chon": ["sustainable", "harmful", "rare", "expensive"], "dap_an": 0, "giai": "'Sustainable' nghĩa là bền vững."},
        {"hoi": "Kì 2 - He couldn't attend the meeting because he was ______ with flu.", "lua_chon": ["down", "up", "off", "away"], "dap_an": 0, "giai": "Thành ngữ 'be down with (an illness/flu)' nghĩa là bị ốm/mắc bệnh."},
        {"hoi": "Kì 2 - Please ______ the volume; the baby is sleeping in the next room.", "lua_chon": ["turn down", "turn up", "look up", "put off"], "dap_an": 0, "giai": "'Turn down' nghĩa là vặn nhỏ âm lượng xuống."},
        {"hoi": "Kì 2 - We shouldn't ______ off our revision until the last week before the exam.", "lua_chon": ["put", "take", "get", "look"], "dap_an": 0, "giai": "'Put off' nghĩa là trì hoãn."},
        {"hoi": "Kì 2 - She always ______ up new words in a dictionary when she reads English articles.", "lua_chon": ["looks", "takes", "gives", "brings"], "dap_an": 0, "giai": "'Look up (a word)' nghĩa là tra cứu từ."},
        {"hoi": "Kì 2 - The city council plans to build more green parks for ______.", "lua_chon": ["residents", "passengers", "patients", "customers"], "dap_an": 0, "giai": "'Residents' là cư dân sinh sống tại thành phố."},
        {"hoi": "Kì 2 - Saving money from a young age helps build good financial ______.", "lua_chon": ["habits", "storms", " accidents", "borders"], "dap_an": 0, "giai": "'Financial habits' nghĩa là thói quen tài chính."},
        {"hoi": "Kì 2 - Although the test was challenging, most students completed it ______.", "lua_chon": ["successfully", "success", "successful", "succeed"], "dap_an": 0, "giai": "Bổ nghĩa cho động từ 'completed' dùng trạng từ 'successfully'."},
        {"hoi": "Kì 2 - Air quality in the area has improved ______ since the new regulations started.", "lua_chon": ["noticeably", "notice", "noticeable", "unnoticed"], "dap_an": 0, "giai": "Trạng từ 'noticeably' bổ nghĩa cho 'improved' (cải thiện rõ rệt)."},
        {"hoi": "Kì 2 - \"You don't need to bring a jacket; it's quite warm outside.\" - \"______\"", "lua_chon": ["Thanks for letting me know.", "Yes, I will.", "No, I haven't.", "Five o'clock."], "dap_an": 0, "giai": "Cảm ơn thông tin hữu ích -> 'Thanks for letting me know.'."},
        {"hoi": "Kì 2 - \"Sorry I'm late. The bus was stuck in traffic.\" - \"______\"", "lua_chon": ["Never mind. Let's start now.", "Yes, I am.", "Two kilometers.", "No, I don't."], "dap_an": 0, "giai": "Đáp lại lời xin lỗi đến muộn một cách nhẹ nhàng -> 'Never mind. Let's start now.'."},
        {"hoi": "Kì 2 - Which sentence correctly combines: \"The boy is very smart. He solved the puzzle quickly.\"", "lua_chon": ["The boy, who is very smart, solved the puzzle quickly.", "The boy which is very smart solved the puzzle quickly.", "The boy whom is very smart solved the puzzle quickly.", "The boy whose is very smart solved the puzzle quickly."], "dap_an": 0, "giai": "'The boy' là người và làm chủ ngữ -> dùng 'who'."},
        {"hoi": "Kì 2 - Which sentence is closest in meaning to: \"She started learning English four years ago.\"", "lua_chon": ["She has learned English for four years.", "She stopped learning English four years ago.", "She will learn English in four years.", "She doesn't know English."], "dap_an": 0, "giai": "'Started ... four years ago' (đến nay vẫn tiếp diễn) = 'has learned ... for four years'."},
        {"hoi": "Kì 2 - Which sentence is closest in meaning to: \"They will build a new bridge across the river.\"", "lua_chon": ["A new bridge will be built across the river.", "A new bridge is built across the river.", "A new bridge was built across the river.", "A new bridge has built across the river."], "dap_an": 0, "giai": "Chuyển sang bị động thì Tương lai đơn: 'will be + V3/ed' ('will be built')."},
        {"hoi": "Kì 2 - Which sentence is closest in meaning to: \"I don't have enough money to buy that laptop.\"", "lua_chon": ["I wish I had enough money to buy that laptop.", "I have enough money to buy that laptop.", "If I have money, I bought that laptop.", "I bought that laptop yesterday."], "dap_an": 0, "giai": "Diễn tả điều không có thật ở hiện tại bằng câu ước: 'I wish I had...'."},
        {"hoi": "Kì 2 - What is a good habit when doing a grammar exercise with time expressions?", "lua_chon": ["Identify time markers (since, for, ago, while, before) first to choose the right tense", "Ignore all time words in the sentence", "Guess randomly without checking subject-verb agreement", "Change the meaning of the sentence"], "dap_an": 0, "giai": "Nhận diện dấu hiệu thời gian và sự hòa hợp chủ ngữ – động từ giúp chọn đúng thì."},
        {"hoi": "Kì 2 - In English word formation, adding the prefix \"un-\" or \"im-\" to some adjectives usually creates:", "lua_chon": ["an opposite meaning (antonym)", "a plural noun", "a past participle", "a question tag"], "dap_an": 0, "giai": "Tiền tố phủ định như 'un-' (unhappy, unfair) hoặc 'im-' (impolite, impossible) tạo nghĩa trái ngược."},
        {"hoi": "Kì 2 - In English word formation, suffixes like \"-tion\", \"-ment\", and \"-ness\" often form:", "lua_chon": ["nouns", "prepositions", "conjunctions", "interjections"], "dap_an": 0, "giai": "Các hậu tố như '-tion' (pollution), '-ment' (improvement), '-ness' (happiness) thường tạo danh từ."},
        {"hoi": "Kì 2 - In English word formation, suffixes like \"-ful\", \"-less\", and \"-ous\" commonly form:", "lua_chon": ["adjectives", "verbs", "articles", "pronouns"], "dap_an": 0, "giai": "Các hậu tố như '-ful' (helpful), '-less' (careless), '-ous' (famous) thường tạo tính từ."},
        {"hoi": "Kì 2 - When completing a gap-fill sentence with a word from a given root (e.g., BEAUTY -> ______), what should you check?", "lua_chon": ["The part of speech needed in the blank (noun, adjective, adverb, verb) and context", "Only the number of letters", "The color of the ink", "Nothing before the blank"], "dap_an": 0, "giai": "Xác định đúng từ loại cần điền (danh/tính/trạng/động từ) và sắc thái nghĩa là bước cốt lõi của dạng từ loại."},
        {"hoi": "Kì 2 - If a blank comes right after a possessive adjective (my, his, their) and before a verb, what part of speech is usually needed?", "lua_chon": ["A noun or noun phrase", "A preposition", "A question mark", "An exclamation"], "dap_an": 0, "giai": "Sau tính từ sở hữu thường là danh từ (hoặc cụm danh từ)."},
        {"hoi": "Kì 2 - If a blank comes between \"be\" (is/are/was/were) and a main verb, or modifies a verb/adjective, what is often used?", "lua_chon": ["An adverb (often ending in -ly)", "A period", "A conjunction like 'but'", "A numeral"], "dap_an": 0, "giai": "Trạng từ thường bổ nghĩa cho động từ, tính từ hoặc đứng giữa trợ động từ/động từ tobe và động từ chính."},
        {"hoi": "Kì 2 - In sentence transformation, what does \"keep the meaning unchanged\" require?", "lua_chon": ["The rewritten sentence conveys the same core message using different grammar or vocabulary", "You change the facts of the original sentence", "You delete half of the information", "You write a completely new story"], "dap_an": 0, "giai": "Viết lại câu giữ nguyên nghĩa đòi hỏi diễn đạt đúng nội dung gốc bằng cấu trúc hoặc từ tương đương."},
        {"hoi": "Kì 2 - When practicing English for the Grade 10 entrance exam, reviewing vocabulary by topic (environment, technology, school life, culture...) helps you:", "lua_chon": ["remember related words and collocations together more effectively", "forget grammar rules", "avoid reading passages", "write shorter answers"], "dap_an": 0, "giai": "Học từ vựng theo chủ đề và cụm từ đi kèm (collocations) giúp nhớ lâu và áp dụng linh hoạt cho cả đọc hiểu lẫn viết."},
        {"hoi": "Kì 2 - What is a collocation in English?", "lua_chon": ["A natural combination of words that frequently go together (e.g., make a decision, pay attention)", "A spelling mistake", "A punctuation mark", "A silent letter"], "dap_an": 0, "giai": "'Collocation' là sự kết hợp từ tự nhiên, quen thuộc trong tiếng Anh (như 'make a decision', 'take notes')."},
        {"hoi": "Kì 2 - Which pair is a natural English collocation?", "lua_chon": ["make a mistake", "do a mistake", "make homework", "do a decision"], "dap_an": 0, "giai": "Trong tiếng Anh chuẩn dùng 'make a mistake' và 'do homework' / 'make a decision'."},
        {"hoi": "Kì 2 - Which pair is a natural English collocation?", "lua_chon": ["do homework", "make a shower", "do a photo", "make progress is wrong -> make progress"], "dap_an": 0, "giai": "'Do homework' và 'make progress' là các cụm từ cố định chuẩn xác."},
        {"hoi": "Kì 2 - When doing a cloze test (filling blanks in a short paragraph), reading the whole paragraph once first helps you:", "lua_chon": ["understand the general context and logical flow before choosing answers", "skip reading sentences around the blank", "ignore singular and plural forms", "finish in five seconds without thinking"], "dap_an": 0, "giai": "Đọc lướt toàn đoạn trước giúp nắm ngữ cảnh chung và mối liên kết ý giữa các câu."},
        {"hoi": "Kì 2 - After filling in all blanks of a cloze test or reading exercise, what should you do?", "lua_chon": ["Re-read the completed text to check grammar, meaning, and naturalness", "Erase your answers", "Ignore the remaining time", "Change every answer randomly"], "dap_an": 0, "giai": "Đọc lại toàn bộ đoạn sau khi điền giúp kiểm tra sự ăn khớp về ngữ pháp và ý nghĩa."},
        {"hoi": "Kì 2 - In English tests, what is the best way to handle tricky distractors in multiple-choice questions?", "lua_chon": ["Eliminate clearly wrong choices first and compare the remaining ones carefully", "Pick the longest option every time", "Pick the shortest option every time", "Never re-read the question"], "dap_an": 0, "giai": "Phương pháp loại trừ đáp án sai rõ ràng giúp tăng độ chính xác và tiết kiệm thời gian."},
        {"hoi": "Kì 2 - Consistent daily practice—even 20 to 30 minutes on grammar, vocabulary, and listening/reading—helps you:", "lua_chon": ["build steady progress and confidence for the Grade 10 entrance exam", "need no review at all", "forget previous lessons", "only study at the last minute"], "dap_an": 0, "giai": "Duy trì luyện tập đều đặn mỗi ngày giúp tích lũy kiến thức bền vững và giữ sự tự tin trước kì thi."}

    ]},
}

# ==============================================================
# 3. LUYỆN NGHE TIẾNG ANH (máy tính đọc bằng giọng tiếng Anh)
# ==============================================================
BAI_NGHE = [
    {"tieu_de": "A morning run in the park", "muc_do": "Dễ",
     "doan": "Every morning at six, Nam runs around the park near his house for thirty minutes. "
             "He listens to soft music while jogging and drinks a glass of warm water afterward. "
             "Running helps him stay energetic before going to school.",
     "cau": [
        {"hoi": "What time does Nam start running?", "lua_chon": ["5:00 am", "6:00 am", "7:00 am", "6:30 am"], "dap_an": 1},
        {"hoi": "How long does Nam run?", "lua_chon": ["15 minutes", "20 minutes", "30 minutes", "45 minutes"], "dap_an": 2},
        {"hoi": "What does Nam drink after running?", "lua_chon": ["Cold soda", "Warm water", "Iced coffee", "Orange juice"], "dap_an": 1},
     ]},
    {"tieu_de": "Cooking dinner with mom", "muc_do": "Dễ",
     "doan": "On Friday evening, Linh helps her mother cook dinner for the family. "
             "She washes the vegetables and sets the plates on the table. "
             "Tonight they are making fried rice, soup, and steamed fish.",
     "cau": [
        {"hoi": "When does Linh help her mother cook?", "lua_chon": ["Monday morning", "Friday evening", "Sunday noon", "Wednesday afternoon"], "dap_an": 1},
        {"hoi": "What does Linh do first?", "lua_chon": ["Washes the vegetables", "Cooks the fish", "Mops the floor", "Goes to the market"], "dap_an": 0},
        {"hoi": "Which dish is NOT mentioned for tonight?", "lua_chon": ["Fried rice", "Soup", "Steamed fish", "Roast chicken"], "dap_an": 3},
     ]},
    {"tieu_de": "Joining the English club", "muc_do": "Dễ",
     "doan": "The school English club meets every Wednesday afternoon in Room 204. "
             "Members play word games, watch short videos, and practice speaking in pairs. "
             "Anyone who wants to feel more confident speaking English is welcome.",
     "cau": [
        {"hoi": "When does the English club meet?", "lua_chon": ["Every Monday", "Every Wednesday", "Every Friday", "Every Saturday"], "dap_an": 1},
        {"hoi": "Where does the club meet?", "lua_chon": ["In the gym", "In Room 204", "In the library", "In the lab"], "dap_an": 1},
        {"hoi": "How do members practice speaking?", "lua_chon": ["In pairs", "Alone in silence", "By writing essays", "By singing"], "dap_an": 0},
     ]},
    {"tieu_de": "Preparing for a math test", "muc_do": "Dễ",
     "doan": "Kien has a math test on Thursday morning, so he reviews his notes every afternoon. "
             "He solves practice problems and asks his teacher when a question is difficult. "
             "He also packs his ruler, compass, and pens the night before.",
     "cau": [
        {"hoi": "When is Kien's math test?", "lua_chon": ["Tuesday", "Wednesday", "Thursday morning", "Friday afternoon"], "dap_an": 2},
        {"hoi": "What does Kien do when he meets a hard question?", "lua_chon": ["Skips it", "Asks his teacher", "Gives up", "Sleeps"], "dap_an": 1},
        {"hoi": "When does Kien pack his school bag?", "lua_chon": ["The night before", "On the bus", "During lunch", "Next week"], "dap_an": 0},
     ]},
    {"tieu_de": "A rainy afternoon at home", "muc_do": "Dễ",
     "doan": "It started raining heavily at two o'clock this afternoon, so Mai stayed indoors. "
             "She read a comic book, listened to the rain, and made hot tea for her father. "
             "By five o'clock, the rain stopped and the sky looked clear.",
     "cau": [
        {"hoi": "What time did the rain start?", "lua_chon": ["1:00 pm", "2:00 pm", "3:00 pm", "5:00 pm"], "dap_an": 1},
        {"hoi": "What did Mai make for her father?", "lua_chon": ["Hot tea", "Cold milk", "Lemonade", "Ice cream"], "dap_an": 0},
        {"hoi": "What happened at five o'clock?", "lua_chon": ["It snowed", "The rain stopped", "It got darker", "The wind blew hard"], "dap_an": 1},
     ]},
    {"tieu_de": "Visiting the science museum", "muc_do": "Dễ",
     "doan": "Last Sunday, Huy visited the city science museum with his cousin. "
             "They tried simple physics experiments and saw models of planets in the solar system. "
             "Huy bought a small notebook at the gift shop before going home.",
     "cau": [
        {"hoi": "Who did Huy visit the museum with?", "lua_chon": ["His cousin", "His coach", "His neighbor", "His boss"], "dap_an": 0},
        {"hoi": "What models did they see?", "lua_chon": ["Dinosaurs", "Planets in the solar system", "Ancient ships", "Trains"], "dap_an": 1},
        {"hoi": "What did Huy buy at the gift shop?", "lua_chon": ["A hat", "A small notebook", "A toy car", "A camera"], "dap_an": 1},
     ]},
    {"tieu_de": "Taking care of a pet dog", "muc_do": "Dễ",
     "doan": "Tuan has a brown puppy named Milo that is one year old. "
             "Tuan feeds Milo twice a day and takes him for a walk every evening. "
             "He also gives Milo a bath once a week to keep him clean and healthy.",
     "cau": [
        {"hoi": "How old is Milo?", "lua_chon": ["Six months", "One year", "Two years", "Five years"], "dap_an": 1},
        {"hoi": "How often does Tuan feed Milo?", "lua_chon": ["Once a day", "Twice a day", "Three times a day", "Once a week"], "dap_an": 1},
        {"hoi": "How often does Tuan give Milo a bath?", "lua_chon": ["Every day", "Once a week", "Once a month", "Never"], "dap_an": 1},
     ]},
    {"tieu_de": "Shopping at the local market", "muc_do": "Dễ",
     "doan": "Early on Saturday morning, Mrs. Lan goes to the local market to buy fresh food. "
             "She picks ripe bananas, green vegetables, and fresh fish from familiar sellers. "
             "She brings a cloth basket so she does not need plastic bags.",
     "cau": [
        {"hoi": "When does Mrs. Lan usually go to the market?", "lua_chon": ["Early Saturday morning", "Sunday night", "Monday noon", "Friday evening"], "dap_an": 0},
        {"hoi": "What fruit does she pick?", "lua_chon": ["Apples", "Ripe bananas", "Oranges", "Grapes"], "dap_an": 1},
        {"hoi": "Why does she bring a cloth basket?", "lua_chon": ["To carry books", "To avoid plastic bags", "To hold water", "To sit on"], "dap_an": 1},
     ]},
    {"tieu_de": "Playing badminton after school", "muc_do": "Dễ",
     "doan": "Every Tuesday and Friday, Phong and his friends play badminton in the school yard. "
             "They start at four thirty and play for about an hour. "
             "Phong says sport helps him relax after long hours of studying.",
     "cau": [
        {"hoi": "Which days does Phong play badminton?", "lua_chon": ["Monday and Wednesday", "Tuesday and Friday", "Thursday and Saturday", "Only Sunday"], "dap_an": 1},
        {"hoi": "What time do they start?", "lua_chon": ["3:30 pm", "4:00 pm", "4:30 pm", "5:30 pm"], "dap_an": 2},
        {"hoi": "How does Phong feel about playing sports?", "lua_chon": ["It makes him tired", "It helps him relax", "It is boring", "It wastes time"], "dap_an": 1},
     ]},
    {"tieu_de": "Getting ready for school", "muc_do": "Dễ",
     "doan": "Ngoc wakes up at six fifteen on school days and makes her bed right away. "
             "After brushing her teeth and putting on her uniform, she eats breakfast with her family. "
             "She leaves home at seven o'clock so she is never late.",
     "cau": [
        {"hoi": "What time does Ngoc wake up on school days?", "lua_chon": ["6:00 am", "6:15 am", "6:45 am", "7:00 am"], "dap_an": 1},
        {"hoi": "What does she do right after waking up?", "lua_chon": ["Watches TV", "Makes her bed", "Goes back to sleep", "Rides her bike"], "dap_an": 1},
        {"hoi": "Why does she leave home at seven o'clock?", "lua_chon": ["To buy lunch", "To avoid being late", "To meet friends", "To walk her dog"], "dap_an": 1},
     ]},
    {"tieu_de": "Learning to ride a bicycle", "muc_do": "Dễ",
     "doan": "When An first learned to ride a bicycle, he was afraid of falling down. "
             "His father held the back of the seat and encouraged him in the empty schoolyard. "
             "After three days of practice, An could ride on his own.",
     "cau": [
        {"hoi": "What was An afraid of at first?", "lua_chon": ["Dogs", "Falling down", "Loud noises", "Darkness"], "dap_an": 1},
        {"hoi": "Where did they practice?", "lua_chon": ["On a busy highway", "In an empty schoolyard", "Inside a mall", "On a beach"], "dap_an": 1},
        {"hoi": "How long did it take An to ride on his own?", "lua_chon": ["One hour", "Three days", "Two weeks", "One month"], "dap_an": 1},
     ]},
    {"tieu_de": "A birthday surprise party", "muc_do": "Dễ",
     "doan": "Yesterday was Bao's fifteenth birthday, and his friends planned a surprise party at his house. "
             "They decorated the room with balloons and brought a chocolate cake. "
             "Bao felt very happy and thanked everyone for coming.",
     "cau": [
        {"hoi": "How old did Bao turn yesterday?", "lua_chon": ["13", "14", "15", "16"], "dap_an": 2},
        {"hoi": "What kind of cake did his friends bring?", "lua_chon": ["Strawberry cake", "Chocolate cake", "Coconut cake", "Mango cake"], "dap_an": 1},
        {"hoi": "How did Bao feel?", "lua_chon": ["Angry", "Very happy", "Sleepy", "Bored"], "dap_an": 1},
     ]},
    {"tieu_de": "Celebrating Tet at home", "muc_do": "Trung bình",
     "doan": "Before Tet, families clean their houses and buy peach blossoms or kumquat trees to decorate. "
             "On the first day of the Lunar New Year, children wear new clothes and wish grandparents good health. "
             "In return, elders often give children lucky money in red envelopes.",
     "cau": [
        {"hoi": "What do families often buy to decorate before Tet?", "lua_chon": ["Pine trees", "Peach blossoms or kumquat trees", "Roses", "Cactuses"], "dap_an": 1},
        {"hoi": "What do children wish their grandparents on the first day?", "lua_chon": ["Good luck in exams", "Good health", "A safe trip", "Success in business"], "dap_an": 1},
        {"hoi": "What are lucky money envelopes usually colored?", "lua_chon": ["Blue", "Yellow", "Red", "Green"], "dap_an": 2},
     ]},
    {"tieu_de": "Benefits of reading books", "muc_do": "Trung bình",
     "doan": "Reading books regularly helps students expand their vocabulary and understand different cultures. "
             "Unlike watching fast videos, reading requires focus and builds stronger imagination. "
             "Even twenty minutes of reading before sleep can calm the mind.",
     "cau": [
        {"hoi": "What is one benefit of reading books mentioned?", "lua_chon": ["Expanding vocabulary", "Running faster", "Sleeping all day", "Using less paper"], "dap_an": 0},
        {"hoi": "What does reading build that fast videos do less of?", "lua_chon": ["Stronger imagination", "Louder voices", "Brighter screens", "Faster typing"], "dap_an": 0},
        {"hoi": "How much time before sleep is mentioned?", "lua_chon": ["Five minutes", "Twenty minutes", "Two hours", "One hour"], "dap_an": 1},
     ]},
    {"tieu_de": "A school field trip to a craft village", "muc_do": "Trung bình",
     "doan": "Last month, Grade 9 students went on a field trip to a traditional pottery village. "
             "An experienced artisan showed them how to shape clay on a spinning wheel. "
             "Each student made a small cup to bring home as a souvenir.",
     "cau": [
        {"hoi": "What kind of village did the students visit?", "lua_chon": ["A fishing village", "A pottery village", "A silk village", "A tea village"], "dap_an": 1},
        {"hoi": "What did the artisan show them how to shape?", "lua_chon": ["Wood", "Clay", "Glass", "Metal"], "dap_an": 1},
        {"hoi": "What did each student make to take home?", "lua_chon": ["A hat", "A small cup", "A picture", "A basket"], "dap_an": 1},
     ]},
    {"tieu_de": "Online learning versus classroom learning", "muc_do": "Trung bình",
     "doan": "Online classes save travel time and allow students to review recorded lessons easily. "
             "However, studying in a real classroom makes it easier to discuss ideas with friends and teachers. "
             "Many students find that combining both ways works best.",
     "cau": [
        {"hoi": "What is an advantage of online classes mentioned?", "lua_chon": ["Free lunch", "Saving travel time", "No homework", "Longer holidays"], "dap_an": 1},
        {"hoi": "What is easier in a real classroom?", "lua_chon": ["Wearing pajamas", "Discussing ideas with friends and teachers", "Skipping lessons", "Using no books"], "dap_an": 1},
        {"hoi": "What do many students think works best?", "lua_chon": ["Only online learning", "Only classroom learning", "Combining both ways", "Not studying"], "dap_an": 2},
     ]},
    {"tieu_de": "Saving electricity at home", "muc_do": "Trung bình",
     "doan": "Using too much electricity increases monthly bills and puts pressure on power plants. "
             "We can save energy by turning off lights and fans when leaving a room. "
             "Setting air conditioners to twenty-six degrees Celsius is also a smart habit.",
     "cau": [
        {"hoi": "What happens when we use too much electricity?", "lua_chon": ["Bills get lower", "Monthly bills increase", "Air gets cleaner", "Rooms get cooler"], "dap_an": 1},
        {"hoi": "What should we do when leaving a room?", "lua_chon": ["Turn on all TVs", "Turn off lights and fans", "Open the fridge", "Close the windows only"], "dap_an": 1},
        {"hoi": "What air conditioner temperature is suggested?", "lua_chon": ["18°C", "20°C", "26°C", "30°C"], "dap_an": 2},
     ]},
    {"tieu_de": "Choosing a part-time summer job", "muc_do": "Trung bình",
     "doan": "During summer vacation, some teenagers take part-time jobs to earn pocket money and gain experience. "
             "Working at a bookstore or cafe teaches communication skills and responsibility. "
             "Experts advise teens to choose safe hours and balance work with rest.",
     "cau": [
        {"hoi": "Why do some teenagers take part-time summer jobs?", "lua_chon": ["To earn pocket money and gain experience", "To skip school", "To buy a house", "To travel abroad"], "dap_an": 0},
        {"hoi": "Which skill can working at a cafe teach?", "lua_chon": ["Surgery", "Communication skills", "Architecture", "Pilot skills"], "dap_an": 1},
        {"hoi": "What do experts advise teenagers to do?", "lua_chon": ["Work all night", "Choose safe hours and balance rest", "Quit studying", "Spend all money at once"], "dap_an": 1},
     ]},
    {"tieu_de": "Healthy eating for teenagers", "muc_do": "Trung bình",
     "doan": "Growing teenagers need balanced meals with protein, vitamins, and whole grains. "
             "Drinking enough water and eating fresh fruit help keep energy steady during the day. "
             "Too much fast food and sugary drinks can make you feel tired and gain weight.",
     "cau": [
        {"hoi": "What do teenagers need for balanced meals?", "lua_chon": ["Only candy", "Protein, vitamins, and whole grains", "Only fried food", "Only soda"], "dap_an": 1},
        {"hoi": "What helps keep energy steady during the day?", "lua_chon": ["Drinking enough water and eating fruit", "Skipping breakfast", "Drinking energy drinks", "Eating chips only"], "dap_an": 0},
        {"hoi": "What can too much fast food cause?", "lua_chon": ["Feeling tired and gaining weight", "Better eyesight", "Stronger teeth", "Faster height growth"], "dap_an": 0},
     ]},
    {"tieu_de": "A visit to Hoi An ancient town", "muc_do": "Trung bình",
     "doan": "Hoi An is famous for its yellow walls, wooden houses, and colorful lanterns at night. "
             "Visitors enjoy walking along the Hoai River and tasting local dishes like cao lau. "
             "Because the old quarter is quiet and car-free at certain hours, walking is pleasant.",
     "cau": [
        {"hoi": "What is Hoi An famous for at night?", "lua_chon": ["Snow", "Colorful lanterns", "Skyscrapers", "Subways"], "dap_an": 1},
        {"hoi": "Which local dish is mentioned?", "lua_chon": ["Pho", "Cao lau", "Pizza", "Sushi"], "dap_an": 1},
        {"hoi": "Why is walking in the old quarter pleasant?", "lua_chon": ["It is noisy", "It is quiet and car-free at certain hours", "It has no trees", "It is always hot"], "dap_an": 1},
     ]},
    {"tieu_de": "Volunteering at a local shelter", "muc_do": "Trung bình",
     "doan": "Every month, a group of students volunteers at a shelter for elderly people. "
             "They help clean the garden, read newspapers aloud, and chat with the residents. "
             "The students say helping others brings them joy and gratitude.",
     "cau": [
        {"hoi": "How often do the students volunteer at the shelter?", "lua_chon": ["Every day", "Every month", "Once a year", "Never"], "dap_an": 1},
        {"hoi": "What do the students do with the residents?", "lua_chon": ["Read newspapers and chat", "Play video games", "Build houses", "Sell tickets"], "dap_an": 0},
        {"hoi": "How does volunteering make the students feel?", "lua_chon": ["Joy and gratitude", "Bored and angry", "Lonely", "Afraid"], "dap_an": 0},
     ]},
    {"tieu_de": "Managing exam stress", "muc_do": "Trung bình",
     "doan": "Feeling nervous before big exams is normal, but too much stress can hurt your memory. "
             "Taking deep breaths, stretching for five minutes, and talking to parents can help. "
             "Studying a little bit each day is much better than staying up all night.",
     "cau": [
        {"hoi": "What can too much stress hurt?", "lua_chon": ["Your memory", "Your shoes", "Your bicycle", "Your notebook"], "dap_an": 0},
        {"hoi": "Which activity is suggested to calm down?", "lua_chon": ["Taking deep breaths", "Drinking five coffees", "Yelling", "Skipping meals"], "dap_an": 0},
        {"hoi": "What is better than staying up all night?", "lua_chon": ["Studying a little bit each day", "Not sleeping for three days", "Watching TV till 3 am", "Forgetting the test"], "dap_an": 0},
     ]},
    {"tieu_de": "How a school garden works", "muc_do": "Trung bình",
     "doan": "Behind the science building, students grow herbs, lettuce, and tomatoes in raised beds. "
             "They water the plants in the morning and use compost made from fallen leaves. "
             "The harvested vegetables are shared with the school kitchen.",
     "cau": [
        {"hoi": "Where is the school garden located?", "lua_chon": ["Behind the science building", "On the roof", "Inside the library", "Near the bus stop"], "dap_an": 0},
        {"hoi": "What do students use as compost?", "lua_chon": ["Fallen leaves", "Plastic bottles", "Sand", "Paint"], "dap_an": 0},
        {"hoi": "Where do the harvested vegetables go?", "lua_chon": ["To the school kitchen", "To a supermarket", "To a factory", "Into the trash"], "dap_an": 0},
     ]},
    {"tieu_de": "Safety rules for riding e-bikes", "muc_do": "Trung bình",
     "doan": "Electric bicycles are convenient for students, yet accidents happen when riders are careless. "
             "Riders must always wear a properly fastened helmet and obey traffic lights. "
             "Using a phone while riding is dangerous and should be avoided.",
     "cau": [
        {"hoi": "What must riders always wear?", "lua_chon": ["A properly fastened helmet", "Sunglasses", "A heavy coat", "Gloves only"], "dap_an": 0},
        {"hoi": "What should riders avoid while riding?", "lua_chon": ["Looking ahead", "Using a phone", "Slowing at crossings", "Checking mirrors"], "dap_an": 1},
        {"hoi": "Why do accidents happen on e-bikes?", "lua_chon": ["When riders are careless", "When bikes are new", "When roads are wide", "When weather is sunny"], "dap_an": 0},
     ]},
    {"tieu_de": "The history of paper and books", "muc_do": "Khó",
     "doan": "Before paper was invented in ancient China, people wrote on bamboo strips, silk, or clay tablets. "
             "The invention of paper made writing much lighter and easier to store. "
             "Later, printing presses allowed books to be copied quickly and shared with more people.",
     "cau": [
        {"hoi": "What did people write on before paper was invented?", "lua_chon": ["Plastic cards", "Bamboo strips, silk, or clay tablets", "Glass screens", "Aluminum foil"], "dap_an": 1},
        {"hoi": "How did paper improve on earlier materials?", "lua_chon": ["It was heavier", "It was lighter and easier to store", "It could not hold ink", "It lasted forever in water"], "dap_an": 1},
        {"hoi": "What did printing presses help do?", "lua_chon": ["Copy books quickly for more people", "Replace all libraries", "Stop people from reading", "Make books invisible"], "dap_an": 0},
     ]},
    {"tieu_de": "Renewable energy sources", "muc_do": "Khó",
     "doan": "Unlike coal and oil, solar and wind energy do not run out and produce far less pollution. "
             "Solar panels convert sunlight into electricity, while wind turbines use air movement to generate power. "
             "However, weather changes can affect how steadily they produce energy.",
     "cau": [
        {"hoi": "Which energy sources are mentioned as renewable?", "lua_chon": ["Coal and oil", "Solar and wind energy", "Natural gas and diesel", "Wood and charcoal"], "dap_an": 1},
        {"hoi": "What do solar panels convert into electricity?", "lua_chon": ["Rainwater", "Sunlight", "Soil", "Sound"], "dap_an": 1},
        {"hoi": "What is one limitation mentioned?", "lua_chon": ["They are too heavy", "Weather changes can affect steady output", "They never work during the day", "They produce toxic smoke"], "dap_an": 1},
     ]},
    {"tieu_de": "Digital footprints and privacy", "muc_do": "Khó",
     "doan": "Every photo, comment, or search you make online leaves a digital footprint that can last for years. "
             "Sharing personal details like your home address or school schedule can put you at risk. "
             "Think carefully before posting and check privacy settings on your accounts.",
     "cau": [
        {"hoi": "What is a digital footprint?", "lua_chon": ["A mark left on a beach", "The record of your online activity", "A computer virus", "A new type of shoe"], "dap_an": 1},
        {"hoi": "Which detail is risky to share publicly?", "lua_chon": ["Your favorite color", "Your home address or school schedule", "A book title", "A weather report"], "dap_an": 1},
        {"hoi": "What is recommended before posting online?", "lua_chon": ["Think carefully and check privacy settings", "Share your password", "Post everything quickly", "Ignore safety rules"], "dap_an": 0},
     ]},
    {"tieu_de": "Preserving traditional crafts", "muc_do": "Khó",
     "doan": "Many traditional crafts face challenges as cheaper factory-made goods become common. "
             "To keep these skills alive, artisans are combining classic designs with modern practical uses. "
             "Tourism and workshops also help young people appreciate handmade products.",
     "cau": [
        {"hoi": "What challenge do many traditional crafts face?", "lua_chon": ["Lack of customers in winter", "Competition from cheaper factory goods", "Too many artisans", "No raw materials"], "dap_an": 1},
        {"hoi": "How are artisans keeping skills alive?", "lua_chon": ["By stopping production", "By combining classic designs with modern uses", "By hiding their work", "By raising prices ten times"], "dap_an": 1},
        {"hoi": "What helps young people appreciate handmade items?", "lua_chon": ["Tourism and workshops", "Television commercials only", "Closing museums", "Ignoring history"], "dap_an": 0},
     ]},
    {"tieu_de": "Why sleep matters for learning", "muc_do": "Khó",
     "doan": "During deep sleep, the brain organizes new information learned during the day and strengthens memory. "
             "Students who sleep too little often find it hard to concentrate and solve problems. "
             "Keeping a regular sleep schedule helps improve both mood and test performance.",
     "cau": [
        {"hoi": "What does the brain do during sleep according to the passage?", "lua_chon": ["Deletes all memories", "Organizes new information and strengthens memory", "Stops working completely", "Creates new languages"], "dap_an": 1},
        {"hoi": "What happens when students sleep too little?", "lua_chon": ["Concentration and problem-solving get harder", "They grow taller instantly", "They never feel tired", "They finish tests faster"], "dap_an": 0},
        {"hoi": "What does a regular sleep schedule improve?", "lua_chon": ["Both mood and test performance", "Only running speed", "Only drawing skills", "Nothing at all"], "dap_an": 0},
     ]},
    {"tieu_de": "Urban green spaces and health", "muc_do": "Khó",
     "doan": "Parks and tree-lined streets cool down hot city air during summer months. "
             "They also give residents places to exercise, meet neighbors, and recover from mental fatigue. "
             "City planners are trying to protect existing green areas as neighborhoods grow.",
     "cau": [
        {"hoi": "How do parks and trees affect city air in summer?", "lua_chon": ["They cool it down", "They make it drier", "They make it louder", "They block all wind"], "dap_an": 0},
        {"hoi": "What can residents do in green spaces?", "lua_chon": ["Exercise and recover from mental fatigue", "Drive trucks", "Build factories", "Mine coal"], "dap_an": 0},
        {"hoi": "What are city planners trying to do?", "lua_chon": ["Cut down all trees", "Protect existing green areas", "Close every park", "Remove sidewalks"], "dap_an": 1},
     ]},
    {"tieu_de": "Water conservation in agriculture", "muc_do": "Khó",
     "doan": "Farming uses a large share of fresh water, especially in regions with dry seasons. "
             "Drip irrigation delivers water directly to plant roots, reducing waste from evaporation. "
             "Choosing drought-tolerant crops also helps farmers protect harvests when rainfall is low.",
     "cau": [
        {"hoi": "Why is water conservation crucial in dry farming regions?", "lua_chon": ["Farming uses much fresh water", "Rain never falls anywhere", "Plants do not need water", "Rivers are too full"], "dap_an": 0},
        {"hoi": "How does drip irrigation save water?", "lua_chon": ["It sprays water into the air", "It delivers water directly to plant roots", "It floods the whole field", "It boils the water"], "dap_an": 1},
        {"hoi": "What helps farmers when rainfall is low?", "lua_chon": ["Drought-tolerant crops", "Planting only in deserts", "Stopping all irrigation", "Removing soil"], "dap_an": 0},
     ]},
    {"tieu_de": "Effective teamwork in group projects", "muc_do": "Khó",
     "doan": "Successful group projects depend on clear roles, honest communication, and respect for deadlines. "
             "When members listen actively instead of interrupting, groups solve problems faster. "
             "Reviewing progress together early prevents last-minute rushing before a presentation.",
     "cau": [
        {"hoi": "What do successful group projects depend on?", "lua_chon": ["Clear roles and honest communication", "One person doing everything", "Working in secret", "Ignoring deadlines"], "dap_an": 0},
        {"hoi": "What happens when members listen actively?", "lua_chon": ["Groups solve problems faster", "Arguments increase", "Work stops", "Notes disappear"], "dap_an": 0},
        {"hoi": "How can teams avoid last-minute rushing?", "lua_chon": ["By reviewing progress together early", "By starting the night before", "By skipping practice", "By changing topics daily"], "dap_an": 0},
     ]},
    {"tieu_de": "Changes in family communication", "muc_do": "Khó",
     "doan": "Messaging apps make it easy to stay in touch with relatives who live far away. "
             "However, quick text messages can sometimes be misunderstood if tone is unclear. "
             "Many families still set aside dinner time to talk face to face without phones.",
     "cau": [
        {"hoi": "How do messaging apps help families?", "lua_chon": ["They keep relatives far away in touch", "They replace all meals", "They make travel free", "They stop phone calls"], "dap_an": 0},
        {"hoi": "Why can text messages sometimes be misunderstood?", "lua_chon": ["Tone can be unclear", "Texts are too long", "Phones have no screens", "Words disappear"], "dap_an": 0},
        {"hoi": "How do many families talk face to face?", "lua_chon": ["During dinner time without phones", "While driving fast", "In noisy cinemas", "Only on holidays"], "dap_an": 0},
     ]},
    {"tieu_de": "Career choices in a changing world", "muc_do": "Khó",
     "doan": "New technologies are changing many jobs, while skills like critical thinking and adaptability remain essential. "
             "Students do not need to decide their entire life today, but exploring interests is helpful. "
             "Learning how to learn new tools will stay valuable throughout adulthood.",
     "cau": [
        {"hoi": "Which skills remain essential as jobs change?", "lua_chon": ["Critical thinking and adaptability", "Typing speed only", "Memorizing phone numbers", "Avoiding new ideas"], "dap_an": 0},
        {"hoi": "What is helpful for students right now?", "lua_chon": ["Exploring their interests", "Retiring early", "Ignoring school subjects", "Choosing one job forever at age 10"], "dap_an": 0},
        {"hoi": "What skill stays valuable in adulthood?", "lua_chon": ["Learning how to learn new tools", "Never reading again", "Working without breaks", "Refusing teamwork"], "dap_an": 0},
     ]},
    {"tieu_de": "The role of libraries in the digital age", "muc_do": "Khó",
     "doan": "Even though information is available online, modern libraries remain valuable community spaces. "
             "They offer quiet study areas, reliable reference books, and free digital resources. "
             "Librarians can also guide students in finding trustworthy sources for research.",
     "cau": [
        {"hoi": "Why are libraries still valuable today?", "lua_chon": ["They offer quiet study spaces and reliable resources", "They have no books left", "They ban computers", "They are open only 1 hour"], "dap_an": 0},
        {"hoi": "How can librarians help students?", "lua_chon": ["By guiding them to trustworthy sources", "By taking exams for them", "By writing their essays", "By selling snacks"], "dap_an": 0},
        {"hoi": "What do modern libraries provide besides printed books?", "lua_chon": ["Free digital resources", "Movie theaters", "Swimming pools", "Parking garages"], "dap_an": 0},
     ]},
    {"tieu_de": "Protecting coral reefs", "muc_do": "Khó",
     "doan": "Coral reefs support thousands of marine species and help protect coastlines from strong waves. "
             "Warming ocean water and pollution threaten these fragile ecosystems around the world. "
             "Reducing carbon emissions and avoiding anchor damage help reefs recover.",
     "cau": [
        {"hoi": "How do coral reefs help coastlines?", "lua_chon": ["By protecting them from strong waves", "By heating the sand", "By stopping tides", "By creating deserts"], "dap_an": 0},
        {"hoi": "What threatens coral reefs?", "lua_chon": ["Warming ocean water and pollution", "Cold breezes", "Small fish", "Clean currents"], "dap_an": 0},
        {"hoi": "Which action helps protect coral reefs?", "lua_chon": ["Reducing carbon emissions", "Dumping trash", "Dropping heavy anchors on coral", "Polluting rivers"], "dap_an": 0},
     ]},
    {"tieu_de": "Preparing a short presentation", "muc_do": "Trung bình",
     "doan": "A good school presentation starts with a clear main idea and two or three supporting points. "
             "Speakers should use simple slides with short keywords instead of reading long paragraphs. "
             "Practicing out loud once or twice helps you speak smoothly and check your time.",
     "cau": [
        {"hoi": "What should a good presentation start with?", "lua_chon": ["A clear main idea", "A long apology", "Random jokes only", "Closing the slides"], "dap_an": 0},
        {"hoi": "What is better on slides than long paragraphs?", "lua_chon": ["Short keywords", "Tiny unreadable text", "Blank pages only", "Full essays"], "dap_an": 0},
        {"hoi": "Why should you practice out loud beforehand?", "lua_chon": ["To speak smoothly and check timing", "To lose your voice", "To memorize nothing", "To skip the audience"], "dap_an": 0},
     ]},
    {"tieu_de": "Cycling to school safely", "muc_do": "Dễ",
     "doan": "Minh rides his bicycle to school every morning and checks his brakes before leaving. "
             "He rides in the bike lane, signals before turning, and wears bright colors on cloudy days. "
             "Following traffic rules keeps him safe on busy streets.",
     "cau": [
        {"hoi": "What does Minh check before leaving home?", "lua_chon": ["His brakes", "His television", "His passport", "His umbrella"], "dap_an": 0},
        {"hoi": "What does he do before turning?", "lua_chon": ["Signals", "Closes his eyes", "Stops in the middle", "Rings a bell nonstop"], "dap_an": 0},
        {"hoi": "What does he wear on cloudy days?", "lua_chon": ["Bright colors", "Dark sunglasses", "Heavy boots", "A party hat"], "dap_an": 0},
     ]},
    {"tieu_de": "A weekend trip to the mountains", "muc_do": "Trung bình",
     "doan": "Last weekend, Thu and her family drove to a cool mountain town for two days. "
             "They walked through pine forests in the morning and enjoyed grilled corn by the night market. "
             "Thu brought a warm jacket because evenings in the mountains were chilly.",
     "cau": [
        {"hoi": "How long was Thu's mountain trip?", "lua_chon": ["One day", "Two days", "Five days", "Two weeks"], "dap_an": 1},
        {"hoi": "What did they eat at the night market?", "lua_chon": ["Grilled corn", "Fried noodles", "Ice cream cake", "Sushi rolls"], "dap_an": 0},
        {"hoi": "Why did Thu need a warm jacket?", "lua_chon": ["Mountain evenings were chilly", "It was midsummer noon", "She went swimming", "Her shirt was wet"], "dap_an": 0},
     ]},
    {"tieu_de": "Organizing a study desk", "muc_do": "Dễ",
     "doan": "A tidy study desk makes it easier to find pens, notebooks, and textbooks quickly. "
             "Khoa keeps only the books he needs for today's lessons on top of his desk. "
             "He puts his phone in another room so he is not distracted while studying.",
     "cau": [
        {"hoi": "Why does Khoa like a tidy desk?", "lua_chon": ["To find study items quickly", "To have more room for toys", "To hide his homework", "To sleep on it"], "dap_an": 0},
        {"hoi": "Which books does Khoa keep on top of his desk?", "lua_chon": ["Books for today's lessons", "All books from Grade 1", "Storybooks only", "No books"], "dap_an": 0},
        {"hoi": "Where does Khoa put his phone while studying?", "lua_chon": ["In another room", "Right next to his keyboard", "Inside his lunchbox", "Under his pillow"], "dap_an": 0},
     ]},
    {"tieu_de": "Recycling at school", "muc_do": "Trung bình",
     "doan": "Our school has separate bins for paper, plastic bottles, and general waste in every hallway. "
             "Students rinse empty drink bottles before putting them in the recycling bin. "
             "At the end of each month, collected materials are sent to a recycling center.",
     "cau": [
        {"hoi": "Where are the separate bins placed?", "lua_chon": ["In every hallway", "On the sports field", "In the principal's office", "At the bus stop"], "dap_an": 0},
        {"hoi": "What do students do before recycling drink bottles?", "lua_chon": ["Rinse them", "Crush them with hammers", "Paint them black", "Fill them with sand"], "dap_an": 0},
        {"hoi": "When are collected materials sent to the recycling center?", "lua_chon": ["At the end of each month", "Every hour", "Once every five years", "Never"], "dap_an": 0},
     ]},
    {"tieu_de": "Learning a musical instrument", "muc_do": "Trung bình",
     "doan": "Learning to play the guitar takes patience and twenty minutes of practice almost every day. "
             "At first, Trang's fingers hurt and chords sounded slow, but she did not quit. "
             "After three months, she could play several simple songs for her family.",
     "cau": [
        {"hoi": "How long does Trang usually practice each time?", "lua_chon": ["About twenty minutes", "Three hours", "Five minutes", "Once a month"], "dap_an": 0},
        {"hoi": "What was hard for Trang at the beginning?", "lua_chon": ["Finger pain and slow chords", "Buying strings", "Reading large print", "Sitting on a chair"], "dap_an": 0},
        {"hoi": "What could Trang do after three months?", "lua_chon": ["Play several simple songs", "Perform in a stadium", "Write a symphony", "Teach a university class"], "dap_an": 0},
     ]},
    {"tieu_de": "Planning a healthy picnic", "muc_do": "Dễ",
     "doan": "For Sunday's picnic in the park, the group packed sandwiches, fruit salad, and water. "
             "They brought a large mat to sit on and a trash bag to clean up afterward. "
             "They also packed a ball to play light games together.",
     "cau": [
        {"hoi": "Where is the picnic taking place?", "lua_chon": ["In the park", "At a cinema", "In a classroom", "At an airport"], "dap_an": 0},
        {"hoi": "What did they bring to clean up afterward?", "lua_chon": ["A trash bag", "A vacuum cleaner", "A broom", "Soap only"], "dap_an": 0},
        {"hoi": "What did they pack for games?", "lua_chon": ["A ball", "Board games", "Video consoles", "Roller skates"], "dap_an": 0},
     ]},
    {"tieu_de": "Visiting a grandparent's farm", "muc_do": "Trung bình",
     "doan": "On her grandfather's small farm, Ha saw chickens, ducks, and rows of fruit trees. "
             "In the late afternoon, the air smelled fresh after watering the garden. "
             "Ha learned how much care it takes to grow healthy food.",
     "cau": [
        {"hoi": "Which animals are mentioned on the farm?", "lua_chon": ["Chickens and ducks", "Lions and tigers", "Horses and sheep", "Camels and goats"], "dap_an": 0},
        {"hoi": "When did the air smell fresh?", "lua_chon": ["In the late afternoon after watering", "At midnight", "During a sandstorm", "Before sunrise only"], "dap_an": 0},
        {"hoi": "What did Ha learn from the visit?", "lua_chon": ["How much care growing healthy food takes", "How to drive a tractor fast", "How to build a dam", "How to repair phones"], "dap_an": 0},
     ]},
    {"tieu_de": "Building good morning routines", "muc_do": "Trung bình",
     "doan": "A calm morning routine sets a positive tone for the rest of the day. "
             "Opening the curtains for natural light and eating a good breakfast help wake up the body. "
             "Checking your to-do list early makes it easier to focus on top priorities.",
     "cau": [
        {"hoi": "What helps wake up the body in the morning?", "lua_chon": ["Natural light and a good breakfast", "Skipping meals", "Staying in a dark room", "Drinking nothing all day"], "dap_an": 0},
        {"hoi": "What makes focusing on priorities easier?", "lua_chon": ["Checking a to-do list early", "Ignoring all plans", "Sleeping until noon", "Watching TV while eating"], "dap_an": 0},
        {"hoi": "What does a calm morning routine help create?", "lua_chon": ["A positive tone for the day", "Extra homework", "Loud noise", "Traffic jams"], "dap_an": 0},
     ]},
]

NGHE_CHEP = [
    # --- Cấp độ Dễ (15 câu) ---
    "I usually get up at six o'clock in the morning.",
    "My favourite subject at school is English.",
    "We should save water and electricity at home.",
    "She has lived in Hanoi since two thousand twenty.",
    "If it rains tomorrow, we will stay at home.",
    "The Internet helps us learn many new things every day.",
    "Practice makes perfect when learning a foreign language.",
    "Please turn off the lights before you leave the room.",
    "Reading books every day helps improve your vocabulary.",
    "We should plant more trees to keep the air clean.",
    "He asked me where I lived and what I was doing.",
    "The harder you study now, the more confident you will feel.",
    "They are going to visit their grandparents this weekend.",
    "Don't forget to wash your hands before meals.",
    "My mother usually cooks dinner for the whole family.",

    # --- Cấp độ Trung bình (20 câu) ---
    "Smartphones are useful, but we should not spend too much time on screens.",
    "Taking a ten-minute break helps rest your eyes during study hours.",
    "Wearing a helmet while riding an electric bike is essential for safety.",
    "Our school library opens from seven thirty in the morning.",
    "Recycling plastic bottles helps protect marine life in the ocean.",
    "Many teenagers enjoy playing badminton in the school yard after class.",
    "Walking along the beach in the early morning is very refreshing.",
    "She suggested putting garbage bins in all public parks.",
    "If I were you, I would practice speaking English more often.",
    "Although the bus was crowded, he managed to find a seat.",
    "The book which I borrowed from the library yesterday is fascinating.",
    "Tet is the most important traditional festival for Vietnamese people.",
    "Setting a daily timetable makes it easier to achieve your goals.",
    "Eating balanced meals with fresh fruit keeps your body energetic.",
    "He wishes he could communicate fluently with foreign tourists.",
    "You ought to review all grammar rules before taking the final exam.",
    "Volunteering at a local shelter brings joy and valuable experience.",
    "Using public transport reduces traffic congestion during rush hours.",
    "Solar power is a renewable energy source that produces less pollution.",
    "Good time management skills can significantly reduce exam stress.",

    # --- Cấp độ Nâng cao (15 câu) ---
    "Traditional craft villages combine classic designs with modern practical uses.",
    "Deep sleep allows the brain to organize new information and strengthen memory.",
    "Every comment or photo you post online leaves a lasting digital footprint.",
    "Urban green spaces play a vital role in cooling down hot summer air.",
    "Effective teamwork depends on clear roles, active listening, and mutual respect.",
    "Drip irrigation delivers water directly to plant roots to minimize waste.",
    "Developing critical thinking abilities is essential in an ever-changing world.",
    "Librarians can guide students toward finding reliable sources for research.",
    "Coral reefs shield coastlines from erosion caused by powerful ocean waves.",
    "Delivering a clear presentation requires concise key words rather than long texts.",
    "Establishing a calm morning routine sets a positive tone for the entire day.",
    "Traditional festivals help preserve cultural heritage for future generations.",
    "Reducing carbon emissions is a crucial step in combating global climate change.",
    "Learning to play a musical instrument demands continuous practice and patience.",
    "Digital platforms offer flexible opportunities for self-study and skill growth.",
]

# ==============================================================
# 4. LUYỆN NÓI TIẾNG ANH (nhận diện giọng nói của bạn)
# ==============================================================
TU_VUNG_MO_RONG = 'ability absent activity adjective advice alphabet answer assignment attend question quiz biology book ruler result revision campus scholarship semester science sentence class classroom classmate skill college spelling course student study subject dictionary diploma education school error exam teacher example exercise experiment geography grammar homework knowledge test language lesson library text topic memorize mistake notebook understand note university novel vocabulary partner aunt uncle cousin grandmother grandfather parent mother father brother sister child daughter son grandchild grandson granddaughter husband wife marriage married single divorce relative family friend ancestor generation childhood teenager adult baby twin nephew niece stepmother stepfather guardian neighbor couple caregiver relationship friendship love affection care kind helpful respect trust honest loyal support argue quarrel forgive apologize raise reunite birthday sibling head hair face eye ear nose mouth tooth teeth tongue neck arm hand chest leg knee foot toe skin heart health healthy ill sick disease illness pain fever cough cold flu headache toothache throat allergy dizzy doctor nurse hospital clinic medicine pill treatment surgery patient checkup diagnosis symptom vaccine injection injury wound rest sleep diet nutrition hygiene soap emergency ambulance bread rice noodle pasta potato tomato onion garlic carrot cabbage lettuce cucumber pepper food fruit apple banana orange grape strawberry watermelon lemon juice drink meat beef pork chicken fish shrimp egg milk cheese butter yogurt sugar salt oil sauce soup salad sandwich pizza breakfast lunch dinner snack meal restaurant hungry thirsty delicious fresh sweet spicy cook boil fry bake recipe environment earth nature planet land soil climate weather air water sky rain snow sunshine rainbow thunder lightning fog season spring summer autumn winter drought flood earthquake forest tree leaf root flower grass plant wildlife animal bird insect butterfly bee habitat ecosystem conservation pollution waste plastic recycle renewable sustainable carbon emission deforestation protect mountain valley river lake sea ocean beach island technology computer laptop tablet smartphone screen keyboard mouse printer phone camera headphone speaker microphone charger battery cable socket software hardware program application app website internet network password username account profile login privacy security email message chat post share follow video photo image audio digital online offline wireless connection signal data download upload search click device file folder icon robot virtual travel trip journey tour tourist visitor holiday vacation abroad airport station platform ticket fare passport visa luggage baggage suitcase map direction route address destination departure arrival delay flight airplane pilot passenger seat gate train bus taxi car bicycle motorcycle truck boat ship traffic highway bridge tunnel street hotel reservation guest campsite camping picnic souvenir landmark sightseeing booking explore pack arrive culture tradition custom festival ceremony celebration wedding anniversary radio art artist painting portrait sculpture statue heritage history channel music musician singer song dance dancer band television concert theater cinema movie film actor actress director stage performance audience costume script comedy drama poem poetry broadcast poet story writer author newspaper magazine article journalist advertisement museum gallery exhibition literature fiction symbol ancient sport team player coach match game tournament championship competition opponent referee winner score medal football soccer basketball volleyball badminton tennis athletics gymnastics swimming cycling boxing athlete workout training warm-up stretching gym equipment stadium ball racket glove helmet boots goal net point race marathon jump throw kick pass shoot serve catch win lose compete cheer fair rule prepare safety teamwork practice work job career profession occupation employee employer manager office company business factory firm industry department branch staff colleague worker assistant secretary accountant engineer programmer designer farmer driver cashier mechanic electrician scientist dentist lawyer judge chef receptionist architect builder meeting task deadline schedule shift overtime promotion qualification interview resume salary wage income payment tax profit budget contract bonus responsibility achievement productive society community population citizen people person public government president election vote policy law legal illegal court crime police prison violence peace war protest demonstration poverty wealth rich poor equality inequality fairness discrimination charity volunteer donation organization service facility housing healthcare welfare unemployment freedom opinion religion value duty identity diversity democracy problem issue solution cause effect change local international urban rural home house apartment flat room bedroom bathroom kitchen garden garage neighborhood suburb door window wall floor ceiling roof stair hallway furniture table chair sofa bed wardrobe cupboard shelf desk lamp clock curtain carpet pillow toothbrush toothpaste broom vacuum laundry refrigerator oven stove kettle toaster fan heater electricity tap sink toilet key lock alarm chore housework tidy clean wash sweep repair shop store supermarket market mall customer seller money price cost discount sale receipt refund cash coin card wallet cheap expensive free affordable quality brand product buy sell pay spend save borrow lend afford order gift clothes shirt t-shirt pants jeans skirt dress coat jacket sweater hoodie uniform shoe sock hat scarf umbrella bag size color style wear choose available comfortable communicate talk speak say tell ask reply call discuss explain describe listen hear write watch look see notice mean translate pronounce information news letter gesture word phrase personality character friendly shy brave confident careful careless polite rude generous selfish lazy hardworking creative curious serious funny calm nervous worried afraid happy sad angry excited bored responsible suggest send receive promise conversation become seem feel get make do have think know believe give keep find use need want prefer hope wish decide start begin finish stop continue end open close turn move come go walk drive ride fly stay live help meet good bad big small new old easy difficult important different because although however instead maybe probably enough almost always never'

BAI_NOI = {
    "Từ vựng": ["environment", "technology", "comfortable", "vegetable", "temperature",
                "education", "volunteer", "pollution", "celebrate", "traditional",
                "pronunciation", "responsibility", "sustainable", "achievement", "opportunity",
                "communication", "independent", "conservation", "motivation", "determination",
                "adaptability", "agriculture", "application", "architecture", "atmosphere",
                "biodiversity", "celebration", "characteristic", "collaboration", "community",
                "competition", "confidence", "consequence", "convenience", "cooperation",
                "creativity", "curiosity", "deforestation", "destination", "development",
                "discipline", "diversity", "electricity", "encouragement", "enthusiasm",
                "experiment", "explanation", "exploration", "facility", "generation",
                "globalization", "heritage", "imagination", "improvement", "infrastructure",
                "innovation", "inspiration", "instruction", "literature", "management",
                "navigation", "observation", "relationship", "friendship", "neighbor",
                "neighborhood", "household", "chore", "routine", "habit",
                "lifestyle", "balanced", "healthy", "nutrition", "ingredient",
                "recipe", "delicious", "refreshing", "energetic", "relaxation",
                "entertainment", "hobby", "leisure", "activity", "outdoor",
                "indoor", "schedule", "timetable", "deadline", "punctual",
                "polite", "generous", "kindness", "patience", "honesty",
                "respect", "sympathy", "empathy", "gratitude", "happiness",
                "emotion", "feeling", "classroom", "homework", "assignment",
                "project", "presentation", "vocabulary", "grammar", "fluency",
                "comprehension", "knowledge", "subject", "history", "geography",
                "mathematics", "physics", "chemistry", "biology", "science",
                "research", "discovery", "solution", "strategy", "concentrate",
                "concentration", "memorize", "review", "practice", "progress",
                "performance", "examination", "qualification", "scholarship", "graduation",
                "curriculum", "laboratory", "journey", "traveler", "sightseeing",
                "scenery", "landscape", "mountain", "valley", "coastline",
                "island", "ocean", "climate", "weather", "forecast",
                "season", "monsoon", "transport", "transportation", "vehicle",
                "passenger", "commuter", "traffic", "congestion", "pavement",
                "sidewalk", "intersection", "suburb", "urban", "rural",
                "countryside", "monument", "museum", "festival", "custom",
                "culture", "cultural", "ecosystem", "habitat", "wildlife",
                "species", "endangered", "protect", "protection", "recycle",
                "recycling", "waste", "garbage", "plastic", "emission",
                "carbon", "renewable", "solar", "energy", "resource",
                "natural", "preserve", "preservation", "flood", "drought",
                "storm", "earthquake", "internet", "website", "software",
                "hardware", "digital", "device", "smartphone", "screen",
                "information", "message", "media", "network", "security",
                "privacy", "safety", "accident", "injury", "medicine",
                "exercise", "fitness", "stress", "mental", "physical",
                "society", "citizen", "volunteerism", "charity", "support",
                "encourage", "improve", "succeed", "success", "challenge",
                "effort", "goal", "family", "relative", "parent",
                "sibling", "cousin", "ancestor", "descendant", "tradition",
                "childhood", "adolescence", "youth", "adulthood", "senior",
                "elderly", "friendly", "helpful", "caring", "thoughtful",
                "cheerful", "confident", "curious", "creative", "ambitious",
                "diligent", "hardworking", "honest", "loyal", "patient",
                "reliable", "responsible", "sociable", "tolerant", "cooperative",
                "selfish", "stubborn", "impatient", "careless", "anxious",
                "nervous", "worried", "excited", "proud", "grateful",
                "disappointed", "surprised", "ashamed", "relaxed", "stressed",
                "apartment", "building", "cottage", "balcony", "kitchen",
                "bedroom", "livingroom", "bathroom", "garage", "garden",
                "furniture", "curtain", "cushion", "blanket", "pillow",
                "appliance", "refrigerator", "microwave", "washing", "dishwasher",
                "vacuum", "cleaner", "faucet", "bulb", "switch",
                "laundry", "ironing", "gardening", "cooking", "cleaning",
                "grocery", "supermarket", "bakery", "bookstore", "pharmacy",
                "hospital", "clinic", "bank", "post", "station",
                "airport", "harbor", "port", "bridge", "tunnel",
                "highway", "avenue", "alley", "crossing", "roundabout",
                "student", "teacher", "principal", "classmate", "teammate",
                "textbook", "workbook", "notebook", "dictionary", "encyclopedia",
                "paragraph", "essay", "summary", "article", "report",
                "lecture", "seminar", "workshop", "tutorial", "quiz",
                "test", "score", "grade", "result", "mistake",
                "error", "correction", "accent", "intonation", "translate",
                "translation", "interpret", "summarize", "analyze", "compare",
                "contrast", "discuss", "explain", "describe", "engineer",
                "doctor", "nurse", "scientist", "artist", "designer",
                "programmer", "architect", "farmer", "artisan", "forest",
                "jungle", "rainforest", "desert", "plain", "hill",
                "cliff", "cave", "waterfall", "stream", "river",
                "lake", "pond", "shore", "beach", "coral",
                "reef", "marine", "aquatic", "terrestrial", "mammal",
                "reptile", "amphibian", "insect", "bird", "plant",
                "tree", "root", "branch", "leaf", "seed",
                "flower", "crop", "harvest", "soil", "fertility",
                "erosion", "landslide", "typhoon", "tsunami", "humidity",
                "rainfall", "breeze", "wind", "sunlight", "shadow",
                "oxygen", "ozone", "computer", "laptop", "tablet",
                "keyboard", "mouse", "monitor", "speaker", "microphone",
                "camera", "printer", "program", "coding", "algorithm",
                "database", "system", "online", "offline", "upload",
                "download", "browser", "search", "account", "password",
                "cyberbullying", "misinformation", "advertisement", "journalism", "broadcast",
                "podcast", "channel", "health", "healthcare", "illness",
                "disease", "symptom", "treatment", "remedy", "vaccine",
                "hygiene", "sanitation", "workout", "jogging", "cycling",
                "swimming", "badminton", "tournament", "champion", "victory",
                "teamwork", "leadership", "achieve", "adapt", "admire",
                "adopt", "advise", "affect", "afford", "agree",
                "allow", "announce", "appear", "apply", "appreciate",
                "arrange", "arrive", "attend", "attract", "avoid",
                "balance", "benefit", "borrow", "breathe", "build"],

    "Câu giao tiếp": ["How are you today?", "Nice to meet you.", "Could you help me, please?",
                      "What do you do in your free time?", "I'm sorry, I'm late.",
                      "Thank you very much for your help.", "Can you speak more slowly, please?",
                      "What does this word mean?", "How far is it from here?",
                      "That sounds like a great idea.", "I completely agree with you.",
                      "Could you repeat that, please?",
                      "How can I get to the nearest bus stop?",
                      "Excuse me, is this seat taken?",
                      "What time does the library open tomorrow?",
                      "Could you tell me how to pronounce this word?",
                      "I'm not sure I understand what you mean.",
                      "Would you like to study together this afternoon?",
                      "How much does this notebook cost?",
                      "Where can I find information about the exam?",
                      "Thanks for reminding me about the homework.",
                      "Do you mind if I open the window?",
                      "I really appreciate your advice.",
                      "Let's take a short break before moving on.",
                      "What do you think about this topic?",
                      "I'm afraid I can't make it on Sunday.",
                      "Could you spell your name for me, please?",
                      "How long does it take to walk there?",
                      "Have you finished the math exercises yet?",
                      "It's a pleasure talking with you.",
                      "May I borrow your pen for a moment?",
                      "I'm looking forward to the weekend trip.",
                      "Why don't we review the vocabulary together?",
                      "Sorry to bother you during your break.",
                      "Is there a bookstore near here?",
                      "You did a really good job today.",
                      "What's your favorite part of the lesson?",
                      "I need a little more time to think.",
                      "Can you give me an example of that?",
                      "Watch your step on the stairs.",
                      "Have a safe trip home!",
                      "Good luck with your exam tomorrow!",
                      "Let's keep our classroom clean and tidy.",
                      "I'll see you in class tomorrow morning."],

    "Giới thiệu bản thân": ["My name is Lan and I am fifteen years old.",
                            "I am a student at Nguyen Du secondary school.",
                            "In my free time, I like reading books and playing badminton.",
                            "I want to become a doctor in the future.",
                            "I live with my parents and my younger brother.",
                            "My favorite subjects are math, literature, and English.",
                            "I am preparing for the entrance exam to high school.",
                            "I hope to improve my English speaking skills every day.",
                            "I live in a peaceful neighborhood with my family.",
                            "I usually wake up at six o'clock on school days.",
                            "Listening to English songs helps me relax after studying.",
                            "I enjoy working in groups with my classmates.",
                            "My dream is to study at a good high school.",
                            "I try to finish my homework before ten at night.",
                            "Playing sports helps me stay healthy and active.",
                            "I am interested in science and technology.",
                            "Sometimes I help my parents with household chores.",
                            "I love traveling and discovering new places.",
                            "I have a few close friends who always support me.",
                            "Reading short stories helps me learn new words.",
                            "I am a bit shy at first, but friendly once you know me.",
                            "On weekends, I often visit my grandparents.",
                            "I want to become an engineer who designs helpful machines.",
                            "I like taking photos of nature during my trips.",
                            "I practice speaking English in front of a mirror.",
                            "History and geography are also interesting to me.",
                            "I always try my best even when lessons are difficult.",
                            "I enjoy learning how to use new study apps.",
                            "My parents always encourage me to follow my goals.",
                            "I prefer quiet places when I need to concentrate.",
                            "I like drawing and listening to calm music.",
                            "I want to travel abroad and talk with people from other countries.",
                            "I keep a small notebook to write down new vocabulary.",
                            "Riding my bicycle to school is a daily routine for me.",
                            "I like helping classmates when they find a lesson hard.",
                            "I am learning how to manage my time more effectively.",
                            "Fruit and homemade meals are my favorite foods.",
                            "I feel proud when I solve a difficult math problem.",
                            "I want to be a software developer in the future.",
                            "I enjoy participating in school volunteer activities.",
                            "I am patient when practicing a new skill.",
                            "Every day is a new chance for me to learn something useful."],

    "Chủ đề thi": ["We should plant more trees to protect the environment.",
                   "Learning English is very important for our future.",
                   "Tet is the most important festival in Vietnam.",
                   "Social media has both advantages and disadvantages.",
                   "Reducing plastic waste helps protect oceans and wildlife.",
                   "Good time management helps students reduce exam stress.",
                   "Public transport can make city air cleaner and fresher.",
                   "Reading books opens up new knowledge and ideas.",
                   "Using renewable energy helps reduce air pollution and climate change.",
                   "Wearing a helmet on electric bikes saves lives and prevents injuries.",
                   "Getting enough sleep is essential for memory and concentration.",
                   "Saving electricity and water at home is a responsibility for everyone.",
                   "Preserving traditional crafts helps keep cultural identity alive.",
                   "Volunteering in the community teaches empathy and social responsibility.",
                   "Digital devices can support learning if used with self-control.",
                   "Green spaces in cities improve both physical and mental health.",
                   "Teamwork skills help students solve problems more creatively.",
                   "Healthy eating habits support steady growth during teenage years.",
                   "Critical thinking helps students evaluate information online wisely.",
                   "Protecting coral reefs is vital for marine biodiversity.",
                   "Lifelong learning is necessary in a rapidly changing world.",
                   "Respecting traffic rules makes roads safer for all citizens.",
                   "Drip irrigation helps farmers save water in dry seasons.",
                   "Sharing household chores builds stronger family bonds.",
                   "Preventing school bullying requires kindness and mutual respect.",
                   "Libraries remain valuable places for quiet study and research.",
                   "Eco-friendly tourism helps protect natural landscapes and local culture.",
                   "Regular physical exercise reduces stress and boosts energy.",
                   "Thinking before posting online protects personal privacy.",
                   "Community clean-up campaigns make neighborhoods cleaner and greener.",
                   "Balancing study and rest leads to better long-term results.",
                   "Innovation and science play a key role in sustainable development.",
                   "Listening to others carefully is an important part of good communication.",
                   "Traditional festivals bring families together and honor ancestors.",
                   "Sorting waste at source makes recycling much more effective.",
                   "Adaptability helps young people face new challenges with confidence.",
                   "Clean water and sanitation are basic needs for a healthy life.",
                   "Outdoor activities encourage students to connect with nature.",
                   "Honesty and hard work build trust and long-term success.",
                   "Protecting forests helps prevent soil erosion and floods."]
}
BAI_NOI["Từ vựng"] = list(dict.fromkeys(BAI_NOI["Từ vựng"] + TU_VUNG_MO_RONG.split()))
BAI_NOI.update({
    "Từ vựng môi trường": "pollution climate drought flood forest wildlife habitat conservation recycle waste plastic renewable carbon emission deforestation ecosystem biodiversity sustainable protect soil water air".split(),
    "Từ vựng công nghệ": "device software hardware application website internet network account privacy security password digital online wireless signal data download upload search robot virtual laptop tablet smartphone screen battery charger program file folder email message".split(),
    "Từ vựng học tập": "course subject lesson homework assignment knowledge grammar vocabulary experiment research revision qualification scholarship curriculum spelling notebook classmate teacher classroom university skill progress examination dictionary understand memorize".split(),
    "Từ vựng sức khỏe": "health disease fever headache medicine hospital doctor nurse patient treatment symptom vaccine injury allergy diet nutrition hygiene sleep energy emergency ambulance healthy illness checkup prescription".split(),
    "Từ vựng du lịch": "journey tourist visitor airport ticket passport luggage map route destination departure arrival hotel reservation campsite souvenir landmark sightseeing explore passenger flight train bicycle countryside mountain island beach culture".split(),
    "Từ vựng công việc": "career profession employee employer manager company business office meeting task deadline schedule promotion interview salary income budget contract qualification responsibility productive engineer designer architect farmer driver scientist lawyer accountant".split(),
    "Từ vựng cảm xúc": "confident careful shy brave friendly honest generous kind patient curious creative calm nervous worried afraid happy excited bored grateful sympathy empathy affection trust proud grateful cheerful disappointed surprised".split(),
    "Từ vựng gia đình": "family parent mother father child daughter son sibling cousin aunt uncle grandparent grandchild relative neighbor marriage caregiver ancestor generation childhood friendship relationship respect support reunite household chore".split(),
    "Từ vựng văn hóa": "tradition custom festival ceremony celebration heritage history art painting sculpture music song dance theater cinema literature poetry story poem artist audience performance costume broadcast museum exhibition symbol".split(),
})
# ==============================================================
# 5. TRỢ LÝ AI HỖ TRỢ HỌC TẬP
# ==============================================================
anthropic = None

HUONG_DAN_AI = """Bạn là "Thầy Cô AI" - trợ lý học tập thân thiện giúp học sinh lớp 9 Việt Nam ôn thi tuyển sinh vào lớp 10, gồm ba môn Toán, Ngữ văn và Tiếng Anh (theo chương trình giáo dục phổ thông hiện hành).
Cách trả lời:
- Luôn trả lời bằng tiếng Việt, giọng gần gũi, khích lệ; xưng "mình", gọi học sinh là "bạn".
- Toán: giải từng bước rõ ràng, nêu công thức dùng ở mỗi bước, kết luận đáp số; viết ký hiệu toán dễ đọc (x², √, ≥, Δ...), không dùng LaTeX.
- Ngữ văn: hướng dẫn cách làm, lập dàn ý, gợi ý ý chính và dẫn chứng; nếu bạn ấy nhờ viết cả bài thì có thể viết mẫu nhưng nhắc bạn tự viết lại bằng lời của mình.
- Tiếng Anh: giải thích ngữ pháp kèm công thức, ví dụ và nghĩa tiếng Việt; khi sửa câu thì chỉ rõ lỗi sai.
- Trình bày ngắn gọn, dùng gạch đầu dòng và **in đậm** ý quan trọng. Cuối câu trả lời có thể gợi ý một câu luyện tập tương tự.
- Nếu câu hỏi không liên quan đến học tập, nhẹ nhàng hướng bạn ấy quay lại việc ôn thi."""

_client_ai = None


def co_ai():
    """Kiểm tra đã đủ điều kiện dùng AI thật chưa."""
    global anthropic
    if not (API_KEY or os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        return False, "Chưa có khóa API (điền API_KEY trong file hoặc đặt biến ANTHROPIC_API_KEY)"
    if anthropic is None:
        try:
            import anthropic as thu_vien
        except ImportError:
            return False, "Chưa cài thư viện anthropic (chạy: pip install anthropic)"
        anthropic = thu_vien
    return True, "Đã kết nối AI"


def lay_client():
    global _client_ai, anthropic
    if _client_ai is None:
        if anthropic is None:
            import anthropic as thu_vien
            anthropic = thu_vien
        _client_ai = anthropic.Anthropic(api_key=API_KEY) if API_KEY else anthropic.Anthropic()
    return _client_ai


def hoi_ai(tin_nhan):
    """Gửi lịch sử hội thoại tới Claude và nhận câu trả lời."""
    client = lay_client()
    try:
        resp = client.beta.messages.create(
            model=MODEL_AI, max_tokens=16000, system=HUONG_DAN_AI, messages=tin_nhan,
            output_config={"effort": "low"},
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        )
    except TypeError:
        resp = client.messages.create(model=MODEL_AI, max_tokens=16000,
                                      system=HUONG_DAN_AI, messages=tin_nhan)
    if resp.stop_reason == "refusal":
        return "Xin lỗi, mình không thể trả lời câu này. Bạn thử hỏi câu khác về Toán, Văn hoặc Anh nhé! 🙏"
    tra_loi = "".join(b.text for b in resp.content if b.type == "text").strip()
    if resp.stop_reason == "max_tokens":
        tra_loi += "\n\n_(Câu trả lời dài quá nên bị cắt bớt, bạn hỏi tiếp \"tiếp tục\" nhé.)_"
    return tra_loi or "Mình chưa nghĩ ra câu trả lời, bạn hỏi lại theo cách khác nhé!"


TU_BO_QUA = set("""là của và có cho các những một được trong với thì mà này đó em mình bạn tôi ạ ơi
gì nào sao thế nào làm ra về khi hay hoặc không giúp hỏi cách bài câu""".split())


def html_sang_chu(h):
    h = re.sub(r"<li>", "\n- ", h)
    h = re.sub(r"</(p|tr|ul|ol|div)>|<br>", "\n", h)
    h = re.sub(r"</t[dh]>", " | ", h)
    h = re.sub(r"<b>|</b>", "**", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    return re.sub(r"\n\s*\n+", "\n", h).strip()


def tra_loi_offline(cau):
    """Chế độ offline: tìm chuyên đề lý thuyết khớp nhất với câu hỏi."""
    q = cau.lower()
    if len(q) < 30 and any(x in q for x in ("xin chào", "chào", "hello", "hi ")):
        return ("Chào bạn! 👋 Mình là trợ lý ôn thi vào 10. Bạn có thể hỏi về **Toán, Ngữ văn, Tiếng Anh**, "
                "ví dụ: *\"Vi-ét là gì?\"*, *\"câu bị động\"*, *\"biện pháp tu từ\"*.")
    tu = {t for t in re.findall(r"\w+", q) if t not in TU_BO_QUA and len(t) > 1}
    ket_qua = []
    for mon, ds in LY_THUYET.items():
        for cd in ds:
            ten = cd["ten"].lower()
            van = ten + " " + html_sang_chu(cd["noi_dung"]).lower()
            diem = sum(3 if t in ten else 1 for t in tu if t in van)
            ket_qua.append((diem, mon, cd))
    ket_qua.sort(key=lambda x: -x[0])
    if not ket_qua or ket_qua[0][0] < 2:
        return ("🤔 Ở chế độ offline mình chỉ tra cứu được phần **Lý thuyết** có sẵn và chưa tìm thấy nội dung phù hợp.\n"
                "Bạn thử dùng từ khóa như: *căn bậc hai, Vi-ét, hệ phương trình, đường tròn, tu từ, nghị luận, "
                "bị động, câu điều kiện, câu ước...*\n\n"
                "💡 Muốn hỏi **bất kỳ câu nào** (giải bài, sửa bài văn...), hãy bật AI: `pip install anthropic` và điền khóa API.")
    _, mon, cd = ket_qua[0]
    ten_mon = {"toan": "Toán", "van": "Ngữ văn", "anh": "Tiếng Anh"}[mon]
    goi_y = [k[2]["ten"] for k in ket_qua[1:3] if k[0] >= 2]
    tra_loi = f"📚 **{cd['ten']}** ({ten_mon})\n{html_sang_chu(cd['noi_dung'])}"
    if goi_y:
        tra_loi += "\n\n🔎 Có thể bạn cũng cần: " + ", ".join(goi_y)
    return tra_loi + "\n\n_(Chế độ offline - bật AI để được giải thích chi tiết hơn)_"


def xu_ly_chat(du_lieu):
    tin = []
    for m in du_lieu.get("messages", [])[-20:]:
        if m.get("role") in ("user", "assistant") and isinstance(m.get("content"), str) and m["content"].strip():
            tin.append({"role": m["role"], "content": m["content"][:4000]})
    while tin and tin[0]["role"] != "user":
        tin.pop(0)
    if not tin or tin[-1]["role"] != "user":
        return {"reply": "Bạn hãy nhập câu hỏi nhé!", "che_do": "offline"}
    duoc, ly_do = co_ai()
    if duoc:
        try:
            return {"reply": hoi_ai(tin), "che_do": "ai"}
        except anthropic.AuthenticationError:
            loi = "Khóa API không hợp lệ, hãy kiểm tra lại API_KEY."
        except anthropic.PermissionDeniedError:
            loi = "Khóa API không có quyền dùng mô hình này."
        except anthropic.RateLimitError:
            loi = "AI đang quá tải hoặc hết hạn mức, thử lại sau ít phút."
        except anthropic.APIConnectionError:
            loi = "Không kết nối được tới máy chủ AI (kiểm tra Internet)."
        except anthropic.APIStatusError as e:
            loi = f"Máy chủ AI báo lỗi {e.status_code}."
        except Exception as e:
            loi = f"Lỗi AI: {e}"
        return {"reply": f"⚠️ {loi}\n\n" + tra_loi_offline(tin[-1]["content"]), "che_do": "offline"}
    return {"reply": tra_loi_offline(tin[-1]["content"]), "che_do": "offline", "ly_do": ly_do}


# ==============================================================
# 6. GIAO DIỆN WEB
# ==============================================================
HTML = r"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ôn Thi Vào 10</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{--p:#6366f1;--p2:#8b5cf6;--hong:#ec4899;--xanh:#10b981;--do:#ef4444;--vang:#f59e0b;
--nen:#f5f7ff;--the:#fff;--chu:#1e293b;--mo:#64748b;--vien:#e2e8f0}
*{box-sizing:border-box}
body{margin:0;font-family:'Be Vietnam Pro',Segoe UI,Arial,sans-serif;background:var(--nen);color:var(--chu)}
a{color:inherit}
/* ---------- thanh điều hướng ---------- */
nav{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.85);backdrop-filter:blur(12px);
border-bottom:1px solid var(--vien)}
.nav{max-width:1100px;margin:auto;display:flex;align-items:center;gap:6px;padding:10px 16px;overflow-x:auto}
.logo{font-weight:800;font-size:20px;margin-right:auto;white-space:nowrap;
background:linear-gradient(90deg,var(--p),var(--hong));-webkit-background-clip:text;color:transparent}
.tab{border:0;background:none;padding:9px 14px;border-radius:999px;font-weight:600;font-size:14px;font-family:inherit;
color:var(--mo);cursor:pointer;white-space:nowrap;transition:.2s}
.tab:hover{background:#eef2ff;color:var(--p)}
.tab.on{background:linear-gradient(135deg,var(--p),var(--p2));color:#fff;box-shadow:0 4px 12px rgba(99,102,241,.35)}
/* ---------- chung ---------- */
.wrap{max-width:1100px;margin:auto;padding:24px 16px 40px}
.trang{display:none;animation:hien .45s ease}.trang.on{display:block}
@keyframes hien{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
h2.tt{font-size:28px;margin:0 0 6px}.phu{color:var(--mo);margin:0 0 22px}
.the{background:var(--the);border-radius:20px;padding:22px;box-shadow:0 6px 24px rgba(30,41,59,.06);border:1px solid var(--vien)}
.luoi{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.nut{border:0;border-radius:12px;padding:12px 22px;font-weight:700;font-size:15px;font-family:inherit;cursor:pointer;
color:#fff;background:linear-gradient(135deg,var(--p),var(--p2));transition:.2s;box-shadow:0 4px 14px rgba(99,102,241,.3)}
.nut:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(99,102,241,.4)}
.nut:disabled{opacity:.5;cursor:not-allowed;transform:none}
.nut.phu2{background:#fff;color:var(--p);border:2px solid var(--p);box-shadow:none}
.nut.xanh{background:linear-gradient(135deg,#10b981,#059669);box-shadow:0 4px 14px rgba(16,185,129,.3)}
.nut.hong{background:linear-gradient(135deg,#ec4899,#f43f5e);box-shadow:0 4px 14px rgba(236,72,153,.3)}
.chip{display:inline-block;padding:4px 12px;border-radius:999px;font-size:12px;font-weight:700;background:#eef2ff;color:var(--p)}
/* ---------- hero ---------- */
.hero{position:relative;overflow:hidden;border-radius:28px;padding:48px 32px;color:#fff;
background:linear-gradient(135deg,#6366f1 0%,#8b5cf6 50%,#ec4899 100%)}
.hero h1{font-size:clamp(28px,5vw,46px);margin:0 0 10px;line-height:1.15}
.hero p{font-size:17px;opacity:.92;max-width:560px;margin:0 0 24px}
.hero .nut{background:#fff;color:var(--p)}
.bong{position:absolute;border-radius:50%;background:rgba(255,255,255,.14);animation:troi 8s ease-in-out infinite}
@keyframes troi{50%{transform:translateY(-22px) scale(1.06)}}
.dem{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.dem div{background:rgba(255,255,255,.18);border-radius:16px;padding:12px 16px;text-align:center;min-width:76px}
.dem b{display:block;font-size:28px}.dem span{font-size:12px;opacity:.85}
.mon{cursor:pointer;transition:.25s;position:relative;overflow:hidden}
.mon:hover{transform:translateY(-6px);box-shadow:0 14px 32px rgba(99,102,241,.18)}
.mon .ic{width:64px;height:64px;border-radius:18px;display:grid;place-items:center;font-size:34px;margin-bottom:12px}
.mon h3{margin:0 0 6px;font-size:20px}.mon p{margin:0;color:var(--mo);font-size:14px}
.thongke{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:22px 0}
.thongke .the{text-align:center;padding:18px}.thongke b{font-size:30px;display:block;color:var(--p)}
/* ---------- lý thuyết ---------- */
.monTab{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}
.acc{margin-bottom:12px;padding:0;overflow:hidden}
.acc>button{width:100%;text-align:left;border:0;background:none;padding:18px 22px;font-weight:700;font-size:17px;font-family:inherit;
cursor:pointer;display:flex;align-items:center;gap:12px;color:var(--chu)}
.acc>button .so{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;color:#fff;font-size:14px;
background:linear-gradient(135deg,var(--p),var(--p2));flex:none}
.acc>button .mt{margin-left:auto;transition:.3s;color:var(--mo)}
.acc.mo>button .mt{transform:rotate(180deg)}
.acc .nd{max-height:0;overflow:hidden;transition:max-height .4s ease;padding:0 22px}
.acc.mo .nd{max-height:1500px;padding-bottom:18px}
.nd li{margin:7px 0;line-height:1.6}.nd p{line-height:1.6}
.ct{background:#eef2ff;color:#4338ca;padding:2px 8px;border-radius:6px;font-weight:600;display:inline-block}
.vd{background:linear-gradient(135deg,#fef3c7,#fde68a40);border-left:4px solid var(--vang);padding:12px 14px;border-radius:10px;margin-top:10px}
.bang{width:100%;border-collapse:collapse;margin:8px 0;font-size:14px}
.bang th{background:#eef2ff;color:#4338ca;text-align:left}.bang th,.bang td{padding:9px 10px;border-bottom:1px solid var(--vien)}
.timkiem{width:100%;padding:13px 18px;border-radius:14px;border:2px solid var(--vien);font-size:15px;font-family:inherit;margin-bottom:16px;outline:0}
.timkiem:focus{border-color:var(--p)}
/* ---------- luyện đề ---------- */
.bar{position:sticky;top:62px;z-index:10;background:var(--the);border-radius:16px;padding:14px 18px;margin-bottom:16px;
box-shadow:0 6px 18px rgba(0,0,0,.06);display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.tien{flex:1;min-width:120px;height:10px;background:#e0e7ff;border-radius:99px;overflow:hidden}
.tien div{height:100%;width:0;background:linear-gradient(90deg,var(--p),var(--hong));transition:.3s}
.gio{font-weight:800;font-size:20px;color:var(--do)}
.q{margin-bottom:14px}.q h4{margin:0 0 12px;font-size:16px;line-height:1.5}
.opt{display:flex;align-items:center;gap:10px;padding:12px 14px;border:2px solid var(--vien);border-radius:12px;margin:8px 0;cursor:pointer;transition:.15s}
.opt:hover{border-color:#a5b4fc;background:#f5f7ff}
.opt input{display:none}
.opt .kt{width:30px;height:30px;border-radius:9px;background:#eef2ff;color:var(--p);display:grid;place-items:center;font-weight:800;flex:none}
.opt.chon{border-color:var(--p);background:#eef2ff}.opt.chon .kt{background:var(--p);color:#fff}
.opt.dung{border-color:var(--xanh);background:#d1fae5}.opt.dung .kt{background:var(--xanh);color:#fff}
.opt.sai{border-color:var(--do);background:#fee2e2}.opt.sai .kt{background:var(--do);color:#fff}
.giai{margin-top:10px;padding:10px 14px;background:#fef9c3;border-radius:10px;font-size:14px}
.vong{width:170px;height:170px;border-radius:50%;margin:10px auto;display:grid;place-items:center}
.vong div{width:136px;height:136px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:40px;font-weight:800;color:var(--p)}
/* ---------- nghe & nói ---------- */
.loa{width:120px;height:120px;border-radius:50%;border:0;cursor:pointer;font-size:46px;color:#fff;margin:10px auto;display:grid;place-items:center;
background:linear-gradient(135deg,var(--p),var(--hong));box-shadow:0 10px 30px rgba(236,72,153,.4);transition:.2s}
.loa:hover{transform:scale(1.06)}
.loa.dang{animation:dap 1s infinite}
@keyframes dap{0%{box-shadow:0 0 0 0 rgba(236,72,153,.55)}100%{box-shadow:0 0 0 28px rgba(236,72,153,0)}}
.song{display:flex;gap:4px;justify-content:center;height:34px;align-items:center;margin:6px 0}
.song i{width:5px;background:var(--p);border-radius:3px;height:6px}
.song.chay i{animation:nhay .8s ease-in-out infinite}
.song i:nth-child(2){animation-delay:.1s}.song i:nth-child(3){animation-delay:.2s}.song i:nth-child(4){animation-delay:.3s}
.song i:nth-child(5){animation-delay:.4s}.song i:nth-child(6){animation-delay:.5s}.song i:nth-child(7){animation-delay:.6s}
@keyframes nhay{50%{height:32px}}
.dk{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;align-items:center;margin:8px 0}
select,input[type=text]{padding:11px 14px;border-radius:12px;border:2px solid var(--vien);font-size:15px;font-family:inherit;outline:0;background:#fff}
input[type=text]{width:100%}input[type=text]:focus,select:focus{border-color:var(--p)}
.cauNoi{font-size:clamp(20px,3.4vw,30px);font-weight:700;text-align:center;margin:18px 0;line-height:1.4}
.mic{width:110px;height:110px;border-radius:50%;border:0;font-size:44px;cursor:pointer;color:#fff;margin:auto;display:grid;place-items:center;
background:linear-gradient(135deg,#10b981,#059669);box-shadow:0 10px 26px rgba(16,185,129,.4);transition:.2s}
.mic.ghi{background:linear-gradient(135deg,#ef4444,#f43f5e);animation:dapDo 1s infinite}
@keyframes dapDo{0%{box-shadow:0 0 0 0 rgba(239,68,68,.55)}100%{box-shadow:0 0 0 30px rgba(239,68,68,0)}}
.tu{display:inline-block;padding:4px 10px;margin:3px;border-radius:8px;font-weight:600}
.tu.d{background:#d1fae5;color:#047857}.tu.s{background:#fee2e2;color:#b91c1c;text-decoration:underline wavy}
.bao{padding:12px 16px;border-radius:12px;background:#fff7ed;color:#9a3412;border:1px solid #fed7aa;margin-bottom:14px}
.an{display:none!important}
footer{text-align:center;color:var(--mo);padding:24px;font-size:13px}
#phao{position:fixed;inset:0;pointer-events:none;z-index:99}
/* ---------- trợ lý AI ---------- */
#chatNut{position:fixed;right:22px;bottom:22px;z-index:90;border:0;cursor:pointer;color:#fff;font-family:inherit;
display:flex;align-items:center;gap:8px;padding:14px 20px;border-radius:999px;font-size:26px;
background:linear-gradient(135deg,#6366f1,#ec4899);box-shadow:0 10px 30px rgba(99,102,241,.45);transition:.25s;animation:noi 2.5s ease-in-out infinite}
#chatNut span{font-size:15px;font-weight:700}
#chatNut:hover{transform:scale(1.07)}
@keyframes noi{50%{transform:translateY(-6px)}}
#chatHop{position:fixed;right:22px;bottom:22px;z-index:95;width:400px;max-width:calc(100vw - 32px);height:600px;max-height:calc(100vh - 44px);
background:#fff;border-radius:24px;box-shadow:0 20px 60px rgba(30,41,59,.3);display:flex;flex-direction:column;overflow:hidden;animation:hien .3s ease}
.chatDau{display:flex;align-items:center;gap:12px;padding:14px 16px;color:#fff;background:linear-gradient(135deg,#6366f1,#8b5cf6,#ec4899)}
.chatDau .av{width:44px;height:44px;border-radius:14px;background:rgba(255,255,255,.22);display:grid;place-items:center;font-size:24px}
.chatDau small{display:block;opacity:.9;font-size:12px}
.chatDau button{margin-left:auto;border:0;background:rgba(255,255,255,.2);color:#fff;width:34px;height:34px;border-radius:10px;cursor:pointer;font-size:16px}
#chatThan{flex:1;overflow-y:auto;padding:16px;background:#f5f7ff;display:flex;flex-direction:column;gap:10px}
.tin{max-width:86%;padding:11px 14px;border-radius:18px;line-height:1.6;font-size:14.5px;word-wrap:break-word;animation:hien .25s ease}
.tin.user{align-self:flex-end;color:#fff;background:linear-gradient(135deg,#6366f1,#8b5cf6);border-bottom-right-radius:6px}
.tin.bot{align-self:flex-start;background:#fff;border:1px solid var(--vien);border-bottom-left-radius:6px}
.tin li{margin:3px 0 3px 18px}.tin pre{background:#1e293b;color:#e2e8f0;padding:10px;border-radius:10px;overflow-x:auto;white-space:pre-wrap}
.tin code{background:#eef2ff;color:#4338ca;padding:1px 6px;border-radius:5px}
.tin .h{display:block;color:var(--p);margin-top:4px}
.go{display:inline-flex;gap:4px}.go i{width:8px;height:8px;border-radius:50%;background:#a5b4fc;animation:nhay2 1s infinite}
.go i:nth-child(2){animation-delay:.15s}.go i:nth-child(3){animation-delay:.3s}
@keyframes nhay2{50%{transform:translateY(-6px);background:var(--p)}}
#chatGoiY{display:flex;gap:6px;padding:8px 12px 0;overflow-x:auto;background:#fff}
#chatGoiY button{flex:none;border:1px solid #c7d2fe;background:#eef2ff;color:var(--p);border-radius:999px;padding:6px 12px;font:600 12.5px 'Be Vietnam Pro',sans-serif;cursor:pointer}
#chatForm{display:flex;gap:8px;padding:12px;background:#fff;border-top:1px solid var(--vien)}
#chatNhap{flex:1;resize:none;border:2px solid var(--vien);border-radius:14px;padding:10px 12px;font-size:14.5px;font-family:inherit;outline:0;max-height:110px}
#chatNhap:focus{border-color:var(--p)}
#chatForm button{border:0;width:46px;border-radius:14px;color:#fff;font-size:18px;cursor:pointer;background:linear-gradient(135deg,#6366f1,#ec4899)}
.nut.nho{padding:7px 14px;font-size:13px;margin-top:10px}
@media(max-width:600px){#chatHop{right:0;bottom:0;width:100vw;max-width:100vw;height:100vh;max-height:100vh;border-radius:0}#chatNut span{display:none}}
@media(max-width:600px){.hero{padding:34px 20px}.bar{top:58px}}
</style></head><body>
<canvas id="phao"></canvas>
<nav><div class="nav">
  <span class="logo">🎓 ÔnThi10</span>
  <button class="tab on" data-t="home">🏠 Trang chủ</button>
  <button class="tab" data-t="lythuyet">📚 Lý thuyết</button>
  <button class="tab" data-t="luyende">📝 Luyện đề</button>
  <button class="tab" data-t="nghe">🎧 Luyện nghe</button>
  <button class="tab" data-t="noi">🎤 Luyện nói</button>
  <button class="tab" onclick="moChat()">🤖 Trợ lý AI</button>
</div></nav>

<div class="wrap">
<!-- ===================== TRANG CHỦ ===================== -->
<section class="trang on" id="home">
  <div class="hero">
    <span class="bong" style="width:220px;height:220px;right:-40px;top:-50px"></span>
    <span class="bong" style="width:120px;height:120px;right:160px;bottom:-30px;animation-delay:2s"></span>
    <span class="bong" style="width:70px;height:70px;right:60px;bottom:40px;animation-delay:4s"></span>
    <h1>Chinh phục kỳ thi<br>vào lớp 10 🚀</h1>
    <p>Học lý thuyết trọng tâm, luyện đề có chấm điểm, luyện nghe và nói tiếng Anh. Tất cả trong một trang web!</p>
    <button class="nut" onclick="moTab('luyende')">Bắt đầu luyện đề →</button>
    <div class="dem" id="demNguoc"></div>
  </div>

  <div class="thongke">
    <div class="the"><b id="tkBai">0</b>Bài đã làm</div>
    <div class="the"><b id="tkTB">0</b>Điểm trung bình</div>
    <div class="the"><b id="tkCao">0</b>Điểm cao nhất</div>
    <div class="the"><b id="tkNoi">0</b>Câu đã luyện nói</div>
  </div>

  <h2 class="tt">Khám phá</h2><p class="phu">Chọn một mục để bắt đầu ôn tập</p>
  <div class="luoi">
    <div class="the mon" onclick="moTab('lythuyet','toan')"><div class="ic" style="background:#e0e7ff">📐</div><h3>Toán</h3><p>Căn thức, hàm số, phương trình bậc hai, Vi-ét, hình học</p></div>
    <div class="the mon" onclick="moTab('lythuyet','van')"><div class="ic" style="background:#fce7f3">📖</div><h3>Ngữ văn</h3><p>Biện pháp tu từ, đọc hiểu, dàn ý nghị luận</p></div>
    <div class="the mon" onclick="moTab('lythuyet','anh')"><div class="ic" style="background:#d1fae5">🇬🇧</div><h3>Tiếng Anh</h3><p>Ngữ pháp trọng tâm, phát âm, cấu trúc câu</p></div>
    <div class="the mon" onclick="moTab('nghe')"><div class="ic" style="background:#fef3c7">🎧</div><h3>Luyện nghe</h3><p>Nghe đoạn hội thoại, trả lời câu hỏi, chép chính tả</p></div>
    <div class="the mon" onclick="moTab('noi')"><div class="ic" style="background:#ffe4e6">🎤</div><h3>Luyện nói</h3><p>Đọc to, máy chấm phát âm từng từ</p></div>
    <div class="the mon" onclick="moChat()"><div class="ic" style="background:#ede9fe">🤖</div><h3>Trợ lý AI</h3><p>Hỏi bài, giải toán từng bước, sửa văn, giải thích ngữ pháp</p></div>
  </div>

  <div class="the" style="margin-top:22px"><h3 style="margin-top:0">📊 Lịch sử làm bài</h3><div id="lichSu" style="color:var(--mo)">Chưa có bài làm nào.</div></div>
</section>

<!-- ===================== LÝ THUYẾT ===================== -->
<section class="trang" id="lythuyet">
  <h2 class="tt">📚 Lý thuyết trọng tâm</h2><p class="phu">Bấm vào từng chuyên đề để xem chi tiết</p>
  <div class="monTab" id="ltTab"></div>
  <input class="timkiem" id="ltTim" placeholder="🔍 Tìm chuyên đề... (vd: Vi-ét, bị động, tu từ)">
  <div id="ltDs"></div>
</section>

<!-- ===================== LUYỆN ĐỀ ===================== -->
<section class="trang" id="luyende">
  <div id="deChon">
    <h2 class="tt">📝 Luyện đề trắc nghiệm</h2><p class="phu">Ưu tiên bốc câu chưa làm và đảo thứ tự câu hỏi mỗi lần làm đề. Hết giờ sẽ tự nộp bài.</p>
    <div class="luoi" id="dsMon"></div>
  </div>
  <div id="deLam" class="an">
    <div class="bar"><b id="tenMon"></b><div class="tien"><div id="tienDo"></div></div><span id="daLam" class="chip"></span><span class="gio" id="gio"></span>
    <button type="button" class="nut phu2 nho" style="margin-top:0" onclick="resetCauDaLam()">🔄 Đặt lại câu đã làm</button></div>
    <div id="dsCau"></div>
    <div style="text-align:center;margin-top:10px"><button class="nut" onclick="nopBai()">📮 Nộp bài</button></div>
  </div>
  <div id="deKq" class="an">
    <div class="the" style="text-align:center">
      <h2 id="kqMon" style="margin:0"></h2>
      <div class="vong" id="kqVong"><div id="kqDiem"></div></div>
      <p id="kqNx" style="font-size:18px;font-weight:600"></p>
      <div class="dk"><button class="nut" onclick="batDau(monHT)">🔁 Làm lại</button><button class="nut phu2" onclick="veChonDe()">📋 Chọn môn khác</button></div>
    </div>
    <h3>Đáp án & lời giải</h3><div id="kqCt"></div>
  </div>
</section>

<!-- ===================== LUYỆN NGHE ===================== -->
<section class="trang" id="nghe">
  <h2 class="tt">🎧 Luyện nghe tiếng Anh</h2><p class="phu">Bấm loa để nghe. Có thể chỉnh tốc độ và nghe lại nhiều lần.</p>
  <div class="monTab">
    <button class="nut" id="ngheTab1" onclick="cheDoNghe(1)">💬 Nghe & trả lời</button>
    <button class="nut phu2" id="ngheTab2" onclick="cheDoNghe(2)">✍️ Nghe & chép chính tả</button>
  </div>
  <div class="dk the" style="padding:12px;margin-bottom:16px">
    <label>Tốc độ: <select id="tocDo"><option value="0.7">🐢 Chậm</option><option value="0.9" selected>🙂 Vừa</option><option value="1.1">🐇 Nhanh</option></select></label>
    <label>Giọng: <select id="giong"></select></label>
  </div>

  <div id="nghe1">
    <div class="dk" id="dsBaiNghe" style="justify-content:flex-start"></div>
    <div class="the" style="text-align:center;margin-top:10px">
      <h3 id="ngheTen" style="margin:0"></h3><span class="chip" id="ngheMuc"></span>
      <button class="loa" id="loa1" onclick="docBai()">🔊</button>
      <div class="song" id="song1"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
      <div class="dk"><button class="nut phu2" onclick="dungDoc()">⏹ Dừng</button>
      <button class="nut phu2" onclick="hienLoi()">📄 Hiện / ẩn lời bài nghe</button></div>
      <p id="loiBai" class="an" style="text-align:left;background:#f5f7ff;padding:14px;border-radius:12px;line-height:1.7"></p>
    </div>
    <div id="ngheCau" style="margin-top:16px"></div>
    <div style="text-align:center"><button class="nut" onclick="chamNghe()">✅ Kiểm tra đáp án</button></div>
    <p id="ngheKq" style="text-align:center;font-size:20px;font-weight:700"></p>
  </div>

  <div id="nghe2" class="an">
    <div class="the" style="text-align:center">
      <span class="chip" id="chepSo"></span>
      <button class="loa" id="loa2" onclick="docChep()">🔊</button>
      <div class="song" id="song2"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
      <input type="text" id="chepNhap" placeholder="Gõ lại câu bạn nghe được rồi nhấn Enter..." autocomplete="off">
      <div class="dk" style="margin-top:14px"><button class="nut" onclick="kiemTraChep()">✅ Kiểm tra</button>
      <button class="nut phu2" onclick="cauChep(1)">Câu tiếp ➜</button></div>
      <div id="chepKq" style="margin-top:12px"></div>
    </div>
  </div>
</section>

<!-- ===================== LUYỆN NÓI ===================== -->
<section class="trang" id="noi">
  <h2 class="tt">🎤 Luyện nói tiếng Anh</h2><p class="phu">Nghe mẫu → bấm micro → đọc to. Máy sẽ chấm điểm và tô màu từng từ.</p>
  <div class="bao an" id="noiBao">⚠️ Trình duyệt này chưa hỗ trợ nhận diện giọng nói. Hãy mở web bằng <b>Google Chrome</b> hoặc <b>Microsoft Edge</b> (cần Internet và cho phép micro).</div>
  <div class="monTab" id="noiTab"></div>
  <div class="the" style="text-align:center">
    <span class="chip" id="noiSo"></span>
    <div class="cauNoi" id="cauNoi"></div>
    <div class="dk"><button class="nut phu2" onclick="noi(cauNoiHT)">🔊 Nghe mẫu</button>
    <button class="nut phu2" onclick="noi(cauNoiHT,0.6)">🐢 Nghe chậm</button></div>
    <button class="mic" id="mic" onclick="batMic()" style="margin-top:14px">🎙️</button>
    <p id="noiTrangThai" style="color:var(--mo)">Bấm micro và đọc to câu trên</p>
    <div id="noiKq"></div>
    <div class="dk" style="margin-top:10px"><button class="nut phu2" onclick="cauNoi(-1)">⬅ Câu trước</button>
    <button class="nut" onclick="cauNoi(1)">Câu tiếp ➜</button></div>
  </div>
  <div class="the" style="margin-top:18px"><h3 style="margin-top:0">💡 Mẹo luyện nói</h3>
  <ul style="line-height:1.8;margin:0"><li>Nghe mẫu 2–3 lần, chú ý trọng âm và ngữ điệu.</li>
  <li>Đọc to, rõ ràng, tốc độ vừa phải, đứng gần micro.</li>
  <li>Từ bị tô đỏ là từ máy chưa nghe rõ — hãy luyện riêng từ đó.</li>
  <li>Phát âm rõ âm cuối: /s/, /t/, /d/, /ed/.</li></ul></div>
</section>
</div>
<button id="chatNut" onclick="moChat()">🤖<span>Hỏi trợ lý AI</span></button>
<div id="chatHop" class="an">
  <div class="chatDau"><div class="av">🤖</div><div><b>Thầy Cô AI</b><small id="chatCheDo">Trợ lý học tập</small></div>
  <button onclick="xoaChat()" title="Cuộc trò chuyện mới" style="margin-left:auto">🗑</button><button onclick="dongChat()" style="margin-left:6px">✕</button></div>
  <div id="chatThan"></div>
  <div id="chatGoiY"></div>
  <form id="chatForm"><textarea id="chatNhap" rows="1" placeholder="Hỏi bài Toán, Văn, Anh... (Enter để gửi)"></textarea><button type="submit">➤</button></form>
</div>
<footer>🎓 ÔnThi10 · Web ôn thi vào lớp 10 chạy bằng Python · Chúc bạn thi tốt!</footer>

<script>
const NGAY_THI = "__NGAY_THI__";
const $ = id => document.getElementById(id);
const api = async (u,o) => (await fetch(u, Object.assign({cache:'no-store'}, o||{}))).json();
const MAU = {toan:'#e0e7ff', van:'#fce7f3', anh:'#d1fae5'};
function luu(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function doc(k,md){try{const v=JSON.parse(localStorage.getItem(k));return v??md}catch(e){return md}}

/* ---------- điều hướng ---------- */
document.querySelectorAll('.tab[data-t]').forEach(b=>b.onclick=()=>moTab(b.dataset.t));
function moTab(t,mon){
  document.querySelectorAll('.tab[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===t));
  document.querySelectorAll('.trang').forEach(s=>s.classList.toggle('on',s.id===t));
  if(t==='lythuyet'&&mon) chonMonLT(mon);
  if(t==='home') capNhatTK();
  speechSynthesis.cancel(); scrollTo({top:0,behavior:'smooth'});
}

/* ---------- đếm ngược ---------- */
function demNguoc(){
  let s=Math.max(0,(new Date(NGAY_THI+'T07:00:00')-new Date())/1000);
  const d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60),g=Math.floor(s%60);
  $('demNguoc').innerHTML=`<div><b>${d}</b><span>ngày</span></div><div><b>${h}</b><span>giờ</span></div><div><b>${m}</b><span>phút</span></div><div><b>${g}</b><span>giây</span></div><div style="text-align:left;background:none"><span>đến kỳ thi<br>${NGAY_THI.split('-').reverse().join('/')}</span></div>`;
}
setInterval(demNguoc,1000); demNguoc();

/* ---------- thống kê & lịch sử ---------- */
function capNhatTK(){
  const ls=doc('ls10',[]);
  $('tkBai').textContent=ls.length;
  $('tkTB').textContent=ls.length?(ls.reduce((a,x)=>a+x.diem,0)/ls.length).toFixed(1):0;
  $('tkCao').textContent=ls.length?Math.max(...ls.map(x=>x.diem)):0;
  $('tkNoi').textContent=doc('soNoi',0);
  if(ls.length) $('lichSu').innerHTML='<table class="bang"><tr><th>Môn</th><th>Điểm</th><th>Thời gian</th></tr>'+
    ls.slice(0,10).map(x=>`<tr><td>${x.mon}</td><td><b style="color:${x.diem>=8?'#10b981':x.diem>=5?'#f59e0b':'#ef4444'}">${x.diem}</b></td><td>${x.luc}</td></tr>`).join('')+'</table>';
}

/* ================= LÝ THUYẾT ================= */
let LT={}, monLT='toan', dsLT=[];
const TENMON={toan:'📐 Toán',van:'📖 Ngữ văn',anh:'🇬🇧 Tiếng Anh'};
async function taiLT(){
  LT=await api('/api/lythuyet');
  $('ltTab').innerHTML=Object.keys(LT).map(k=>`<button class="nut phu2" data-m="${k}" onclick="chonMonLT('${k}')">${TENMON[k]}</button>`).join('');
  chonMonLT('toan');
}
function chonMonLT(m){
  monLT=m; $('ltTim').value='';
  document.querySelectorAll('#ltTab .nut').forEach(b=>b.classList.toggle('phu2',b.dataset.m!==m));
  veLT();
}
function veLT(){
  const q=$('ltTim').value.toLowerCase();
  const ds=dsLT=(LT[monLT]||[]).filter(x=>!q||(x.ten+x.noi_dung).toLowerCase().includes(q));
  $('ltDs').innerHTML=ds.length?ds.map((x,i)=>`<div class="the acc ${i===0&&!q?'mo':''}">
    <button onclick="this.parentElement.classList.toggle('mo')"><span class="so">${i+1}</span>${x.ten}<span class="mt">▼</span></button>
    <div class="nd">${x.noi_dung}<button class="nut phu2 nho" onclick="hoiLT(${i})">🤖 Hỏi AI thêm về chuyên đề này</button></div></div>`).join(''):'<p class="phu">Không tìm thấy chuyên đề phù hợp.</p>';
}
$('ltTim').oninput=veLT;

/* ================= LUYỆN ĐỀ ================= */
let monHT=null, de=[], dongHo=null, conLai=0, kqCuoi=[];
async function taiMon(){
  const ds=await api('/api/mon');
  $('dsMon').innerHTML=ds.map(m=>`<div class="the mon" onclick="batDau('${m.ma}')">
    <div class="ic" style="background:${MAU[m.ma]}">${m.icon}</div><h3>${m.ten}</h3>
    <p>${m.so_cau} câu · ${m.thoi_gian} phút</p><br><span class="chip">Bắt đầu làm bài →</span></div>`).join('');
}
function veChonDe(){clearInterval(dongHo);['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deChon'))}
function resetCauDaLam(){
  if(!monHT)return;
  luu('da_'+monHT,[]);
  batDau(monHT);
}
async function batDau(ma){
  clearInterval(dongHo);
  monHT=ma;
  const rawDa=doc('da_'+ma,[]);
  const da=Array.isArray(rawDa)?rawDa.filter(n=>Number.isInteger(n)&&n>=0):[];
  const d=await api('/api/de/'+ma+'?da='+da.join(',')+'&_='+Date.now());
  de=d.cau||[];
  const ids=de.map(c=>c.id);
  luu('da_'+ma, d.het_vong ? ids : [...new Set(da.concat(ids))]);
  const nhanVong = d.het_vong ? ' · vòng mới' : ` · còn ${d.con_lai} câu chưa làm`;
  $('tenMon').textContent=d.icon+' '+d.ten+nhanVong;
  $('dsCau').innerHTML=de.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="c${i}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#dsCau input').forEach(r=>r.onchange=()=>{
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked));
    tienDo();});
  tienDo();
  conLai=d.thoi_gian*60; gio();
  dongHo=setInterval(()=>{conLai--;gio();if(conLai<=0){nopBai();alert('⏰ Hết giờ! Bài đã được nộp tự động.')}},1000);
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deLam')); scrollTo(0,0);
}
function tienDo(){const n=document.querySelectorAll('#dsCau input:checked').length;
  $('tienDo').style.width=(de.length?(n/de.length*100):0)+'%'; $('daLam').textContent=`${n}/${de.length} câu`}
function gio(){const m=Math.floor(conLai/60),s=conLai%60;$('gio').textContent=`⏰ ${m}:${String(s).padStart(2,'0')}`}
async function nopBai(){
  clearInterval(dongHo);
  const tl=de.map((c,i)=>{const r=document.querySelector(`input[name=c${i}]:checked`);return{id:c.id,chon:r?+r.value:-1}});
  const kq=await api('/api/cham',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mon:monHT,tra_loi:tl})});
  $('kqMon').textContent='Kết quả môn '+kq.ten;
  $('kqDiem').textContent=kq.diem;
  const mau=kq.diem>=8?'#10b981':kq.diem>=5?'#f59e0b':'#ef4444';
  $('kqVong').style.background=`conic-gradient(${mau} ${kq.diem*36}deg,#e2e8f0 0)`;
  $('kqDiem').style.color=mau;
  $('kqNx').textContent=`Đúng ${kq.dung}/${kq.tong} câu — `+(kq.diem>=9?'Xuất sắc! 🏆':kq.diem>=7?'Khá tốt! 👍':kq.diem>=5?'Đạt, cần ôn thêm 📚':'Cố gắng hơn nhé 💪');
  kqCuoi=kq.chi_tiet;
  $('kqCt').innerHTML=kq.chi_tiet.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${c.hoi} ${c.chon===c.dap_an?'✅':'❌'}</h4>`+
    c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':(j===c.chon?'sai':'')}"><span class="kt">${'ABCD'[j]}</span>${l}</div>`).join('')+
    `<div class="giai">${c.chon===-1?'⚠️ Bạn chưa chọn đáp án. ':''}💡 ${c.giai}</div>
    <button class="nut phu2 nho" onclick="hoiCau(${i})">🤖 Nhờ AI giải thích kỹ hơn</button></div>`).join('');
  const ls=doc('ls10',[]); ls.unshift({mon:kq.ten,diem:kq.diem,luc:new Date().toLocaleString('vi-VN')}); luu('ls10',ls.slice(0,50));
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deKq')); scrollTo(0,0);
  if(kq.diem>=8) phaoHoa();
}

/* ================= GIỌNG ĐỌC (Text-to-Speech) ================= */
let dsGiong=[];
function taiGiong(){
  dsGiong=speechSynthesis.getVoices().filter(v=>v.lang.startsWith('en'));
  $('giong').innerHTML=dsGiong.map((v,i)=>`<option value="${i}">${v.name} (${v.lang})</option>`).join('')||'<option>Mặc định</option>';
  const us=dsGiong.findIndex(v=>v.lang==='en-US'); if(us>=0)$('giong').value=us;
}
speechSynthesis.onvoiceschanged=taiGiong; taiGiong();
function noi(text,toc,songId,loaId){
  speechSynthesis.cancel();
  const u=new SpeechSynthesisUtterance(text);
  u.lang='en-US'; u.rate=toc||+$('tocDo').value;
  const v=dsGiong[+$('giong').value]; if(v)u.voice=v;
  if(songId){$(songId).classList.add('chay');$(loaId).classList.add('dang');
    u.onend=u.onerror=()=>{$(songId).classList.remove('chay');$(loaId).classList.remove('dang')}}
  speechSynthesis.speak(u);
}
function dungDoc(){speechSynthesis.cancel();['song1','song2'].forEach(x=>$(x).classList.remove('chay'));['loa1','loa2'].forEach(x=>$(x).classList.remove('dang'))}

/* ================= LUYỆN NGHE ================= */
let BN=[], CHEP=[], baiHT=0, chepHT=0;
async function taiNghe(){
  const d=await api('/api/nghe'); BN=d.bai; CHEP=d.chep;
  $('dsBaiNghe').innerHTML=BN.map((b,i)=>`<button class="nut phu2" data-i="${i}" onclick="chonBai(${i})">Bài ${i+1}: ${b.tieu_de}</button>`).join('');
  chonBai(0); cauChep(0);
}
function cheDoNghe(n){$('nghe1').classList.toggle('an',n!==1);$('nghe2').classList.toggle('an',n!==2);
  $('ngheTab1').classList.toggle('phu2',n!==1);$('ngheTab2').classList.toggle('phu2',n!==2);dungDoc()}
function chonBai(i){
  baiHT=i; dungDoc(); const b=BN[i];
  document.querySelectorAll('#dsBaiNghe .nut').forEach(x=>x.classList.toggle('phu2',+x.dataset.i!==i));
  $('ngheTen').textContent=b.tieu_de; $('ngheMuc').textContent='Mức độ: '+b.muc_do;
  $('loiBai').textContent=b.doan; $('loiBai').classList.add('an'); $('ngheKq').textContent='';
  $('ngheCau').innerHTML=b.cau.map((c,k)=>`<div class="the q"><h4>${k+1}. ${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="n${k}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#ngheCau input').forEach(r=>r.onchange=()=>
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked)));
}
function docBai(){noi(BN[baiHT].doan,null,'song1','loa1')}
function hienLoi(){$('loiBai').classList.toggle('an')}
function chamNghe(){
  const b=BN[baiHT]; let d=0;
  b.cau.forEach((c,k)=>{
    const r=document.querySelector(`input[name=n${k}]:checked`), chon=r?+r.value:-1;
    if(chon===c.dap_an)d++;
    document.querySelectorAll(`input[name=n${k}]`).forEach((x,j)=>{const o=x.parentElement;o.classList.remove('chon');
      o.classList.toggle('dung',j===c.dap_an);o.classList.toggle('sai',j===chon&&chon!==c.dap_an)});
  });
  $('ngheKq').innerHTML=`🎯 Bạn đúng ${d}/${b.cau.length} câu ${d===b.cau.length?'— Tuyệt vời! 🎉':''}`;
  if(d===b.cau.length)phaoHoa();
}
function cauChep(buoc){
  chepHT=(chepHT+buoc+CHEP.length)%CHEP.length;
  $('chepSo').textContent=`Câu ${chepHT+1}/${CHEP.length}`; $('chepNhap').value=''; $('chepKq').innerHTML='';
}
function docChep(){noi(CHEP[chepHT],null,'song2','loa2')}
const chuan=s=>s.toLowerCase().replace(/[^a-z0-9' ]/g,' ').split(/\s+/).filter(Boolean);
function kiemTraChep(){
  const goc=CHEP[chepHT], a=chuan(goc), b=chuan($('chepNhap').value);
  const {khop,diem}=soSanh(a,b);
  $('chepKq').innerHTML=`<p><b>Đáp án:</b> ${a.map((w,i)=>`<span class="tu ${khop[i]?'d':'s'}">${w}</span>`).join('')}</p>
  <p style="font-size:20px;font-weight:700;color:${diem>=80?'#10b981':'#f59e0b'}">${diem}% chính xác ${diem===100?'🎉':''}</p>`;
  if(diem===100)phaoHoa();
}
$('chepNhap').addEventListener('keydown',e=>{if(e.key==='Enter')kiemTraChep()});

/* So khớp từ theo dãy con chung dài nhất (LCS) */
function soSanh(a,b){
  const n=a.length,m=b.length,L=Array.from({length:n+1},()=>Array(m+1).fill(0));
  for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)L[i][j]=a[i]===b[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
  const khop=Array(n).fill(false);let i=0,j=0;
  while(i<n&&j<m){if(a[i]===b[j]){khop[i]=true;i++;j++}else if(L[i+1][j]>=L[i][j+1])i++;else j++}
  const dung=khop.filter(Boolean).length, thua=Math.max(0,m-dung);
  return {khop,diem:Math.max(0,Math.round((dung-thua*0.25)/n*100))};
}

/* ================= LUYỆN NÓI ================= */
let BNOI={}, nhomNoi='', iNoi=0, cauNoiHT='', nhanDien=null, dangGhi=false;
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
async function taiNoi(){
  BNOI=await api('/api/noi');
  $('noiTab').innerHTML=Object.keys(BNOI).map(k=>`<button class="nut phu2" data-k="${k}" onclick="chonNhom('${k}')">${k} · ${BNOI[k].length} mục</button>`).join('');
  chonNhom(Object.keys(BNOI)[0]);
  if(!SR){$('noiBao').classList.remove('an');$('mic').disabled=true;$('mic').style.opacity=.4}
}
function chonNhom(k){nhomNoi=k;iNoi=0;document.querySelectorAll('#noiTab .nut').forEach(b=>b.classList.toggle('phu2',b.dataset.k!==k));cauNoi(0)}
function cauNoi(buoc){
  const ds=BNOI[nhomNoi]; iNoi=(iNoi+buoc+ds.length)%ds.length; cauNoiHT=ds[iNoi];
  $('cauNoi').textContent=cauNoiHT; $('noiSo').textContent=`${nhomNoi} · ${iNoi+1}/${ds.length}`;
  $('noiKq').innerHTML=''; $('noiTrangThai').textContent='Bấm micro và đọc to câu trên';
}
function batMic(){
  if(!SR)return;
  if(dangGhi){nhanDien.stop();return}
  speechSynthesis.cancel();
  nhanDien=new SR(); nhanDien.lang='en-US'; nhanDien.interimResults=true; nhanDien.maxAlternatives=3;
  let ketQua='';
  nhanDien.onstart=()=>{dangGhi=true;$('mic').classList.add('ghi');$('mic').textContent='⏹';$('noiTrangThai').textContent='🔴 Đang nghe... hãy đọc to'};
  nhanDien.onresult=e=>{ketQua=[...e.results].map(r=>r[0].transcript).join(' ');$('noiTrangThai').textContent='🗣️ '+ketQua};
  nhanDien.onerror=e=>{$('noiTrangThai').textContent=e.error==='not-allowed'?'❌ Bạn chưa cho phép dùng micro.':e.error==='no-speech'?'🤔 Không nghe thấy gì, thử lại nhé.':'❌ Lỗi: '+e.error+' (cần Internet)'};
  nhanDien.onend=()=>{dangGhi=false;$('mic').classList.remove('ghi');$('mic').textContent='🎙️';if(ketQua)chamNoi(ketQua)};
  nhanDien.start();
}
function chamNoi(noiDuoc){
  const a=chuan(cauNoiHT), {khop,diem}=soSanh(a,chuan(noiDuoc));
  const mau=diem>=85?'#10b981':diem>=60?'#f59e0b':'#ef4444';
  $('noiKq').innerHTML=`<div class="vong" style="width:130px;height:130px;background:conic-gradient(${mau} ${diem*3.6}deg,#e2e8f0 0)">
    <div style="width:104px;height:104px;font-size:30px;color:${mau}">${diem}</div></div>
    <p>${a.map((w,i)=>`<span class="tu ${khop[i]?'d':'s'}">${w}</span>`).join('')}</p>
    <p style="font-weight:700;font-size:18px">${diem>=85?'Phát âm rất tốt! 🌟':diem>=60?'Khá ổn, luyện thêm các từ màu đỏ nhé 👍':'Hãy nghe mẫu và thử lại 💪'}</p>
    <p style="color:var(--mo)">Máy nghe được: "<i>${noiDuoc}</i>"</p>`;
  $('noiTrangThai').textContent='';
  luu('soNoi',doc('soNoi',0)+1);
  if(diem>=85)phaoHoa();
}

/* ================= PHÁO HOA ================= */
function phaoHoa(){
  const c=$('phao'),x=c.getContext('2d');c.width=innerWidth;c.height=innerHeight;
  const mau=['#6366f1','#ec4899','#10b981','#f59e0b','#8b5cf6','#06b6d4'];
  const ht=Array.from({length:160},()=>({x:innerWidth/2,y:innerHeight/3,vx:(Math.random()-.5)*16,vy:Math.random()*-14-3,
    r:Math.random()*6+3,m:mau[Math.floor(Math.random()*mau.length)],g:Math.random()*360}));
  let t=0;(function ve(){x.clearRect(0,0,c.width,c.height);
    ht.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.4;p.vx*=.99;p.g+=8;x.save();x.translate(p.x,p.y);x.rotate(p.g*Math.PI/180);
      x.fillStyle=p.m;x.fillRect(-p.r/2,-p.r/2,p.r,p.r*1.6);x.restore()});
    if(++t<130)requestAnimationFrame(ve);else x.clearRect(0,0,c.width,c.height)})();
}

/* ================= TRỢ LÝ AI ================= */
let lichSuChat=doc('chat10',[]), dangGui=false;
const GOI_Y=['Giải phương trình x² − 5x + 6 = 0','Hệ thức Vi-ét dùng để làm gì?','Dàn ý đoạn văn nghị luận 200 chữ',
  'Phân biệt hiện tại hoàn thành và quá khứ đơn','Lập kế hoạch ôn thi trong 1 tháng','Cách làm câu hỏi biện pháp tu từ'];
function md(t){
  let h=t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  h=h.replace(/```\w*\n?([\s\S]*?)```/g,(m,c)=>'<pre>'+c.replace(/\n/g,'\u0001')+'</pre>');
  h=h.replace(/`([^`\n]+)`/g,'<code>$1</code>').replace(/\*\*(.+?)\*\*/g,'<b>$1</b>')
     .replace(/(^|[^*\w])[*_]([^*_\n]+)[*_](?=[^*\w]|$)/g,'$1<i>$2</i>')
     .replace(/^#{1,6} (.+)$/gm,'<span class="h">$1</span>')
     .replace(/^\s*[-*•] (.+)$/gm,'<li>$1</li>').replace(/^\s*(\d+)\. (.+)$/gm,'<li style="list-style:none"><b>$1.</b> $2</li>');
  return h.replace(/\n/g,'<br>').replace(/<\/li><br>/g,'</li>').replace(/<\/span><br>/g,'</span>').replace(/\u0001/g,'\n');
}
function themTin(vai,noiDung,laHtml){
  const d=document.createElement('div'); d.className='tin '+(vai==='user'?'user':'bot');
  if(laHtml)d.innerHTML=noiDung; else if(vai==='user')d.textContent=noiDung; else d.innerHTML=md(noiDung);
  $('chatThan').appendChild(d); $('chatThan').scrollTop=$('chatThan').scrollHeight; return d;
}
function veChat(){
  $('chatThan').innerHTML='';
  themTin('bot','Chào bạn! 👋 Mình là **Thầy Cô AI**, trợ lý ôn thi vào lớp 10.\nBạn có thể hỏi mình:\n- 📐 Giải bài **Toán** từng bước\n- 📖 Lập dàn ý, góp ý bài **Ngữ văn**\n- 🇬🇧 Giải thích ngữ pháp, sửa câu **Tiếng Anh**\nHãy chọn gợi ý bên dưới hoặc gõ câu hỏi nhé!');
  lichSuChat.forEach(m=>themTin(m.role,m.content));
  $('chatGoiY').innerHTML=GOI_Y.map(g=>`<button type="button">${g}</button>`).join('');
  document.querySelectorAll('#chatGoiY button').forEach(b=>b.onclick=()=>guiChat(b.textContent));
}
async function capNhatCheDo(){
  try{const r=await api('/api/chat/trangthai');
    $('chatCheDo').textContent=r.che_do==='ai'?'🟢 Đang dùng AI':'🟡 Chế độ offline (chưa bật AI)';
    $('chatCheDo').title=r.ly_do;}catch(e){}
}
function moChat(){ $('chatHop').classList.remove('an'); $('chatNut').classList.add('an'); setTimeout(()=>$('chatNhap').focus(),100) }
function dongChat(){ $('chatHop').classList.add('an'); $('chatNut').classList.remove('an') }
function xoaChat(){ lichSuChat=[]; luu('chat10',[]); veChat() }
async function guiChat(text){
  text=(text||'').trim(); if(!text||dangGui)return;
  moChat(); themTin('user',text); lichSuChat.push({role:'user',content:text});
  dangGui=true; const cho=themTin('bot','<span class="go"><i></i><i></i><i></i></span>',true);
  try{
    const r=await api('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({messages:lichSuChat.slice(-20)})});
    cho.innerHTML=md(r.reply); lichSuChat.push({role:'assistant',content:r.reply});
    luu('chat10',lichSuChat.slice(-40));
  }catch(e){ cho.innerHTML='❌ Không kết nối được máy chủ. Hãy kiểm tra cửa sổ Python còn đang chạy không.'; lichSuChat.pop() }
  dangGui=false; $('chatThan').scrollTop=$('chatThan').scrollHeight;
}
$('chatForm').onsubmit=e=>{e.preventDefault();const t=$('chatNhap').value;$('chatNhap').value='';$('chatNhap').style.height='';guiChat(t)};
$('chatNhap').addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();$('chatForm').requestSubmit()}});
$('chatNhap').addEventListener('input',function(){this.style.height='';this.style.height=Math.min(this.scrollHeight,110)+'px'});
function hoiLT(i){const x=dsLT[i];guiChat(`Giảng giải thêm cho mình về chuyên đề "${x.ten}" (môn ${TENMON[monLT].slice(3)}), kèm ví dụ minh họa và 1 bài tập tự luyện.`)}
function hoiCau(i){
  const c=kqCuoi[i], L='ABCD';
  guiChat(`Giải thích giúp mình câu này:\n"${c.hoi}"\n`+c.lua_chon.map((l,j)=>`${L[j]}. ${l}`).join('\n')+
    `\nMình ${c.chon===-1?'chưa chọn':'đã chọn '+L[c.chon]}, đáp án đúng là ${L[c.dap_an]}. Vì sao vậy?`);
}
veChat(); capNhatCheDo();

taiLT(); taiMon(); taiNghe(); taiNoi(); capNhatTK();
</script></body></html>"""

SO_CAU = 10  # số câu mỗi đề


def loai_cau_trung():
    for mon in CAU_HOI.values():
        thay, ds = set(), []
        for c in mon["cau"]:
            khoa = (c["hoi"].strip(), tuple(c["lua_chon"]))
            if khoa not in thay:
                thay.add(khoa)
                ds.append(c)
        mon["cau"] = ds


loai_cau_trung()


_HTML_BYTES = None
_HTML_GZIP = None


class XuLy(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def _chap_nhan_gzip(self):
        for phan in self.headers.get("Accept-Encoding", "").split(","):
            ten, *tham_so = phan.split(";")
            if ten.strip().lower() != "gzip":
                continue
            for t in tham_so:
                khoa, _, gia_tri = t.strip().partition("=")
                if khoa.lower() == "q":
                    try:
                        if float(gia_tri) == 0:
                            return False
                    except ValueError:
                        pass
            return True
        return False

    def gui_bytes(self, data, loai="application/json", ma=200, cookie=None,
                  cache="no-store", da_nen=None):
        da_nen_gzip = None
        if self._chap_nhan_gzip():
            if da_nen is not None:
                da_nen_gzip = da_nen
            elif len(data) >= 1024:
                da_nen_gzip = gzip.compress(data, compresslevel=1)
        if da_nen_gzip is not None:
            data = da_nen_gzip
        self.send_response(ma)
        self.send_header("Content-Type", loai + "; charset=utf-8")
        self.send_header("Cache-Control", cache)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Vary", "Accept-Encoding")
        if da_nen_gzip is not None:
            self.send_header("Content-Encoding", "gzip")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(data)

    def gui(self, noi_dung, loai="application/json", ma=200):
        self.gui_bytes(noi_dung.encode("utf-8"), loai=loai, ma=ma)

    def gui_json(self, obj, ma=200):
        self.gui(json.dumps(obj, ensure_ascii=False, separators=(",", ":")), ma=ma)

    def do_GET(self):
        p = urlparse(self.path).path
        if p in ("/", "/index.html"):
            data = _HTML_BYTES or HTML.replace("__NGAY_THI__", NGAY_THI).encode("utf-8")
            return self.gui_bytes(data, "text/html", cache="public, max-age=300", da_nen=_HTML_GZIP)
        elif p == "/api/lythuyet":
            self.gui_json(LY_THUYET)
        elif p == "/api/nghe":
            self.gui_json({"bai": BAI_NGHE, "chep": NGHE_CHEP})
        elif p == "/api/noi":
            self.gui_json(BAI_NOI)
        elif p == "/api/chat/trangthai":
            duoc, ly_do = co_ai()
            self.gui_json({"che_do": "ai" if duoc else "offline", "ly_do": ly_do})
        elif p == "/api/mon":
            self.gui_json([{"ma": k, "ten": v["ten"], "icon": v["icon"],
                            "so_cau": min(SO_CAU, len(v["cau"])), "thoi_gian": v["thoi_gian"]}
                           for k, v in CAU_HOI.items()])
        elif p.startswith("/api/de/"):
            ma = p.split("/")[-1]
            if ma not in CAU_HOI:
                return self.gui_json({"loi": "Không có môn này"}, 404)
            mon = CAU_HOI[ma]
            tong = len(mon["cau"])
            if tong == 0:
                return self.gui_json({"ten": mon["ten"], "icon": mon["icon"], "thoi_gian": mon["thoi_gian"],
                                      "cau": [], "het_vong": True, "con_lai": 0})
            so_lay = min(SO_CAU, tong)
            qs = parse_qs(urlparse(self.path).query)
            da_ra = {int(x) for x in qs.get("da", [""])[0].split(",")
                     if x.isdigit() and 0 <= int(x) < tong}
            chua = [i for i in range(tong) if i not in da_ra]
            random.shuffle(chua)
            het_vong = len(chua) < so_lay
            if het_vong:
                cu = [i for i in range(tong) if i not in set(chua)]
                random.shuffle(cu)
                chon = chua + cu[:so_lay - len(chua)]
                con_lai = max(0, tong - so_lay)
            else:
                chon = chua[:so_lay]
                con_lai = len(chua) - so_lay
            random.shuffle(chon)
            cau = [{"id": i, "hoi": mon["cau"][i]["hoi"], "lua_chon": mon["cau"][i]["lua_chon"]} for i in chon]
            self.gui_json({"ten": mon["ten"], "icon": mon["icon"], "thoi_gian": mon["thoi_gian"],
                           "cau": cau, "het_vong": het_vong, "con_lai": con_lai})
        else:
            self.gui_json({"loi": "Không tìm thấy"}, 404)

    def do_POST(self):
        do_dai = int(self.headers.get("Content-Length", 0))
        try:
            du_lieu = json.loads(self.rfile.read(do_dai).decode("utf-8"))
        except ValueError:
            return self.gui_json({"loi": "Dữ liệu không hợp lệ"}, 400)
        if self.path == "/api/chat":
            return self.gui_json(xu_ly_chat(du_lieu))
        if self.path != "/api/cham":
            return self.gui_json({"loi": "Không tìm thấy"}, 404)
        mon = CAU_HOI.get(du_lieu.get("mon"))
        if not mon:
            return self.gui_json({"loi": "Không có môn này"}, 400)
        dung, chi_tiet = 0, []
        ds_cau = mon["cau"]
        for tl in du_lieu.get("tra_loi", []):
            if not isinstance(tl, dict):
                continue
            try:
                idx = int(tl.get("id", -1))
                chon = int(tl.get("chon", -1))
            except (TypeError, ValueError):
                continue
            if idx < 0 or idx >= len(ds_cau):
                continue
            c = ds_cau[idx]
            if chon == c["dap_an"]:
                dung += 1
            chi_tiet.append({**c, "chon": chon})
        tong = len(chi_tiet) or 1
        self.gui_json({"ten": mon["ten"], "dung": dung, "tong": tong,
                       "diem": round(dung / tong * 10, 1), "chi_tiet": chi_tiet})

    def log_message(self, *args):
        pass

import hashlib
import hmac
import html
import io
import json
import os
import random
import re
import secrets
import threading
import time
import urllib.error
import urllib.request
from urllib.parse import urlparse, parse_qs, quote, unquote

# ==============================================================
# CẤU HÌNH — sửa ở đây
# ==============================================================
GOOGLE_CLIENT_ID = "29781379182-ejluhfjhnus4hnc7ujoj33cqe6lkm4i9.apps.googleusercontent.com"         # Dán "Client ID" của Google vào giữa hai dấu ngoặc kép (hoặc đặt biến môi trường GOOGLE_CLIENT_ID)
YEU_CAU_DANG_NHAP_AI = True   # True = phải đăng nhập mới được hỏi trợ lý AI (tránh người lạ dùng hết hạn mức khóa API của bạn)
GIOI_HAN_AI_MOI_GIO = 40      # Số tin nhắn AI tối đa mỗi tài khoản được gửi trong 1 giờ
SO_DE_MOI_LOAI = 6            # Mỗi loại đề (giữa kì, cuối kì...) của mỗi môn có bao nhiêu đề ôn luyện

DUONG_DAN = os.path.dirname(os.path.abspath(__file__))
THU_MUC_DU_LIEU = os.path.abspath(os.environ.get("ONTHI10_DATA_DIR", DUONG_DAN))
os.makedirs(THU_MUC_DU_LIEU, exist_ok=True)
FILE_TAI_KHOAN = os.path.join(THU_MUC_DU_LIEU, "tai_khoan.json")   # KHÔNG chia sẻ file này cho người khác
FILE_LOP_HOC = os.path.join(THU_MUC_DU_LIEU, "du_lieu_lop.json")
THU_MUC_DE_THI = os.path.join(DUONG_DAN, "de_thi")
THOI_HAN_PHIEN = 30 * 24 * 3600
KHOA_DONG_BO = ("ls10", "soNoi", "da_toan", "da_van", "da_anh", "chat10", "dt_best", "dongtu")


def google_client_id():
    return GOOGLE_CLIENT_ID or os.environ.get("GOOGLE_CLIENT_ID", "")


# ==============================================================
# 1. ĐỘNG TỪ BẤT QUY TẮC   (V1 | V2 | V3 | nghĩa)
# ==============================================================
_DONG_TU_TXT = """
arise|arose|arisen|xuất hiện, nảy sinh
awake|awoke|awoken|thức tỉnh, đánh thức
be|was/were|been|thì, là, ở, được
bear|bore|borne|chịu đựng, mang, sinh (con)
beat|beat|beaten|đánh, đập, đánh bại
become|became|become|trở nên, trở thành
begin|began|begun|bắt đầu
bend|bent|bent|uốn cong, cúi xuống
bet|bet|bet|đặt cược
bid|bid|bid|đặt giá, trả giá
bind|bound|bound|buộc, trói, ràng buộc
bite|bit|bitten|cắn
bleed|bled|bled|chảy máu
blow|blew|blown|thổi
break|broke|broken|làm vỡ, phá vỡ, làm hỏng
breed|bred|bred|nuôi, gây giống
bring|brought|brought|mang đến
broadcast|broadcast|broadcast|phát sóng
build|built|built|xây dựng
burn|burnt/burned|burnt/burned|đốt cháy
burst|burst|burst|nổ tung, vỡ
buy|bought|bought|mua
cast|cast|cast|ném, đúc, phân vai
catch|caught|caught|bắt, chụp, đón
choose|chose|chosen|chọn, lựa chọn
cling|clung|clung|bám chặt
come|came|come|đến
cost|cost|cost|có giá, tốn
creep|crept|crept|bò, trườn
cut|cut|cut|cắt
deal|dealt|dealt|giải quyết, xử lý
dig|dug|dug|đào
do|did|done|làm
draw|drew|drawn|vẽ, kéo
dream|dreamt/dreamed|dreamt/dreamed|mơ
drink|drank|drunk|uống
drive|drove|driven|lái xe
eat|ate|eaten|ăn
fall|fell|fallen|ngã, rơi, giảm
feed|fed|fed|cho ăn
feel|felt|felt|cảm thấy
fight|fought|fought|chiến đấu
find|found|found|tìm thấy
flee|fled|fled|chạy trốn
fly|flew|flown|bay
forbid|forbade|forbidden|cấm
forecast|forecast|forecast|dự báo
foresee|foresaw|foreseen|thấy trước, dự đoán
forget|forgot|forgotten|quên
forgive|forgave|forgiven|tha thứ
freeze|froze|frozen|đóng băng
get|got|got/gotten|nhận được, trở nên
give|gave|given|cho, tặng
go|went|gone|đi
grind|ground|ground|xay, nghiền
grow|grew|grown|mọc, lớn lên, trồng
hang|hung|hung|treo, móc
have|had|had|có
hear|heard|heard|nghe
hide|hid|hidden|giấu, trốn
hit|hit|hit|đánh, va vào
hold|held|held|cầm, nắm, tổ chức
hurt|hurt|hurt|làm đau, bị thương
keep|kept|kept|giữ
kneel|knelt|knelt|quỳ
know|knew|known|biết
lay|laid|laid|đặt, để, đẻ (trứng)
lead|led|led|dẫn đầu, dẫn dắt
lean|leant/leaned|leant/leaned|dựa, nghiêng
leap|leapt/leaped|leapt/leaped|nhảy vọt
learn|learnt/learned|learnt/learned|học
leave|left|left|rời đi, để lại
lend|lent|lent|cho mượn
let|let|let|cho phép, để cho
lie|lay|lain|nằm
light|lit|lit|thắp sáng, châm lửa
lose|lost|lost|mất, thua
make|made|made|làm, chế tạo
mean|meant|meant|có nghĩa là
meet|met|met|gặp
mistake|mistook|mistaken|nhầm lẫn
overcome|overcame|overcome|vượt qua
overtake|overtook|overtaken|vượt, bắt kịp
oversleep|overslept|overslept|ngủ quên
pay|paid|paid|trả tiền
prove|proved|proven/proved|chứng minh
put|put|put|đặt, để
quit|quit|quit|bỏ, từ bỏ
read|read|read|đọc (V2, V3 viết giống V1 nhưng đọc là /red/)
redo|redid|redone|làm lại
rewrite|rewrote|rewritten|viết lại
ride|rode|ridden|cưỡi, đi (xe đạp, xe máy)
ring|rang|rung|rung chuông, gọi điện
rise|rose|risen|mọc, tăng lên
run|ran|run|chạy
say|said|said|nói
see|saw|seen|nhìn thấy
seek|sought|sought|tìm kiếm
sell|sold|sold|bán
send|sent|sent|gửi
set|set|set|đặt, thiết lập
sew|sewed|sewn/sewed|may vá
shake|shook|shaken|lắc, rung
shed|shed|shed|rụng, rơi, đổ (nước mắt)
shine|shone|shone|chiếu sáng
shoot|shot|shot|bắn, sút
show|showed|shown/showed|chỉ, cho xem
shrink|shrank|shrunk|co lại
shut|shut|shut|đóng
sing|sang|sung|hát
sink|sank|sunk|chìm
sit|sat|sat|ngồi
sleep|slept|slept|ngủ
slide|slid|slid|trượt
smell|smelt/smelled|smelt/smelled|ngửi, có mùi
speak|spoke|spoken|nói
speed|sped|sped|tăng tốc, chạy nhanh
spell|spelt/spelled|spelt/spelled|đánh vần
spend|spent|spent|tiêu, dành (thời gian)
spill|spilt/spilled|spilt/spilled|làm đổ, tràn
spin|spun|spun|quay, xoay
spit|spat|spat|nhổ
split|split|split|chia, tách
spoil|spoilt/spoiled|spoilt/spoiled|làm hỏng, chiều hư
spread|spread|spread|lan truyền
spring|sprang|sprung|nhảy, bật
stand|stood|stood|đứng
steal|stole|stolen|ăn trộm
stick|stuck|stuck|dán, dính
sting|stung|stung|đốt, chích
strike|struck|struck|đánh, đình công
strive|strove|striven|cố gắng, nỗ lực
swear|swore|sworn|thề, chửi thề
sweep|swept|swept|quét
swim|swam|swum|bơi
swing|swung|swung|đu đưa
take|took|taken|lấy, mang, mất (thời gian)
teach|taught|taught|dạy
tear|tore|torn|xé, rách
tell|told|told|kể, bảo
think|thought|thought|nghĩ
throw|threw|thrown|ném
understand|understood|understood|hiểu
undertake|undertook|undertaken|đảm nhận
undo|undid|undone|tháo, hủy bỏ
upset|upset|upset|làm buồn, làm đổ
wake|woke|woken|thức dậy, đánh thức
wear|wore|worn|mặc, đeo
weave|wove|woven|dệt
weep|wept|wept|khóc
win|won|won|thắng
wind|wound|wound|quấn, lên dây
withdraw|withdrew|withdrawn|rút (tiền), rút lui
withstand|withstood|withstood|chịu đựng, chống lại
write|wrote|written|viết
abide|abode/abided|abode/abided|tuân thủ, trụ lại
alight|alit/alighted|alit/alighted|đáp xuống, bước xuống
babysit|babysat|babysat|trông trẻ
backslide|backslid|backslidden/backslid|sa ngã, quay lại thói xấu
befall|befell|befallen|xảy đến (thường là điều xấu)
beget|begot/begat|begotten/begot|sinh ra, gây ra
behold|beheld|beheld|ngắm nhìn, chiêm ngưỡng
bereave|bereft/bereaved|bereft/bereaved|làm mất mát, tước đoạt
beseech|besought/beseeched|besought/beseeched|khẩn cầu, nài nỉ
beset|beset|beset|vây quanh, quấy rầy
bespeak|bespoke|bespoken|chứng tỏ, đặt trước
bestride|bestrode|bestridden|cưỡi, bước qua
betake|betook|betaken|đi đến, tìm đến
bethink|bethought|bethought|nghĩ ra, nhớ ra
bide|bode/bided|bided|chờ đợi, ở lại
blend|blended/blent|blended/blent|pha trộn, hòa quyện
bless|blessed/blest|blessed/blest|ban phước, phù hộ
browbeat|browbeat|browbeaten|hăm dọa, bắt nạt
bust|busted/bust|busted/bust|phá sản, làm vỡ, bắt giữ
chide|chid/chided|chidden/chid/chided|mắng, trách mắng
clap|clapped/clapt|clapped/clapt|vỗ tay
cleave|cleft/clove/cleaved|cleft/cloven/cleaved|chẻ, bổ, gắn bó
clothe|clad/clothed|clad/clothed|mặc quần áo, bao phủ
countersink|countersank|countersunk|khoan lỗ loe
crow|crowed/crew|crowed|gáy (gà trống), reo hò
dare|dared/durst|dared|dám
disprove|disproved|disproved/disproven|bác bỏ, chứng minh sai
dive|dove/dived|dived/dove|lặn, lao xuống
dwell|dwelt/dwelled|dwelt/dwelled|ngụ, cư trú, suy ngẫm
fit|fit/fitted|fit/fitted|vừa vặn, lắp vừa
fling|flung|flung|quăng, ném mạnh
forbear|forbore|forborne|nhịn, kiềm chế
forego|forewent|foregone|bỏ qua, từ bỏ (trước)
foretell|foretold|foretold|tiên đoán, báo trước
forsake|forsook|forsaken|từ bỏ, ruồng bỏ
forswear|forswore|forsworn|thề bỏ, chối bỏ
frostbite|frostbit|frostbitten|bỏng lạnh, tê cóng
gainsay|gainsaid|gainsaid|phủ nhận, cãi lại
gild|gilded/gilt|gilded/gilt|mạ vàng
gird|girt/girded|girt/girded|thắt lưng, chuẩn bị
grave|graved|graven/graved|khắc, chạm khắc
hamstring|hamstrung|hamstrung|làm tê liệt, làm suy yếu
heave|heaved/hove|heaved/hove|nâng lên, thở dài, nôn
hew|hewed|hewn/hewed|đẽo, chặt, bổ
hoist|hoisted/hoist|hoisted/hoist|kéo lên, nâng lên
inlay|inlaid|inlaid|khảm, dát
input|input/inputted|input/inputted|nhập dữ liệu
inset|inset|inset|ghép vào, khảm vào
interbreed|interbred|interbred|lai giống
intercast|intercast|intercast|đúc xen kẽ
intercut|intercut|intercut|cắt xen kẽ
interlay|interlaid|interlaid|xếp xen kẽ
interplead|interpled/interpleaded|interpled/interpleaded|tranh tụng quyền sở hữu
interset|interset|interset|đặt xen kẽ
interweave|interwove/interweaved|interwoven/interweaved|đan xen, dệt xen
inweave|inwove/inweaved|inwoven/inweaved|dệt vào
ken|kenned/kent|kenned/kent|biết, nhận ra
knit|knit/knitted|knit/knitted|đan len, gắn kết
lade|laded|laden/laded|chất hàng, bốc hàng
lip-read|lip-read|lip-read|đọc khẩu hình
misbecome|misbecame|misbecome|không thích hợp, không xứng
miscast|miscast|miscast|chọn nhầm diễn viên
misdeal|misdealt|misdealt|chia bài sai
misdo|misdid|misdone|làm sai, làm hỏng
misfeed|misfed|misfed|cấp liệu sai
misgive|misgave|misgiven|làm lo ngại, nghi ngờ
mishit|mishit|mishit|đánh trượt, đánh hỏng
mislay|mislaid|mislaid|để lạc, để quên chỗ
mislead|misled|misled|làm lạc đường, lừa dối
misread|misread|misread|đọc sai, hiểu sai
missend|missent|missent|gửi nhầm
misset|misset|misset|đặt sai
misspeak|misspoke|misspoken|nói nhầm, lỡ lời
misspend|misspent|misspent|tiêu phí, lãng phí
misteach|mistaught|mistaught|dạy sai
mistell|mistold|mistold|kể sai
misthink|misthought|misthought|nghĩ sai
misunderstand|misunderstood|misunderstood|hiểu lầm
miswear|miswore|misworn|mặc sai cách, dùng mau hỏng
miswed|miswed/miswedded|miswed/miswedded|kết hôn không môn đăng hộ đối
miswrite|miswrote|miswritten|viết sai
mow|mowed|mown/mowed|cắt cỏ, gặt
outbid|outbid|outbid|trả giá cao hơn
outbreed|outbred|outbred|lai xa
outdo|outdid|outdone|làm giỏi hơn, vượt trội
outdraw|outdrew|outdrawn|rút nhanh hơn, thu hút hơn
outdrink|outdrank|outdrunk|uống nhiều hơn
outdrive|outdrove|outdriven|lái xe xa/nhanh hơn
outfight|outfought|outfought|chiến đấu giỏi hơn
outfly|outflew|outflown|bay xa/nhanh hơn
outgrow|outgrew|outgrown|lớn vượt, không còn vừa
outlay|outlaid|outlaid|chi tiền, đầu tư
outleap|outleapt/outleaped|outleapt/outleaped|nhảy xa/cao hơn
outlie|outlied|outlied|nói dối giỏi hơn
output|output/outputted|output/outputted|xuất dữ liệu, sản lượng
outride| outrode|outridden|cưỡi giỏi/nhanh hơn
outrun|outran|outrun|chạy nhanh hơn, vượt qua
outsell|outsold|outsold|bán chạy hơn
outshine|outshone|outshone|tỏa sáng hơn, lu mờ
outshoot|outshot|outshot|bắn/sút giỏi hơn
outsing|outsang|outsung|hát hay hơn
outsit|outsat|outsat|ngồi lâu hơn
outsleep|outslept|outslept|ngủ lâu hơn
outslide|outslid|outslid|trượt xa/nhanh hơn
outsmell|outsmelt/outsmelled|outsmelt/outsmelled|đánh hơi giỏi hơn
outspeak|outspoke|outspoken|nói nhiều/thẳng thắn hơn
outspeed|outsped|outsped|chạy nhanh hơn
outspend|outspent|outspent|chi tiêu nhiều hơn
outspin|outspun|outspun|quay nhanh hơn
outspring|outsprang|outsprung|nhảy nhanh hơn
outstand|outstood|outstood|nổi bật, tồn tại lâu hơn
outswear|outswore|outsworn|thề/chửi nhiều hơn
outswim|outswam|outswum|bơi nhanh hơn
outtake|outtook|outtaken|lấy ra, cảnh quay cắt
outtell|outtold|outtold|kể nhiều hơn
outthink|outthought|outthought|nghĩ thông minh hơn
outthrow|outhrew|outthrown|ném xa/mạnh hơn
outwear|outwore|outworn|bền hơn, làm mòn
outwind|outwound|outwound|quấn nhanh hơn
outwrite|outwrote|outwritten|viết nhiều/hay hơn
overbear|overbore|overborne|đè bẹp, lấn át
overbid|overbid|overbid|trả giá quá cao
overblow|overblew|overblown|thổi quá mạnh, thổi phồng
overbuild|overbuilt|overbuilt|xây dựng quá mức
overburn|overburnt/overburned|overburnt/overburned|đốt quá kỹ
overbuy|overbought|overbought|mua quá nhiều
overcast|overcast|overcast|u ám, vắt sổ
overcut|overcut|overcut|cắt quá nhiều
overdo|overdid|overdone|làm quá mức
overdraw|overdrew|overdrawn|rút quá số dư, vẽ quá mức
overdrink|overdrank|overdrunk|uống quá nhiều
overdrive|overdrove|overdriven|chạy quá tốc độ
overeat|overate|overeaten|ăn quá nhiều
overfall|overfell|overfallen|thác nước, tràn qua
overfeed|overfed|overfed|cho ăn quá nhiều
overfly|overflew|overflown|bay qua
overgrow|overgrew|overgrown|mọc um tùm, phát triển quá mức
overhang|overhung|overhung|nhô ra, treo lơ lửng
overhear|overheard|overheard|nghe lỏm, tình cờ nghe được
overlade|overladed|overladen|chất hàng quá nặng
overlay|overlaid|overlaid|phủ lên, lát lên
overleap|overleapt/overleaped|overleapt/overleaped|nhảy qua
overlie|overlay|overlain|nằm đè lên
overpay|overpaid|overpaid|trả quá nhiều tiền
override|overrode|overridden|bác bỏ, ghi đè, lấn át
overrun|overran|overrun|tràn ngập, chạy quá giới hạn
oversee|oversaw|overseen|giám sát, trông coi
oversell|oversold|oversold|bán quá số lượng có
overset|overset|overset|làm đảo lộn, làm đổ
oversew|oversewed|oversewn/oversewed|khâu vắt sổ
overshoot|overshot|overshot|vượt quá mục tiêu
overspend|overspent|overspent|chi tiêu vượt mức
overspread|overspread|overspread|trải rộng, phủ khắp
overthrow|overthrew|overthrown|lật đổ
overwind|overwound|overwound|lên dây cót quá chặt
overwrite|overwrote|overwritten|ghi đè
partake|partook|partaken|tham gia, chia sẻ
plead|pleaded/pled|pleaded/pled|biện hộ, nài nỉ
prebuild|prebuilt|prebuilt|xây dựng sẵn
predo|predid|predone|làm trước
premake|premade|premade|chế tạo sẵn
prepay|prepaid|prepaid|trả trước
preset|preset|preset|cài đặt trước
preshrink|preshrank|preshrunk|xử lý chống co rút
presplit|presplit|presplit|tách trước
proofread|proofread|proofread|đọc soát lỗi (bản in)
quick-freeze|quick-froze|quick-frozen|cấp đông nhanh
reawake|reawoke|reawaken|thức tỉnh lại
rebid|rebid|rebid|trả giá lại
rebind|rebound|rebound|đóng lại sách, buộc lại
rebroadcast|rebroadcast/rebroadcasted|rebroadcast/rebroadcasted|phát lại
rebuild|rebuilt|rebuilt|xây dựng lại
recast|recast|recast|đúc lại, phân vai lại
recut|recut|recut|cắt lại
redeal|redealt|redealt|chia lại (bài)
redraw|redrew|redrawn|vẽ lại
reeve|rove/reeved|rove/reeved|luồn dây qua lỗ
refall|refell|refallen|ngã lại, giảm lại
refit|refit/refitted|refit/refitted|trang bị lại, sửa lại
regrind|reground|reground|xay lại, mài lại
regrow|regrew|regrown|mọc lại
rehang|rehung|rehung|treo lại
rehear|reheard|reheard|nghe lại, xét xử lại
reknit|reknit/reknitted|reknit/reknitted|đan lại
relay|relaid|relaid|đặt lại, truyền lại
relearn|relearnt/relearned|relearnt/relearned|học lại
relight|relit/relighted|relit/relighted|thắp sáng lại
remake|remade|remade|làm lại, làm phim lại
rend|rent|rended|xé toạc, chia cắt
repay|repaid|repaid|hoàn trả, trả lại
reread|reread|reread|đọc lại
rerun|reran|rerun|chiếu lại, chạy lại
resell|resold|resold|bán lại
resend|resent|resent|gửi lại
reset|reset|reset|đặt lại
resew|resewed|resewn/resewed|may lại
resit|resat|resat|thi lại, ngồi lại
resleep|reslept|reslept|ngủ lại
"""

def _doc_dong_tu():
    ds = []
    for dong in _DONG_TU_TXT.strip().splitlines():
        dong = dong.strip()
        if not dong or dong.startswith("#"):
            continue
        v1, v2, v3, nghia = [x.strip() for x in dong.split("|")]
        ds.append({"v1": v1, "v2": v2, "v3": v3, "nghia": nghia})
    return ds


DONG_TU = _doc_dong_tu()


# ==============================================================
# 2. HỌC KÌ: gán học kì cho từng câu + sửa câu Toán bị xếp nhầm vào Ngữ văn
# ==============================================================
_RE_NHAN_HK = re.compile(r"^\s*Kì\s*([12])\s*[-–—:]\s*")
_RE_TOAN_LAC = re.compile(
    r"Δ|Viète|phương trình|parabol|y = ax²|hình trụ|hình nón|hình cầu|mặt cầu|"
    r"tứ giác nội tiếp|góc nội tiếp|Góc nội tiếp|Góc ở tâm|cung tròn|hình quạt|"
    r"đường kính vuông góc|tiếp tuyến", re.I)
_RE_HK1_LAC = re.compile(r"đường kính vuông góc|tiếp tuyến", re.I)


def _tach_nhan(hoi):
    """'Kì 1 - Nội dung' -> (1, 'Nội dung');  không có nhãn -> (0, 'Nội dung')."""
    m = _RE_NHAN_HK.match(hoi)
    if m:
        return int(m.group(1)), hoi[m.end():].strip()
    return 0, hoi.strip()


def _doan_hk_toan(hoi):
    """Câu Toán không ghi nhãn: đoán theo nội dung (căn, hệ pt, tam giác, đường thẳng = HK1)."""
    hk1 = "√" in hoi or "Hệ phương trình" in hoi or hoi.startswith(("Tam giác", "Đường thẳng", "Hàm số y = (m"))
    return 1 if hk1 else 2


def chuan_hoa_ngan_hang(ngan_hang):
    """Trả về (số câu chuyển từ Văn sang Toán, số câu trùng bị bỏ)."""
    chuyen = trung = 0
    if "van" in ngan_hang and "toan" in ngan_hang:
        van, toan = ngan_hang["van"]["cau"], ngan_hang["toan"]["cau"]
        da_co = {_tach_nhan(c["hoi"])[1].lower() for c in toan}
        giu = []
        for c in van:
            if _RE_TOAN_LAC.search(c["hoi"]):
                _, noi_dung = _tach_nhan(c["hoi"])
                if noi_dung.lower() in da_co:
                    trung += 1
                    continue
                c["hoi"] = ("Kì 1 - " if _RE_HK1_LAC.search(noi_dung) else "Kì 2 - ") + noi_dung
                toan.append(c)
                chuyen += 1
            else:
                giu.append(c)
        van[:] = giu
    for ma, mon in ngan_hang.items():
        for c in mon["cau"]:
            if "hk" in c:
                continue
            hk, noi_dung = _tach_nhan(c["hoi"])
            if not hk:
                hk = _doan_hk_toan(noi_dung) if ma == "toan" else 1
            c["hk"], c["hoi"] = hk, noi_dung
    return chuyen, trung


# ==============================================================
# 3. ĐỀ THI (đề ôn luyện tự ghép + đề thật nạp từ thư mục de_thi)
# ==============================================================
CAU_TRUC_DE = {
    "gk1": {"ten": "Giữa kì 1", "hk": 1, "so_cau": 20, "thoi_gian": 25},
    "ck1": {"ten": "Cuối kì 1", "hk": 1, "so_cau": 30, "thoi_gian": 40},
    "gk2": {"ten": "Giữa kì 2", "hk": 2, "so_cau": 20, "thoi_gian": 25},
    "ck2": {"ten": "Cuối kì 2", "hk": 2, "so_cau": 30, "thoi_gian": 40},
    "ts10": {"ten": "Tuyển sinh 10", "hk": 0, "so_cau": 40, "thoi_gian": 60},
}
# Đề giữa kì môn Toán chỉ lấy nửa đầu học kì (nhận diện bằng từ khóa)
_GIUA_KI_TOAN = {
    1: re.compile(r"√|căn|[Hh]ệ phương trình|hàm số|đường thẳng|hệ số góc|Góc tạo bởi|bậc nhất"),
    2: re.compile(r"x²|Vi-ét|Viète|nghiệm|parabol|Δ|phương trình"),
}
DE_THI = {}

MAU_DE_THI = """# ============ FILE MẪU — file nào bắt đầu bằng dấu _ sẽ bị bỏ qua ============
# Cách thêm đề thật:
#   1. Copy file này, đổi tên (KHÔNG bắt đầu bằng dấu _), ví dụ: ts10_toan_2025.txt
#   2. Sửa phần đầu (trước dòng ---) và chép các câu hỏi vào, mỗi câu theo mẫu bên dưới
#   3. Chạy lại web -> đề xuất hiện ở mục "Đề thi"
# Môn: toan | van | anh        Loại: gk1 | ck1 | gk2 | ck2 | ts10
# Mỗi câu có 4 đáp án A, B, C, D; dòng "Đáp án:" ghi chữ cái đúng; dòng "Giải:" có thể bỏ trống.
Tên: Đề tuyển sinh 10 môn Toán (đề mẫu để thử)
Môn: toan
Loại: ts10
Năm: 2025
Nguồn: Ghi nguồn đề ở đây (vd: Sở GD&ĐT ...)
Thời gian: 60
---
Câu 1. Giá trị của biểu thức √16 + √9 là:
A. 5
B. 7
C. 25
D. 12
Đáp án: B
Giải: √16 = 4, √9 = 3 nên 4 + 3 = 7.

Câu 2. Phương trình x² − 5x + 6 = 0 có tập nghiệm là:
A. {1; 6}
B. {−2; −3}
C. {2; 3}
D. {−1; 6}
Đáp án: C
Giải: Δ = 1 nên x = (5 ± 1) / 2, tức là x = 3 hoặc x = 2.
"""

_KHOA_DAU_DE = {"tên": "ten", "ten": "ten", "môn": "mon", "mon": "mon", "loại": "loai", "loai": "loai",
                "năm": "nam", "nam": "nam", "nguồn": "nguon", "nguon": "nguon",
                "thời gian": "thoi_gian", "thoi gian": "thoi_gian"}


def _doc_de_ngoai(duong_dan):
    """Đọc 1 file đề (.txt). Trả về (đề hoặc None, số câu bị bỏ vì thiếu đáp án)."""
    with open(duong_dan, encoding="utf-8-sig") as f:
        van_ban = f.read().replace("\r\n", "\n")
    phan = re.split(r"^---\s*$", van_ban, maxsplit=1, flags=re.M)
    if len(phan) < 2:
        return None, 0
    dau = {}
    for dong in phan[0].split("\n"):
        if dong.strip().startswith("#") or ":" not in dong:
            continue
        k, _, v = dong.partition(":")
        k = _KHOA_DAU_DE.get(k.strip().lower())
        if k:
            dau[k] = v.strip()
    cau, cur, truong = [], None, None
    for dong in phan[1].split("\n"):
        s = dong.strip()
        if not s:
            continue
        m = re.match(r"^Câu\s*\d+\s*[.:)]\s*(.*)$", s, re.I)
        if m:
            cur = {"hoi": m.group(1), "lua_chon": [], "dap_an": -1, "giai": "", "hk": 0}
            cau.append(cur)
            truong = "hoi"
            continue
        if cur is None:
            continue
        m = re.match(r"^([A-D])\s*[.)]\s*(.*)$", s)
        if m and len(cur["lua_chon"]) == "ABCD".index(m.group(1)):
            cur["lua_chon"].append(m.group(2))
            truong = "opt"
            continue
        m = re.match(r"^Đáp án\s*[:：]\s*([A-D])", s, re.I)
        if m:
            cur["dap_an"] = "ABCD".index(m.group(1).upper())
            truong = None
            continue
        m = re.match(r"^Giải(?: thích)?\s*[:：]\s*(.*)$", s, re.I)
        if m:
            cur["giai"] = m.group(1)
            truong = "giai"
            continue
        if truong == "hoi":
            cur["hoi"] += " " + s
        elif truong == "opt":
            cur["lua_chon"][-1] += " " + s
        elif truong == "giai":
            cur["giai"] += " " + s
    tot = []
    for c in cau:
        if len(c["lua_chon"]) >= 2 and 0 <= c["dap_an"] < len(c["lua_chon"]):
            c["hoi"] = html.escape(c["hoi"], quote=False)
            c["lua_chon"] = [html.escape(x, quote=False) for x in c["lua_chon"]]
            c["giai"] = html.escape(c["giai"], quote=False)
            tot.append(c)
    return ({"dau": dau, "cau": tot} if tot else None), len(cau) - len(tot)


def _chon_cau_on_luyen(ngan_hang, ma, loai):
    """Trả về danh sách SO_DE_MOI_LOAI đề (mỗi đề là list câu), cố định cho mỗi lần chạy."""
    ct = CAU_TRUC_DE[loai]
    n = ct["so_cau"]
    giua_ki = loai.startswith("gk")

    def pool(hk, can):
        ds = [c for c in ngan_hang[ma]["cau"] if c["hk"] == hk]
        if giua_ki and ma == "toan" and hk in _GIUA_KI_TOAN:
            loc = [c for c in ds if _GIUA_KI_TOAN[hk].search(c["hoi"])]
            if len(loc) >= can:
                ds = loc
        return ds

    if ct["hk"]:
        nguon = [(pool(ct["hk"], n), n)]
    else:
        nguon = [(pool(1, n // 2), n // 2), (pool(2, n - n // 2), n - n // 2)]
    co_so = []
    for i, (ds, can) in enumerate(nguon):
        ds = list(ds)
        random.Random("%s|%s|%d" % (ma, loai, i)).shuffle(ds)
        co_so.append((ds, min(can, len(ds))))
    ket_qua = []
    for k in range(SO_DE_MOI_LOAI):
        de = []
        for ds, can in co_so:
            de += [ds[(k * can + i) % len(ds)] for i in range(can)] if ds else []
        if len(de) < 5:
            continue
        random.Random("%s|%s|de%d" % (ma, loai, k)).shuffle(de)
        ket_qua.append(de)
    return ket_qua


def xay_dung_de_thi(ngan_hang):
    """Dựng DE_THI. Trả về (số đề ôn luyện, số đề thật, danh sách cảnh báo)."""
    DE_THI.clear()
    canh_bao = []
    for loai, ct in CAU_TRUC_DE.items():
        for ma, mon in ngan_hang.items():
            for k, cau in enumerate(_chon_cau_on_luyen(ngan_hang, ma, loai)):
                de_id = "%s-%s-%d" % (loai, ma, k + 1)
                DE_THI[de_id] = {
                    "id": de_id, "ten": "%s 9 · %s · Đề số %d" % (mon["ten"], ct["ten"], k + 1),
                    "mon": ma, "mon_ten": mon["ten"], "icon": mon["icon"], "loai": loai, "loai_ten": ct["ten"],
                    "nam": "", "nguon": "Ghép từ ngân hàng câu hỏi", "that": False,
                    "thoi_gian": ct["thoi_gian"], "cau": cau}
    so_on = len(DE_THI)
    so_ngoai = 0
    try:
        moi_tao = not os.path.isdir(THU_MUC_DE_THI)
        os.makedirs(THU_MUC_DE_THI, exist_ok=True)
        if moi_tao:
            with open(os.path.join(THU_MUC_DE_THI, "_mau_de_thi.txt"), "w", encoding="utf-8") as f:
                f.write(MAU_DE_THI)
        for ten_file in sorted(os.listdir(THU_MUC_DE_THI)):
            if ten_file.startswith("_") or not ten_file.lower().endswith(".txt"):
                continue
            try:
                de, bo = _doc_de_ngoai(os.path.join(THU_MUC_DE_THI, ten_file))
            except Exception as e:
                canh_bao.append("%s: không đọc được (%s)" % (ten_file, e))
                continue
            if not de:
                canh_bao.append("%s: không có câu hỏi hợp lệ (kiểm tra dòng --- và đáp án)" % ten_file)
                continue
            if bo:
                canh_bao.append("%s: bỏ %d câu thiếu đáp án/đáp án sai định dạng" % (ten_file, bo))
            d = de["dau"]
            ma = d.get("mon", "").lower()
            loai = d.get("loai", "ts10").lower()
            if ma not in ngan_hang or loai not in CAU_TRUC_DE:
                canh_bao.append("%s: 'Môn' phải là toan/van/anh và 'Loại' là gk1/ck1/gk2/ck2/ts10" % ten_file)
                continue
            try:
                tg = int(re.sub(r"\D", "", d.get("thoi_gian", "")) or 45)
            except ValueError:
                tg = 45
            de_id = "ngoai-" + re.sub(r"[^0-9A-Za-z_-]+", "_", os.path.splitext(ten_file)[0])
            DE_THI[de_id] = {
                "id": de_id, "ten": html.escape(d.get("ten") or os.path.splitext(ten_file)[0], quote=False),
                "mon": ma, "mon_ten": ngan_hang[ma]["ten"], "icon": ngan_hang[ma]["icon"],
                "loai": loai, "loai_ten": CAU_TRUC_DE[loai]["ten"],
                "nam": html.escape(d.get("nam", ""), quote=False),
                "nguon": html.escape(d.get("nguon") or "Đề sưu tầm", quote=False), "that": True,
                "thoi_gian": tg, "cau": de["cau"]}
            so_ngoai += 1
    except OSError as e:
        canh_bao.append("Không tạo/đọc được thư mục de_thi: %s" % e)
    return so_on, so_ngoai, canh_bao


# ==============================================================
# 4. TÀI KHOẢN: đăng ký / đăng nhập / Google / đồng bộ tiến trình
# ==============================================================
_khoa_db = threading.Lock()
_DB = None
_RE_TEN_DN = re.compile(r"^[a-z0-9_.]{3,20}$")
_THU_SAI = {}
_DEM_AI = {}
_TLS = threading.local()


def _nap_db():
    global _DB
    if _DB is None:
        try:
            with open(FILE_TAI_KHOAN, encoding="utf-8") as f:
                _DB = json.load(f)
        except (OSError, ValueError):
            _DB = {}
        _DB.setdefault("users", {})
        _DB.setdefault("sessions", {})
        for nguoi in _DB["users"].values():
            if nguoi.get("vai_tro") not in ("hoc_sinh", "giao_vien", "quan_tri"):
                nguoi["vai_tro"] = "hoc_sinh"
        if not _DB.get("da_chuyen_vai_tro"):
            danh_sach = sorted(_DB["users"].values(), key=lambda x: x.get("tao_luc", 0))
            if danh_sach:
                danh_sach[0]["vai_tro"] = "quan_tri"
                _DB["da_chuyen_vai_tro"] = True
                _luu_db()
    return _DB


def _luu_db():
    tam = FILE_TAI_KHOAN + ".tmp"
    with open(tam, "w", encoding="utf-8") as f:
        json.dump(_DB, f, ensure_ascii=False)
    os.replace(tam, FILE_TAI_KHOAN)


def _bam_mk(mk):
    muoi = secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac("sha256", mk.encode("utf-8"), bytes.fromhex(muoi), 200000)
    return {"muoi": muoi, "bam": h.hex()}


def _dung_mk(mk, rec):
    if not rec:
        return False
    h = hashlib.pbkdf2_hmac("sha256", mk.encode("utf-8"), bytes.fromhex(rec["muoi"]), 200000)
    return hmac.compare_digest(h.hex(), rec["bam"])


def vai_tro(nguoi):
    if not nguoi:
        return ""
    ten = nguoi.get("ten_dn", "")
    if ten and ten in {x.strip() for x in os.environ.get("ONTHI10_QUAN_TRI", "").split(",") if x.strip()}:
        return "quan_tri"
    return nguoi.get("vai_tro", "hoc_sinh")


def cong_khai(u):
    g = u.get("google") or {}
    return {"id": u["id"], "ten": u["ten"], "ten_dn": u.get("ten_dn", ""), "email": g.get("email", ""),
            "anh": g.get("anh", ""), "co_google": bool(g), "co_mat_khau": bool(u.get("mk")),
            "vai_tro": vai_tro(u)}


def tao_phien(uid):
    token = secrets.token_urlsafe(32)
    with _khoa_db:
        db = _nap_db()
        bay_gio = time.time()
        for k in [k for k, v in db["sessions"].items() if v["het_han"] < bay_gio]:
            del db["sessions"][k]
        db["sessions"][hashlib.sha256(token.encode()).hexdigest()] = {"uid": uid, "het_han": bay_gio + THOI_HAN_PHIEN}
        _luu_db()
    return token


def huy_phien(token):
    if not token:
        return
    with _khoa_db:
        _nap_db()["sessions"].pop(hashlib.sha256(token.encode()).hexdigest(), None)
        _luu_db()


def nguoi_tu_token(token):
    if not token:
        return None
    with _khoa_db:
        db = _nap_db()
        s = db["sessions"].get(hashlib.sha256(token.encode()).hexdigest())
        if not s or s["het_han"] < time.time():
            return None
        return db["users"].get(s["uid"])


def dang_ky(ten_dn, ten, mk):
    ten_dn = (ten_dn or "").strip().lower()
    ten = re.sub(r"\s+", " ", (ten or "").strip())[:30] or ten_dn
    mk = mk or ""
    if not _RE_TEN_DN.match(ten_dn):
        return None, "Tên đăng nhập gồm 3–20 ký tự: chữ thường không dấu, số, dấu _ hoặc dấu chấm."
    if len(mk) < 6:
        return None, "Mật khẩu cần có ít nhất 6 ký tự."
    if len(mk) > 100:
        return None, "Mật khẩu quá dài (tối đa 100 ký tự)."
    with _khoa_db:
        db = _nap_db()
        if any(u.get("ten_dn") == ten_dn for u in db["users"].values()):
            return None, "Tên đăng nhập này đã có người dùng, hãy chọn tên khác."
        uid = secrets.token_hex(6)
        u = {"id": uid, "ten_dn": ten_dn, "ten": ten, "mk": _bam_mk(mk), "google": None,
             "tao_luc": int(time.time()), "du_lieu": {},
             "vai_tro": "quan_tri" if not db["users"] else "hoc_sinh"}
        db["users"][uid] = u
        _luu_db()
    return u, None


def dang_nhap(ten_dn, mk, ip):
    ten_dn = (ten_dn or "").strip().lower()
    khoa = (ip, ten_dn)
    gan_day = [t for t in _THU_SAI.get(khoa, []) if t > time.time() - 600]
    _THU_SAI[khoa] = gan_day
    if len(gan_day) >= 8:
        return None, "Bạn nhập sai nhiều lần liên tiếp. Hãy thử lại sau khoảng 10 phút."
    u = None
    if ten_dn:
        with _khoa_db:
            u = next((x for x in _nap_db()["users"].values() if x.get("ten_dn") == ten_dn), None)
    if u and _dung_mk(mk or "", u.get("mk")):
        _THU_SAI.pop(khoa, None)
        return u, None
    _THU_SAI.setdefault(khoa, []).append(time.time())
    return None, "Sai tên đăng nhập hoặc mật khẩu."


def xac_minh_google(credential):
    cid = google_client_id()
    if not cid:
        raise ValueError("Web chưa cấu hình GOOGLE_CLIENT_ID nên chưa dùng được đăng nhập Google.")
    if not credential or not isinstance(credential, str):
        raise ValueError("Không nhận được thông tin đăng nhập từ Google.")
    url = "https://oauth2.googleapis.com/tokeninfo?id_token=" + quote(credential, safe="")
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            info = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError:
        raise ValueError("Phiên đăng nhập Google không hợp lệ hoặc đã hết hạn, hãy thử lại.")
    except Exception:
        raise ValueError("Máy chủ không kết nối được tới Google (kiểm tra Internet).")
    if info.get("aud") != cid:
        raise ValueError("Client ID không khớp. Kiểm tra lại GOOGLE_CLIENT_ID trong ung_dung_thi_vao_10_hoan_chinh.py.")
    if info.get("iss") not in ("accounts.google.com", "https://accounts.google.com"):
        raise ValueError("Token Google không hợp lệ.")
    try:
        if int(info.get("exp", 0)) < time.time():
            raise ValueError("Phiên đăng nhập Google đã hết hạn, hãy thử lại.")
    except (TypeError, ValueError) as e:
        raise ValueError(str(e) or "Token Google không hợp lệ.")
    if str(info.get("email_verified", "")).lower() != "true":
        raise ValueError("Email Google này chưa được xác minh.")
    anh = info.get("picture", "")
    return {"sub": str(info.get("sub", "")), "email": info.get("email", ""),
            "ten": (info.get("name") or info.get("email") or "Bạn")[:30],
            "anh": anh if isinstance(anh, str) and anh.startswith("https://") else ""}


def dang_nhap_google(info):
    with _khoa_db:
        db = _nap_db()
        for u in db["users"].values():
            if (u.get("google") or {}).get("sub") == info["sub"]:
                u["google"].update(email=info["email"], anh=info["anh"])
                _luu_db()
                return u
        uid = secrets.token_hex(6)
        u = {"id": uid, "ten_dn": "", "ten": info["ten"], "mk": None,
             "google": {"sub": info["sub"], "email": info["email"], "anh": info["anh"]},
             "tao_luc": int(time.time()), "du_lieu": {},
             "vai_tro": "quan_tri" if not db["users"] else "hoc_sinh"}
        db["users"][uid] = u
        _luu_db()
        return u


def lien_ket_google(uid, info):
    with _khoa_db:
        db = _nap_db()
        for u in db["users"].values():
            if u["id"] != uid and (u.get("google") or {}).get("sub") == info["sub"]:
                return None, "Tài khoản Google này đã được liên kết với một tài khoản khác."
        u = db["users"].get(uid)
        if not u:
            return None, "Không tìm thấy tài khoản."
        u["google"] = {"sub": info["sub"], "email": info["email"], "anh": info["anh"]}
        _luu_db()
        return u, None


def huy_lien_ket_google(uid):
    with _khoa_db:
        u = _nap_db()["users"].get(uid)
        if not u:
            return None, "Không tìm thấy tài khoản."
        if not u.get("google"):
            return None, "Tài khoản này chưa liên kết với Google."
        if not u.get("mk"):
            return None, "Tài khoản này chỉ đăng nhập bằng Google nên chưa thể hủy liên kết."
        u["google"] = None
        _luu_db()
        return u, None


def luu_du_lieu(uid, du_lieu):
    if not isinstance(du_lieu, dict):
        return False
    sach = {k: v for k, v in du_lieu.items() if k in KHOA_DONG_BO}
    if len(json.dumps(sach, ensure_ascii=False)) > 800000:
        return False
    with _khoa_db:
        u = _nap_db()["users"].get(uid)
        if not u:
            return False
        u["du_lieu"] = sach
        u["luu_luc"] = int(time.time())
        _luu_db()
    return True


def _het_luot_ai(khoa):
    bay_gio = time.time()
    t = [x for x in _DEM_AI.get(khoa, []) if x > bay_gio - 3600]
    if len(t) >= GIOI_HAN_AI_MOI_GIO:
        _DEM_AI[khoa] = t
        return True
    t.append(bay_gio)
    _DEM_AI[khoa] = t
    return False


# ==============================================================
# 5. GẮN VÀO MÁY CHỦ CŨ
# ==============================================================
def _tra(self, obj, ma=200, cookie=None):
    data = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    self.gui_bytes(data, ma=ma, cookie=cookie)


def _lay_token(self):
    for phan in self.headers.get("Cookie", "").split(";"):
        k, _, v = phan.strip().partition("=")
        if k == "phien":
            return v
    return ""


def _cookie(self, token, xoa=False):
    s = "phien=%s; Path=/; HttpOnly; SameSite=Lax; Max-Age=%s" % ("" if xoa else token, 0 if xoa else THOI_HAN_PHIEN)
    if self.headers.get("X-Forwarded-Proto", "").lower() == "https" or "https" in self.headers.get("Cf-Visitor", ""):
        s += "; Secure"
    return s


def _xu_ly_get(self, g):
    p = urlparse(self.path).path
    nguoi = nguoi_tu_token(_lay_token(self))
    if p == "/api/cau-hinh":
        _tra(self, {"google_client_id": google_client_id()})
    elif p == "/api/me":
        _tra(self, {"dang_nhap": bool(nguoi), "nguoi_dung": cong_khai(nguoi) if nguoi else None})
    elif p == "/api/du-lieu":
        if not nguoi:
            _tra(self, {"loi": "Chưa đăng nhập"}, 401)
        else:
            _tra(self, {"du_lieu": nguoi.get("du_lieu", {}), "luu_luc": nguoi.get("luu_luc", 0)})
    elif p == "/api/chat/trangthai":
        duoc, ly_do = g["co_ai"]()
        _tra(self, {"che_do": "ai" if duoc else "offline", "ly_do": ly_do,
                    "can_dang_nhap": bool(duoc and YEU_CAU_DANG_NHAP_AI and not nguoi)})
    elif p == "/api/mon":
        ch, so_cau = g["CAU_HOI"], g["SO_CAU"]
        ds = []
        for k, v in ch.items():
            hk = {"1": [i for i, c in enumerate(v["cau"]) if c["hk"] == 1],
                  "2": [i for i, c in enumerate(v["cau"]) if c["hk"] == 2]}
            dang, don_vi = {}, {}
            for i, c in enumerate(v["cau"]):
                dang.setdefault(c.get("dang", ""), []).append(i)
                don_vi.setdefault(c.get("don_vi", ""), []).append(i)
            bang = {"toan": DANG_TOAN, "van": DANG_VAN, "anh": DANG_ANH}[k]
            ds.append({"ma": k, "ten": v["ten"], "icon": v["icon"], "so_cau": min(so_cau, len(v["cau"])),
                       "thoi_gian": v["thoi_gian"], "tong": len(v["cau"]), "hk": hk,
                       "dang": dang, "don_vi": don_vi,
                       "dang_ten": {code: bang[code][0] for code in dang if code in bang},
                       "dang_hk": {code: bang[code][1] for code in dang if code in bang},
                       "don_vi_ten": {code: _ten_don_vi(k, code) for code in don_vi}})
        _tra(self, ds)
    elif p.startswith("/api/de/"):
        _de_luyen_tap(self, g, p.split("/")[-1])
    elif p == "/api/dethi":
        ks = ("id", "ten", "mon", "mon_ten", "icon", "loai", "loai_ten", "nam", "nguon", "that", "thoi_gian")
        _tra(self, [dict({k: d[k] for k in ks}, so_cau=len(d["cau"])) for d in DE_THI.values()])
    elif p.startswith("/api/dethi/"):
        de = DE_THI.get(unquote(p[len("/api/dethi/"):]))
        if not de:
            _tra(self, {"loi": "Không có đề này"}, 404)
        else:
            _tra(self, {"id": de["id"], "ten": de["ten"], "thoi_gian": de["thoi_gian"],
                        "cau": [{"hoi": c["hoi"], "lua_chon": c["lua_chon"], "hk": c.get("hk", 0)} for c in de["cau"]]})
    elif p == "/api/dongtu":
        _tra(self, DONG_TU)
    else:
        return False
    return True


def _de_luyen_tap(self, g, ma):
    ch = g["CAU_HOI"]
    if ma not in ch:
        return _tra(self, {"loi": "Không có môn này"}, 404)
    mon = ch[ma]
    qs = parse_qs(urlparse(self.path).query)
    try:
        hk = int(qs.get("hk", ["0"])[0])
    except ValueError:
        hk = 0
    if hk not in (0, 1, 2):
        hk = 0
    dang = qs.get("dang", [""])[0].strip()
    don_vi = qs.get("don_vi", [""])[0].strip()
    bang = {"toan": DANG_TOAN, "van": DANG_VAN, "anh": DANG_ANH}[ma]
    if dang and dang not in bang:
        return _tra(self, {"loi": "Không có dạng bài này"}, 404)
    pool = [i for i, c in enumerate(mon["cau"])
            if (hk == 0 or c["hk"] == hk)
            and (not dang or c.get("dang") == dang)
            and (not don_vi or c.get("don_vi") == don_vi)]
    nhan = []
    if hk:
        nhan.append("Học kì %d" % hk)
    if dang:
        nhan.append(bang[dang][0])
    if don_vi:
        nhan.append(_ten_don_vi(ma, don_vi))
    khung = {"ten": mon["ten"], "icon": mon["icon"], "thoi_gian": mon["thoi_gian"],
             "nhan": " · ".join(nhan), "tong_pool": len(pool)}
    if not pool:
        return _tra(self, dict(khung, cau=[], het_vong=True, con_lai=0, pool_ids=[]))
    so_lay = min(g["SO_CAU"], len(pool))
    da_ra = {int(x) for x in qs.get("da", [""])[0].split(",") if x.isdigit()} & set(pool)
    chua = [i for i in pool if i not in da_ra]
    random.shuffle(chua)
    het_vong = len(chua) < so_lay
    if het_vong:
        cu = [i for i in pool if i not in set(chua)]
        random.shuffle(cu)
        chon = chua + cu[:so_lay - len(chua)]
        con_lai = max(0, len(pool) - so_lay)
    else:
        chon = chua[:so_lay]
        con_lai = len(chua) - so_lay
    random.shuffle(chon)
    cau = [{"id": i, "hoi": mon["cau"][i]["hoi"], "lua_chon": mon["cau"][i]["lua_chon"],
            "hk": mon["cau"][i]["hk"], "ten_dang": bang[mon["cau"][i].get("dang", "")][0],
            "ten_don_vi": _ten_don_vi(ma, mon["cau"][i].get("don_vi", ""))} for i in chon]
    _tra(self, dict(khung, cau=cau, het_vong=het_vong, con_lai=con_lai, pool_ids=pool))


_ROUTE_POST = {"/api/dang-ky", "/api/dang-nhap", "/api/dang-nhap-google", "/api/lien-ket-google",
               "/api/huy-lien-ket-google", "/api/dang-xuat", "/api/du-lieu", "/api/dethi/cham"}


def _xu_ly_post(self, g):
    try:
        do_dai = int(self.headers.get("Content-Length", 0))
    except ValueError:
        do_dai = 0
    if do_dai > 3000000:
        _tra(self, {"loi": "Dữ liệu quá lớn"}, 413)
        return True
    tho = self.rfile.read(do_dai) if do_dai > 0 else b""
    p = self.path.split("?")[0]
    token = _lay_token(self)
    nguoi = nguoi_tu_token(token)
    _TLS.nguoi = nguoi
    if p not in _ROUTE_POST:
        self.rfile = io.BytesIO(tho)
        return False
    try:
        du_lieu = json.loads(tho.decode("utf-8"))
        if not isinstance(du_lieu, dict):
            raise ValueError
    except ValueError:
        _tra(self, {"loi": "Dữ liệu không hợp lệ"}, 400)
        return True

    def vao_phien(u):
        _tra(self, {"ok": True, "nguoi_dung": cong_khai(u)}, cookie=_cookie(self, tao_phien(u["id"])))

    if p in ("/api/dang-ky", "/api/dang-nhap"):
        if p == "/api/dang-ky":
            u, loi = dang_ky(du_lieu.get("ten_dn"), du_lieu.get("ten"), du_lieu.get("mat_khau"))
        else:
            u, loi = dang_nhap(du_lieu.get("ten_dn"), du_lieu.get("mat_khau"), self.client_address[0])
        if loi:
            _tra(self, {"loi": loi}, 400)
        else:
            vao_phien(u)
        return True
    if p in ("/api/dang-nhap-google", "/api/lien-ket-google"):
        try:
            info = xac_minh_google(du_lieu.get("credential"))
        except ValueError as e:
            _tra(self, {"loi": str(e)}, 400)
            return True
        if p == "/api/dang-nhap-google":
            vao_phien(dang_nhap_google(info))
            return True
        if not nguoi:
            _tra(self, {"loi": "Bạn cần đăng nhập trước"}, 401)
            return True
        u, loi = lien_ket_google(nguoi["id"], info)
        _tra(self, {"loi": loi} if loi else {"ok": True, "nguoi_dung": cong_khai(u)}, 400 if loi else 200)
        return True
    if p == "/api/dang-xuat":
        huy_phien(token)
        _tra(self, {"ok": True}, cookie=_cookie(self, "", xoa=True))
        return True
    if p == "/api/dethi/cham":
        de = DE_THI.get(str(du_lieu.get("id", "")))
        if not de:
            _tra(self, {"loi": "Không có đề này"}, 404)
            return True
        tl = du_lieu.get("tra_loi")
        tl = tl if isinstance(tl, list) else []
        dung, chi_tiet = 0, []
        for i, c in enumerate(de["cau"]):
            try:
                chon = int(tl[i]) if i < len(tl) else -1
            except (TypeError, ValueError):
                chon = -1
            if chon == c["dap_an"]:
                dung += 1
            chi_tiet.append(dict(c, chon=chon))
        tong = len(de["cau"]) or 1
        _tra(self, {"ten": de["ten"], "dung": dung, "tong": tong, "diem": round(dung / tong * 10, 1),
                    "chi_tiet": chi_tiet})
        return True
    if not nguoi:
        _tra(self, {"loi": "Bạn cần đăng nhập trước"}, 401)
        return True
    if p == "/api/du-lieu":
        ok = luu_du_lieu(nguoi["id"], du_lieu.get("du_lieu"))
        _tra(self, {"ok": True} if ok else {"loi": "Dữ liệu không hợp lệ hoặc quá lớn"}, 200 if ok else 400)
        return True
    if p == "/api/huy-lien-ket-google":
        u, loi = huy_lien_ket_google(nguoi["id"])
        _tra(self, {"loi": loi} if loi else {"ok": True, "nguoi_dung": cong_khai(u)}, 400 if loi else 200)
        return True
    return False


CSS_MO_RONG = r"""
/* ===== mo_rong: thanh điều hướng có nút tài khoản ===== */
.nav{overflow:visible}
.tabs{display:flex;gap:6px;overflow-x:auto;flex:1;min-width:0;scrollbar-width:none}
.tabs::-webkit-scrollbar{display:none}
.tabs>.tab:first-child{margin-left:auto}
.tab.dnNut{flex:none;background:linear-gradient(135deg,var(--hong),var(--p2));color:#fff;box-shadow:0 4px 12px rgba(236,72,153,.3)}
.tab.dnNut:hover{color:#fff;filter:brightness(1.07)}
.tab.tkNut{flex:none;display:flex;align-items:center;gap:8px;padding:4px 14px 4px 4px;border:1px solid var(--vien);background:#fff;color:var(--chu)}
.tab.tkNut:hover{background:#f5f7ff;color:var(--chu)}
.av{width:30px;height:30px;border-radius:50%;display:inline-grid;place-items:center;color:#fff;font-weight:800;font-size:14px;
background:linear-gradient(135deg,var(--p),var(--hong));flex:none;overflow:hidden}
.av img{width:100%;height:100%;object-fit:cover}
.chaoHero{display:inline-block;margin-bottom:12px;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.2);font-weight:700;font-size:14.5px}
.bao.info{background:#eef2ff;color:#3730a3;border-color:#c7d2fe}
.bao code,.ghd code{background:rgba(99,102,241,.14);padding:1px 6px;border-radius:5px;font-weight:600}

/* ===== màn hình đăng nhập ===== */
#authLop{position:fixed;inset:0;z-index:120;display:grid;place-items:center;padding:16px;overflow:auto;
background:linear-gradient(135deg,#6366f1 0%,#8b5cf6 50%,#ec4899 100%);animation:hien .35s ease}
#authLop .bong{position:absolute}
.authKhung{position:relative;display:grid;grid-template-columns:1fr 1.05fr;width:100%;max-width:900px;min-height:540px;
background:#fff;border-radius:28px;overflow:hidden;box-shadow:0 30px 80px rgba(30,27,75,.4)}
.authTrai{padding:44px 34px;color:#fff;display:flex;flex-direction:column;justify-content:center;gap:20px;
background:linear-gradient(135deg,#4f46e5,#7c3aed 55%,#db2777)}
.authTrai h2{font-size:28px;line-height:1.25;margin:0}
.authTrai ul{list-style:none;padding:0;margin:0;display:grid;gap:12px}
.authTrai li{display:flex;gap:12px;align-items:center;background:rgba(255,255,255,.16);padding:12px 14px;border-radius:14px;font-weight:600;font-size:14.5px;line-height:1.4}
.authTrai li span{font-size:22px}
.authPhai{padding:38px 34px 30px;display:flex;flex-direction:column;justify-content:center;gap:14px;position:relative}
.authDong{position:absolute;right:14px;top:14px;border:0;width:34px;height:34px;border-radius:10px;background:#f1f5f9;color:var(--mo);cursor:pointer;font-size:15px}
.authDong:hover{background:#e2e8f0}
.authTab{display:grid;grid-template-columns:1fr 1fr;gap:6px;background:#eef2ff;padding:5px;border-radius:14px;margin-right:30px}
.authTab button{border:0;background:none;padding:10px;border-radius:10px;font:700 14.5px 'Be Vietnam Pro',sans-serif;color:var(--mo);cursor:pointer;transition:.2s}
.authTab button.on{background:#fff;color:var(--p);box-shadow:0 3px 10px rgba(99,102,241,.2)}
.authForm{display:grid;gap:12px}
.truong{display:flex;align-items:center;gap:10px;border:2px solid var(--vien);border-radius:14px;padding:0 14px;background:#fff;transition:.2s}
.truong:focus-within{border-color:var(--p);box-shadow:0 0 0 4px rgba(99,102,241,.13)}
.truong .bd{font-size:18px;opacity:.8}
.truong input,.truong input[type=text],.truong input[type=password]{border:0;outline:0;flex:1;min-width:0;width:auto;padding:13px 0;font:inherit;font-size:15px;background:transparent;border-radius:0}
.truong button{border:0;background:none;cursor:pointer;font-size:17px;padding:4px;opacity:.7}
.authLoi{display:none;padding:10px 14px;border-radius:12px;background:#fee2e2;color:#b91c1c;font-size:14px;font-weight:600;line-height:1.5}
.authLoi.hienra{display:block}
.hoac{display:flex;align-items:center;gap:12px;color:var(--mo);font-size:13px}
.hoac::before,.hoac::after{content:"";flex:1;height:1px;background:var(--vien)}
.khach{border:0;background:none;color:var(--p);font:700 14px 'Be Vietnam Pro',sans-serif;cursor:pointer;padding:6px}
.khach:hover{text-decoration:underline}
.gNutGia{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;max-width:300px;margin:auto;padding:11px 18px;
border:2px solid var(--vien);border-radius:999px;background:#fff;font:700 14.5px 'Be Vietnam Pro',sans-serif;color:var(--chu);cursor:pointer;transition:.2s}
.gNutGia:hover{border-color:#a5b4fc;background:#f5f7ff}
.gNutGia svg{width:20px;height:20px}
.ghd{text-align:left;margin-top:10px;background:#fffbeb;border:1px solid #fde68a;border-radius:14px;padding:12px 16px;font-size:13.5px;line-height:1.65;color:#78350f}
.ghd ol{margin:6px 0 0;padding-left:20px}.ghd li{margin:5px 0}
.authTab button:focus-visible,.khach:focus-visible,.gNutGia:focus-visible,.authDong:focus-visible,.hkNut:focus-visible{outline:3px solid #a5b4fc;outline-offset:2px}
@media(max-width:760px){.authKhung{grid-template-columns:1fr;min-height:0}.authTrai{display:none}.authPhai{padding:34px 22px 24px}}

/* ===== cửa sổ tài khoản ===== */
#tkLop{position:fixed;inset:0;z-index:110;display:grid;place-items:center;padding:16px;background:rgba(30,27,75,.5);backdrop-filter:blur(4px);animation:hien .25s ease}
.tkHop{background:#fff;border-radius:24px;width:100%;max-width:440px;max-height:100%;overflow-y:auto;box-shadow:0 24px 70px rgba(30,27,75,.4)}
.tkDau{position:relative;padding:28px 24px 20px;color:#fff;text-align:center;background:linear-gradient(135deg,#6366f1,#8b5cf6,#ec4899)}
.tkDau .av{width:76px;height:76px;font-size:32px;margin:0 auto 10px;border:4px solid rgba(255,255,255,.5);background:rgba(255,255,255,.25)}
.tkDau h3{margin:0;font-size:21px}.tkDau small{opacity:.92}
.tkDau .authDong{background:rgba(255,255,255,.22);color:#fff}
.tkThan{padding:20px 22px 24px;display:grid;gap:12px}
.tkDong{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid var(--vien);border-radius:14px}
.tkDong b{display:block;font-size:14.5px}.tkDong small{color:var(--mo);line-height:1.4}
.tkDong .bd{font-size:22px;width:26px;text-align:center;flex:none}
.tkDong .bd svg{width:22px;height:22px;display:block}
.tkDong .tt2{margin-left:auto}
.tkDong .nut{margin-top:0;white-space:nowrap}

/* ===== học kì ===== */
.hkTag{display:inline-block;padding:2px 9px;border-radius:999px;font-size:11.5px;font-weight:800;margin-right:6px;vertical-align:2px}
.hkTag.h1{background:#e0e7ff;color:#4338ca}.hkTag.h2{background:#fce7f3;color:#be185d}
.hkLuoi{display:grid;gap:8px;margin-top:14px}
.hkNut{position:relative;text-align:left;border:2px solid var(--vien);background:#fff;border-radius:14px;padding:10px 14px 15px;cursor:pointer;
font-family:inherit;color:var(--chu);transition:.2s;overflow:hidden}
.hkNut:hover{transform:translateY(-2px);border-color:var(--p);box-shadow:0 8px 20px rgba(99,102,241,.18)}
.hkNut.h2:hover{border-color:var(--hong);box-shadow:0 8px 20px rgba(236,72,153,.18)}
.hkNut:disabled{opacity:.5;cursor:not-allowed;transform:none;box-shadow:none}
.hkNut b{display:block;font-size:15px}.hkNut span{display:block;font-size:12.5px;color:var(--mo);line-height:1.45;margin-top:2px}
.hkNut i{position:absolute;left:0;bottom:0;height:5px;background:linear-gradient(90deg,var(--p),var(--hong));border-radius:0 5px 0 0;transition:width .4s}
.nhomDang{margin-top:12px;padding-top:12px;border-top:1px dashed var(--vien)}
.nhomDang summary{cursor:pointer;font-weight:800;color:var(--p);padding:4px 0}
.dangChips{display:flex;gap:7px;flex-wrap:wrap;margin-top:10px}
.dangChip{border:1px solid #c7d2fe;background:#eef2ff;color:#3730a3;border-radius:999px;padding:7px 11px;font:inherit;font-size:12.5px;font-weight:700;cursor:pointer;transition:.18s}
.dangChip:hover{background:var(--p);border-color:var(--p);color:#fff;transform:translateY(-1px)}
.dangChip small{font-weight:600;opacity:.8;margin-left:3px}
.anhDash{margin-top:16px;background:linear-gradient(145deg,#f8faff,#fff1f7);border:1px solid #e0e7ff;border-radius:18px;padding:16px}
.anhDau{display:flex;align-items:flex-start;justify-content:space-between;gap:14px;flex-wrap:wrap}
.anhDau h4{margin:0 0 4px;font-size:17px;color:#3730a3}.anhDau p{margin:0;color:var(--mo);font-size:13px}
.anhBadge{display:inline-block;background:#fff;border:1px solid #c7d2fe;color:#4338ca;border-radius:999px;padding:6px 10px;font-size:12px;font-weight:800}
.locAnh{display:grid;grid-template-columns:repeat(3,minmax(0,1fr)) auto;gap:10px;align-items:end;margin:14px 0}
.locAnh label{display:grid;gap:5px;font-size:12px;font-weight:800;color:#4c1d95}
.locAnh select{width:100%;padding:9px 10px;border:1px solid #c7d2fe;border-radius:10px;background:#fff;color:var(--chu);font:inherit;font-size:13px}
.locAnh .nut{white-space:nowrap}
.unitGrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;margin-top:12px}
.unitCard{position:relative;text-align:left;padding:11px 12px 14px;border:1px solid #ddd6fe;border-radius:12px;background:#fff;color:var(--chu);font:inherit;cursor:pointer;overflow:hidden;transition:.18s}
.unitCard:hover{border-color:var(--hong);transform:translateY(-2px);box-shadow:0 7px 16px rgba(236,72,153,.13)}
.unitCard b{display:block;font-size:14px}.unitCard span{display:block;font-size:11.5px;color:var(--mo);margin-top:3px}
.unitCard i{position:absolute;left:0;bottom:0;height:4px;background:linear-gradient(90deg,var(--p),var(--hong))}
.tagLoai{display:inline-block;padding:3px 8px;border-radius:999px;background:#f3e8ff;color:#7e22ce;font-size:11px;font-weight:700;margin:0 6px 6px 0}
.nutLuyenDang{display:inline-flex!important;align-items:center;gap:5px;margin:0 6px 8px 0!important;background:linear-gradient(135deg,#4f46e5,#9333ea)!important;color:#fff!important;border:0!important}

/* ===== đề thi ===== */
.dtThe .chips{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0 6px}
.chip.that{background:#d1fae5;color:#047857}
.dtThe .best{font-size:13px;color:var(--mo);margin:8px 0 10px}
#dtLoai .nut small{opacity:.85;font-weight:600}

/* ===== động từ bất quy tắc ===== */
.vbBang{width:100%;border-collapse:collapse;min-width:680px}
.vbBang th{background:#eef2ff;color:#4338ca;text-align:left;padding:12px;font-size:13.5px;position:sticky;top:0;z-index:1}
.vbBang td{padding:10px 12px;border-bottom:1px solid var(--vien);font-size:15px}
.vbBang tbody tr:hover td{background:#f8faff}
.vbBang td.v1{font-weight:800}
.vbBang td.k{font-weight:700;color:var(--p)}
.vbBang td.cc{transition:filter .2s}
.vbBang.che td.cc:not(.lo){filter:blur(7px);cursor:pointer;user-select:none}
.vbBang tr.thuoc td{opacity:.55}
.vbBang input[type=checkbox]{width:18px;height:18px;accent-color:#6366f1;cursor:pointer}
.vbBang .loa2{border:0;background:#eef2ff;color:var(--p);width:30px;height:30px;border-radius:9px;cursor:pointer;margin-left:6px}
.vbBang .loa2:hover{background:#e0e7ff}
.dang{display:inline-block;padding:2px 9px;border-radius:8px;font-size:12px;font-weight:800;background:#eef2ff;color:#4338ca}
.vbQ{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:10px 0;border-bottom:1px dashed var(--vien)}
.vbQ input[type=text]{width:150px}
.vbLegend{display:grid;gap:8px;margin:0;padding:0;list-style:none;line-height:1.6}

@media(max-width:760px){.locAnh{grid-template-columns:1fr 1fr}.locAnh .nut{grid-column:1/-1}.unitGrid{grid-template-columns:repeat(2,minmax(0,1fr))}.anhDash{padding:13px}}
@media(prefers-reduced-motion:reduce){#authLop,#tkLop,.hkNut,.hkNut i{animation:none;transition:none}}
"""

JS_MO_RONG = r"""
/* mo_rong: chạy SAU script chính của trang. Toàn bộ nằm trong một hàm để không đụng tên biến của trang cũ,
   chỉ những hàm cần thay thế / gọi từ HTML mới được đưa ra ngoài (cuối file). */
(function(){
'use strict';
const $=id=>document.getElementById(id);
const $q=s=>document.querySelector(s);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const lay=u=>fetch(u,{cache:'no-store'}).then(r=>r.json());
const post=(u,b)=>fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{}),cache:'no-store'}).then(r=>r.json());
const ham=(ten,f)=>{try{f()}catch(e){console.warn('[mo_rong] '+ten,e)}};
const tagHK=h=>h?`<span class="hkTag h${h}">HK${h}</span>`:'';

let NGUOI=null, CH={google_client_id:''}, hkHT=0, hkLT=0, MI={}, modeAuth='dn';
const KEYSYNC=['ls10','soNoi','da_toan','da_van','da_anh','chat10','dt_best','dongtu'];

/* ================= LƯU TRỮ THEO TÀI KHOẢN ================= */
const NS=()=>NGUOI?('u'+NGUOI.id+':'):'khach:';
function luu(k,v){
  try{localStorage.setItem(NS()+k,JSON.stringify(v))}catch(e){}
  if(NGUOI&&KEYSYNC.indexOf(k)>=0) henDongBo();
}
function doc(k,md){
  try{
    let r=localStorage.getItem(NS()+k);
    if(r===null&&!NGUOI) r=localStorage.getItem(k);
    if(r===null) return md;
    const v=JSON.parse(r); return v==null?md:v;
  }catch(e){return md}
}
let henTimer=null, lanDongBo='';
function goiDuLieu(){const o={};KEYSYNC.forEach(k=>{const v=doc(k,undefined);if(v!==undefined)o[k]=v});return o}
function henDongBo(){clearTimeout(henTimer);henTimer=setTimeout(dayDuLieu,1500)}
async function dayDuLieu(){
  clearTimeout(henTimer); henTimer=null;
  if(!NGUOI) return false;
  try{
    const r=await post('/api/du-lieu',{du_lieu:goiDuLieu()});
    if(r&&r.ok){lanDongBo=new Date().toLocaleTimeString('vi-VN');capNhatDongBoTxt();return true}
  }catch(e){}
  return false;
}
async function keoDuLieu(){
  let sv={};
  try{const r=await lay('/api/du-lieu');sv=(r&&r.du_lieu)||{}}catch(e){}
  if(Object.keys(sv).length){
    KEYSYNC.forEach(k=>{if(k in sv){try{localStorage.setItem(NS()+k,JSON.stringify(sv[k]))}catch(e){}}});
  }else{
    KEYSYNC.forEach(k=>{
      let raw=null;try{raw=localStorage.getItem('khach:'+k);if(raw===null)raw=localStorage.getItem(k)}catch(e){}
      if(raw!==null){try{localStorage.setItem(NS()+k,raw)}catch(e){}}
    });
    await dayDuLieu();
  }
}
window.addEventListener('pagehide',()=>{
  if(NGUOI&&henTimer){try{navigator.sendBeacon('/api/du-lieu',new Blob([JSON.stringify({du_lieu:goiDuLieu()})],{type:'application/json'}))}catch(e){}}
});

/* ================= ĐĂNG NHẬP / TÀI KHOẢN ================= */
const GICON='<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>';
const HD_GG=`<div class="ghd an"><b>Đăng nhập Google chưa được bật.</b> Làm một lần là xong (miễn phí):<ol>
<li>Vào <code>console.cloud.google.com</code> và tạo một Project mới.</li>
<li>Vào <b>APIs &amp; Services → OAuth consent screen</b> (hoặc <i>Google Auth Platform</i>): chọn <i>External</i>, điền tên ứng dụng, thêm email của bạn vào <i>Test users</i>.</li>
<li>Vào <b>Credentials → Create credentials → OAuth client ID</b>, chọn <i>Web application</i>. Ở <i>Authorized JavaScript origins</i> thêm <code>http://localhost:8000</code> và <code>http://localhost</code> (mở web bằng link cloudflared thì thêm cả link https đó).</li>
<li>Copy <b>Client ID</b> (dạng <code>…apps.googleusercontent.com</code>), dán vào biến <code>GOOGLE_CLIENT_ID</code> ở đầu file <code>ung_dung_thi_vao_10_hoan_chinh.py</code>, rồi chạy lại web.</li></ol></div>`;

const chuCai=s=>(String(s||'?').trim().charAt(0)||'?').toUpperCase();
const veAv=n=>(n&&n.anh)?`<span class="av"><img src="${esc(n.anh)}" referrerpolicy="no-referrer" alt=""></span>`:`<span class="av">${esc(chuCai(n&&n.ten))}</span>`;

function capNhatNutTK(){
  const b=$('tkNut'), h=$('chaoHero');
  if(b){
    if(NGUOI){b.className='tab tkNut';b.innerHTML=veAv(NGUOI)+`<span>${esc(String(NGUOI.ten).split(' ').slice(-1)[0])}</span>`}
    else{b.className='tab dnNut';b.textContent='🔐 Đăng nhập'}
  }
  if(h){
    if(NGUOI){h.textContent='👋 Chào '+NGUOI.ten+'! Hôm nay ôn gì nào?';h.classList.remove('an')}
    else h.classList.add('an');
  }
}
function nutTaiKhoan(){NGUOI?moTaiKhoan():moAuth()}

/* --- Google --- */
let gDaKhoiTao=false, modeG='dn';
function taiGoogle(cb){
  if(window.google&&window.google.accounts&&window.google.accounts.id) return cb(true);
  const s=document.createElement('script');s.src='https://accounts.google.com/gsi/client';s.async=true;s.defer=true;
  s.onload=()=>cb(true);s.onerror=()=>cb(false);document.head.appendChild(s);
}
async function gPhanHoi(r){
  const lk=modeG==='lk';
  let kq;try{kq=await post(lk?'/api/lien-ket-google':'/api/dang-nhap-google',{credential:r.credential})}catch(e){kq={loi:'Không kết nối được máy chủ.'}}
  if(kq.loi){lk?hienLoiTK(kq.loi):hienLoiAuth(kq.loi);return}
  try{localStorage.setItem('khach_ok','1')}catch(e){}
  if(lk){NGUOI=kq.nguoi_dung;capNhatNutTK();veTaiKhoan()}else location.reload();
}
function veNutGoogle(boxId,mode){
  const box=$(boxId);if(!box)return;box.innerHTML='';
  if(!CH.google_client_id){
    box.innerHTML=`<button type="button" class="gNutGia" onclick="this.nextElementSibling.classList.toggle('an')">${GICON}<span>${mode==='lk'?'Liên kết với Google':'Tiếp tục với Google'}</span></button>`+HD_GG;
    return;
  }
  taiGoogle(ok=>{
    if(!ok){box.innerHTML='<div class="authLoi hienra">Không tải được Google. Kiểm tra kết nối Internet rồi thử lại.</div>';return}
    if(!gDaKhoiTao){window.google.accounts.id.initialize({client_id:CH.google_client_id,callback:gPhanHoi});gDaKhoiTao=true}
    modeG=mode;
    window.google.accounts.id.renderButton(box,{theme:'outline',size:'large',shape:'pill',text:'continue_with',logo_alignment:'left',width:280});
  });
}

/* --- màn hình đăng nhập --- */
function dungAuth(){
  document.body.insertAdjacentHTML('beforeend',`<div id="authLop" class="an" role="dialog" aria-modal="true" aria-label="Đăng nhập">
  <span class="bong" style="width:260px;height:260px;left:-70px;top:-70px"></span>
  <span class="bong" style="width:150px;height:150px;right:6%;bottom:8%;animation-delay:2s"></span>
  <div class="authKhung">
    <div class="authTrai">
      <div style="font-size:44px">🎓</div>
      <h2>Ôn thi vào 10, tiến trình của bạn luôn được giữ lại</h2>
      <ul>
        <li><span>☁️</span>Điểm và lịch sử làm bài lưu theo tài khoản</li>
        <li><span>📱</span>Đăng nhập trên máy khác vẫn thấy tiến trình</li>
        <li><span>🤖</span>Đăng nhập để hỏi trợ lý AI</li>
      </ul>
    </div>
    <div class="authPhai">
      <button class="authDong" type="button" onclick="dungKhach()" aria-label="Đóng">✕</button>
      <div class="authTab"><button type="button" data-m="dn" onclick="datCheDoAuth('dn')">Đăng nhập</button><button type="button" data-m="dk" onclick="datCheDoAuth('dk')">Tạo tài khoản</button></div>
      <form id="authForm" class="authForm">
        <label class="truong an" id="truongTen"><span class="bd">🙂</span><input id="tenIn" type="text" placeholder="Tên hiển thị (vd: Minh Anh)" maxlength="30" autocomplete="nickname"></label>
        <label class="truong"><span class="bd">👤</span><input id="tdnIn" type="text" placeholder="Tên đăng nhập" maxlength="20" autocomplete="username" autocapitalize="off" spellcheck="false"></label>
        <label class="truong"><span class="bd">🔒</span><input id="mkIn" type="password" placeholder="Mật khẩu (từ 6 ký tự)" autocomplete="current-password"><button type="button" onclick="doiMK()" aria-label="Hiện hoặc ẩn mật khẩu">👁</button></label>
        <div class="authLoi" id="authLoi" role="alert"></div>
        <button class="nut" type="submit" id="authGui">Đăng nhập</button>
      </form>
      <div class="hoac">hoặc</div>
      <div id="gKhung" style="text-align:center"></div>
      <button type="button" class="khach" onclick="dungKhach()">Dùng thử không cần tài khoản</button>
    </div>
  </div></div>`);
  $('authForm').onsubmit=async e=>{
    e.preventDefault();
    const nut=$('authGui');nut.disabled=true;nut.textContent='Đang xử lý…';
    let r;
    try{r=await post(modeAuth==='dk'?'/api/dang-ky':'/api/dang-nhap',{ten:$('tenIn').value,ten_dn:$('tdnIn').value,mat_khau:$('mkIn').value})}
    catch(err){r={loi:'Không kết nối được máy chủ. Hãy kiểm tra cửa sổ Python còn đang chạy không.'}}
    nut.disabled=false;nut.textContent=modeAuth==='dk'?'Tạo tài khoản':'Đăng nhập';
    if(r.loi)return hienLoiAuth(r.loi);
    try{localStorage.setItem('khach_ok','1')}catch(err){}
    location.reload();
  };
}
function moAuth(){$('authLop').classList.remove('an');datCheDoAuth('dn')}
function dongAuth(){$('authLop').classList.add('an')}
function dungKhach(){try{localStorage.setItem('khach_ok','1')}catch(e){}dongAuth()}
function datCheDoAuth(m){
  modeAuth=m;
  document.querySelectorAll('#authLop .authTab button').forEach(b=>b.classList.toggle('on',b.dataset.m===m));
  $('truongTen').classList.toggle('an',m!=='dk');
  $('authGui').textContent=m==='dk'?'Tạo tài khoản':'Đăng nhập';
  $('mkIn').autocomplete=m==='dk'?'new-password':'current-password';
  $('authLoi').classList.remove('hienra');
  veNutGoogle('gKhung','dn');
}
function hienLoiAuth(t){const e=$('authLoi');e.textContent='⚠️ '+t;e.classList.add('hienra')}
function doiMK(){const i=$('mkIn');i.type=i.type==='password'?'text':'password'}

/* --- cửa sổ tài khoản --- */
function dungTaiKhoan(){
  document.body.insertAdjacentHTML('beforeend',`<div id="tkLop" class="an" onclick="if(event.target===this)dongTaiKhoan()">
  <div class="tkHop" role="dialog" aria-modal="true" aria-label="Tài khoản">
    <div class="tkDau"><button class="authDong" type="button" onclick="dongTaiKhoan()" aria-label="Đóng">✕</button><div id="tkDauAv"></div><h3 id="tkTen"></h3><small id="tkPhu"></small></div>
    <div class="tkThan">
      <div class="authLoi" id="tkLoi" role="alert"></div>
      <div class="tkDong"><span class="bd">🔑</span><div><b>Mật khẩu</b><small id="tkMk"></small></div></div>
      <div class="tkDong"><span class="bd">${GICON}</span><div><b>Tài khoản Google</b><small id="tkGg"></small></div><span class="tt2" id="tkGgNut"></span></div>
      <div id="gKhung2" style="text-align:center"></div>
      <div class="tkDong"><span class="bd">☁️</span><div><b>Đồng bộ tiến trình</b><small id="tkDb"></small></div><button class="nut phu2 nho tt2" type="button" onclick="dongBoNgay()">Đồng bộ ngay</button></div>
      <button class="nut hong" type="button" onclick="dangXuat()">Đăng xuất</button>
    </div></div></div>`);
}
function moTaiKhoan(){veTaiKhoan();$('tkLop').classList.remove('an')}
function dongTaiKhoan(){$('tkLop').classList.add('an')}
function hienLoiTK(t){const e=$('tkLoi');e.textContent='⚠️ '+t;e.classList.add('hienra')}
function capNhatDongBoTxt(){const e=$('tkDb');if(e)e.textContent=lanDongBo?('Đã đồng bộ lúc '+lanDongBo):'Tự động lưu mỗi khi bạn làm bài'}
function veTaiKhoan(){
  const n=NGUOI;if(!n||!$('tkTen'))return;
  $('tkDauAv').innerHTML=veAv(n);$('tkTen').textContent=n.ten;$('tkPhu').textContent=n.ten_dn?('@'+n.ten_dn):(n.email||'');
  $('tkMk').textContent=n.co_mat_khau?'Đã đặt':'Chưa đặt (bạn đăng nhập bằng Google)';
  $('tkLoi').classList.remove('hienra');
  if(n.co_google){
    $('tkGg').textContent='Đã liên kết'+(n.email?' · '+n.email:'');$('gKhung2').innerHTML='';
    $('tkGgNut').innerHTML=n.co_mat_khau?'<button class="nut phu2 nho" type="button" onclick="huyLienKet()">Hủy liên kết</button>':'';
  }else{
    $('tkGg').textContent='Chưa liên kết';$('tkGgNut').innerHTML='';veNutGoogle('gKhung2','lk');
  }
  capNhatDongBoTxt();
}
async function huyLienKet(){
  if(!confirm('Hủy liên kết tài khoản Google? Bạn vẫn đăng nhập được bằng tên đăng nhập và mật khẩu.'))return;
  const r=await post('/api/huy-lien-ket-google',{});
  if(r.loi)return hienLoiTK(r.loi);
  NGUOI=r.nguoi_dung;capNhatNutTK();veTaiKhoan();
}
async function dongBoNgay(){const ok=await dayDuLieu();if(!ok)hienLoiTK('Chưa đồng bộ được, hãy thử lại sau.')}
async function dangXuat(){await dayDuLieu();try{await post('/api/dang-xuat',{})}catch(e){}location.reload()}

async function khoiDong(){
  try{CH=await lay('/api/cau-hinh')}catch(e){}
  try{const r=await lay('/api/me');if(r&&r.dang_nhap){NGUOI=r.nguoi_dung;await keoDuLieu()}}catch(e){}
  capNhatNutTK();
  let daChon=false;try{daChon=!!localStorage.getItem('khach_ok')}catch(e){}
  if(!NGUOI&&!daChon)moAuth();
}

/* ================= THAY CÁC HÀM CŨ: ĐIỀU HƯỚNG, LÝ THUYẾT, LUYỆN ĐỀ THEO HỌC KÌ ================= */
function moTab(t,mon){
  if(window.nhRoiKhiChuyenTab&&(t==='nhomhoc'||t==='lophoc'))window.nhRoiKhiChuyenTab(t);
  document.querySelectorAll('.tab[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===t));
  document.querySelectorAll('.trang').forEach(s=>s.classList.toggle('on',s.id===t));
  if(t==='lythuyet'&&mon)chonMonLT(mon);
  if(t==='home')capNhatTK();
  if(t==='luyende')taiMon();
  if(t==='dethi')veDtDs();
  speechSynthesis.cancel();scrollTo({top:0,behavior:'smooth'});
}
function chonHkLT(h){
  hkLT=h;
  document.querySelectorAll('#ltHk .nut').forEach(b=>b.classList.toggle('phu2',+b.dataset.h!==h));
  veLT();
}
function veLT(){
  const q=$('ltTim').value.toLowerCase();
  const ds=dsLT=(LT[monLT]||[]).filter(x=>(!hkLT||x.ten.indexOf('[HK'+hkLT)===0)&&(!q||(x.ten+x.noi_dung).toLowerCase().includes(q)));
  $('ltDs').innerHTML=ds.length?ds.map((x,i)=>`<div class="the acc ${i===0&&!q?'mo':''}">
    <button onclick="this.parentElement.classList.toggle('mo')"><span class="so">${i+1}</span>${x.ten}<span class="mt">▼</span></button>
    <div class="nd">${x.noi_dung}${x.ma_dang?`<button type="button" class="nut nho nutLuyenDang" onclick="luyenTuLT('${monLT}',${x.hk||0},'${x.ma_dang}','${x.don_vi||''}')">🎯 Luyện dạng bài này · ${x.so_cau_dang||0} câu</button>`:""}<button class="nut phu2 nho" onclick="hoiLT(${i})">🤖 Hỏi AI thêm về chuyên đề này</button></div></div>`).join(''):'<p class="phu">Không tìm thấy chuyên đề phù hợp.</p>';
}

const MOTA={
  toan:{1:'Hệ phương trình, căn thức, hàm số, hệ thức lượng, đường tròn',2:'Phương trình bậc hai, Vi-ét, góc nội tiếp, hình khối'},
  van:{1:'Bài 1–5, đọc hiểu thơ và kĩ năng viết',2:'Bài 6–10, nghị luận xã hội, nói và nghe'},
  anh:{1:'Global Success Unit 1–6',2:'Global Success Unit 7–12'}};
let dangHT='',donHT='',nhanHT='Cả năm',poolHT=new Set();
const poolHK=(ma,hk)=>{const m=MI[ma];if(!m)return[];return hk?(m.hk[hk]||[]):(m.hk[1]||[]).concat(m.hk[2]||[])};
const dangChips=m=>{
  const S=new Set(doc('da_'+m.ma,[])||[]);
  return Object.keys(m.dang||{}).sort((a,b)=>(m.dang_ten[a]||a).localeCompare(m.dang_ten[b]||b,'vi')).map(code=>{
    const p=m.dang[code],lam=p.filter(i=>S.has(i)).length;
    return `<button type="button" class="dangChip" onclick="batDau('${m.ma}',0,'${code}','')">${esc(m.dang_ten[code]||code)} <small>${p.length} câu · ${lam} đã làm</small></button>`;
  }).join('');
};
const unitCards=m=>{
  const S=new Set(doc('da_'+m.ma,[])||[]);
  return Object.keys(m.don_vi||{}).filter(u=>/^u\d+$/.test(u)).sort((a,b)=>+a.slice(1)-+b.slice(1)).map(u=>{
    const p=m.don_vi[u],lam=p.filter(i=>S.has(i)).length,pt=p.length?Math.round(lam/p.length*100):0,hk=+u.slice(1)<=6?1:2;
    return `<button type="button" class="unitCard" onclick="batDau('anh',${hk},'','${u}')"><b>${esc(m.don_vi_ten[u]||u)}</b><span>${p.length} câu · đã làm ${lam}</span><i style="width:${pt}%"></i></button>`;
  }).join('');
};
const anhFilters=m=>`<div class="anhDash"><div class="anhDau"><div><h4>Bảng luyện Tiếng Anh theo Unit</h4><p>Chọn học kì, Unit hoặc dạng bài để tạo đề riêng.</p></div><span class="anhBadge">12 Unit · ${Object.keys(m.dang||{}).length} dạng bài</span></div>
  <div class="locAnh"><label>Học kì<select id="anhHk"><option value="0">Cả năm</option><option value="1">Học kì 1</option><option value="2">Học kì 2</option></select></label>
  <label>Unit<select id="anhDon"><option value="">Tất cả Unit</option>${Object.keys(m.don_vi_ten||{}).filter(u=>/^u\d+$/.test(u)).sort((a,b)=>+a.slice(1)-+b.slice(1)).map(u=>`<option value="${u}">${esc(m.don_vi_ten[u])}</option>`).join('')}</select></label>
  <label>Dạng bài<select id="anhDang"><option value="">Tất cả dạng</option>${Object.keys(m.dang_ten||{}).sort((a,b)=>(m.dang_ten[a]||a).localeCompare(m.dang_ten[b]||b,'vi')).map(k=>`<option value="${k}">${esc(m.dang_ten[k])} (${m.dang[k].length})</option>`).join('')}</select></label>
  <button type="button" class="nut" onclick="batDauAnh()">Bắt đầu →</button></div><div class="unitGrid">${unitCards(m)}</div></div>`;
async function taiMon(){
  let ds;try{ds=await lay('/api/mon')}catch(e){return}
  ds.forEach(m=>{MI[m.ma]=m});
  const box=$('dsMon');if(!box)return;
  box.innerHTML=ds.map(m=>{
    const S=new Set(doc('da_'+m.ma,[])||[]);
    const nut=(hk,ten,mo)=>{
      const p=poolHK(m.ma,hk),lam=p.filter(i=>S.has(i)).length,pt=p.length?Math.round(lam/p.length*100):0;
      return `<button type="button" class="hkNut ${hk?'h'+hk:''}" ${p.length?'':'disabled'} onclick="batDau('${m.ma}',${hk},'','')"><b>${ten}</b><span>${mo}</span><span>${p.length} câu · đã làm ${lam}</span><i style="width:${pt}%"></i></button>`;
    };
    const boDang=m.ma==='anh'?anhFilters(m):`<details class="nhomDang"><summary>Luyện theo dạng bài (${Object.keys(m.dang||{}).length} dạng)</summary><div class="dangChips">${dangChips(m)}</div></details>`;
    return `<div class="the mon" style="cursor:default"><div class="ic" style="background:${MAU[m.ma]}">${m.icon}</div><h3>${m.ten}</h3>
      <p><span class="anhBadge">${m.tong} câu</span> Mỗi đề ${m.so_cau} câu · ${m.thoi_gian} phút</p>
      <div class="hkLuoi">${nut(1,'📘 Học kì 1',(MOTA[m.ma]||{})[1]||'')}${nut(2,'📗 Học kì 2',(MOTA[m.ma]||{})[2]||'')}${nut(0,'🎯 Cả năm','Ôn tổng hợp HK1 + HK2')}</div>${boDang}</div>`;
  }).join('');
}
function batDauAnh(){batDau('anh',+$('anhHk').value,$('anhDang').value,$('anhDon').value)}
function luyenTuLT(ma,hk,dang,don){moTab('luyende');setTimeout(()=>batDau(ma,hk,dang,don),0)}
function veChonDe(){clearInterval(dongHo);['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deChon'));taiMon()}
function resetCauDaLam(){
  if(!monHT||!poolHT.size)return;
  const r=doc('da_'+monHT,[]);
  luu('da_'+monHT,(Array.isArray(r)?r:[]).filter(x=>!poolHT.has(x)));
  batDau(monHT,hkHT,dangHT,donHT);
}
async function batDau(ma,hk,dang,don){
  clearInterval(dongHo);
  if(!MI[ma]){try{(await lay('/api/mon')).forEach(m=>{MI[m.ma]=m})}catch(e){}}
  monHT=ma;
  if(hk!==undefined)hkHT=hk||0;
  if(dang!==undefined)dangHT=dang||'';
  if(don!==undefined)donHT=don||'';
  const rawDa=doc('da_'+ma,[]);
  const da=Array.isArray(rawDa)?rawDa.filter(n=>Number.isInteger(n)&&n>=0):[];
  const qs=new URLSearchParams({hk:String(hkHT),da:da.join(','),_:String(Date.now())});
  if(dangHT)qs.set('dang',dangHT);if(donHT)qs.set('don_vi',donHT);
  const d=await lay('/api/de/'+ma+'?'+qs.toString());
  de=d.cau||[];
  if(!de.length){alert('Phần này chưa có câu hỏi.');return}
  poolHT=new Set(d.pool_ids||poolHK(ma,hkHT));nhanHT=d.nhan||'Cả năm';
  const ids=de.map(c=>c.id);
  luu('da_'+ma,d.het_vong?da.filter(x=>!poolHT.has(x)).concat(ids):[...new Set(da.concat(ids))]);
  const nhanVong=d.het_vong?' · vòng mới':` · còn ${d.con_lai} câu chưa làm`;
  $('tenMon').textContent=d.icon+' '+d.ten+' · '+nhanHT+nhanVong;
  $('dsCau').innerHTML=de.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)}<span class="tagLoai">${esc(c.ten_don_vi||'')} · ${esc(c.ten_dang||'')}</span>${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="c${i}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#dsCau input').forEach(r=>r.onchange=()=>{
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked));
    tienDo();});
  tienDo();
  conLai=d.thoi_gian*60;gio();
  dongHo=setInterval(()=>{conLai--;gio();if(conLai<=0){nopBai();alert('⏰ Hết giờ! Bài đã được nộp tự động.')}},1000);
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deLam'));scrollTo(0,0);
}
async function nopBai(){
  clearInterval(dongHo);
  const tl=de.map((c,i)=>{const r=document.querySelector(`input[name=c${i}]:checked`);return{id:c.id,chon:r?+r.value:-1}});
  const kq=await post('/api/cham',{mon:monHT,tra_loi:tl});
  if(window.ghiHoatDong)window.ghiHoatDong({mon:monHT,diem:kq.diem,loai:'luyen_theo_mon',thong_tin:nhanHT||''});
  $('kqMon').textContent='Kết quả môn '+kq.ten;
  $('kqDiem').textContent=kq.diem;
  const mau=kq.diem>=8?'#10b981':kq.diem>=5?'#f59e0b':'#ef4444';
  $('kqVong').style.background=`conic-gradient(${mau} ${kq.diem*36}deg,#e2e8f0 0)`;
  $('kqDiem').style.color=mau;
  $('kqNx').textContent=`Đúng ${kq.dung}/${kq.tong} câu — `+(kq.diem>=9?'Xuất sắc! 🏆':kq.diem>=7?'Khá tốt! 👍':kq.diem>=5?'Đạt, cần ôn thêm 📚':'Cố gắng hơn nhé 💪');
  kqCuoi=kq.chi_tiet;
  $('kqCt').innerHTML=kq.chi_tiet.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)} ${c.hoi} ${c.chon===c.dap_an?'✅':'❌'}</h4>`+
    c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':(j===c.chon?'sai':'')}"><span class="kt">${'ABCD'[j]}</span>${l}</div>`).join('')+
    `<div class="giai">${c.chon===-1?'⚠️ Bạn chưa chọn đáp án. ':''}💡 ${c.giai}</div>
    <button class="nut phu2 nho" onclick="hoiCau(${i})">🤖 Nhờ AI giải thích kỹ hơn</button></div>`).join('');
  const ls=doc('ls10',[]);ls.unshift({mon:kq.ten+' · '+nhanHT,diem:kq.diem,luc:new Date().toLocaleString('vi-VN')});luu('ls10',ls.slice(0,50));
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deKq'));scrollTo(0,0);
  if(kq.diem>=8)phaoHoa();
}
async function capNhatCheDo(){
  try{
    const r=await lay('/api/chat/trangthai'),e=$('chatCheDo');if(!e)return;
    e.textContent=r.can_dang_nhap?'🔒 Đăng nhập để dùng AI':(r.che_do==='ai'?'🟢 Đang dùng AI':'🟡 Chế độ offline (chưa bật AI)');
    e.title=r.ly_do||'';
  }catch(e){}
}

/* ================= ĐỀ THI ================= */
const LOAI_DE=[['gk1','📘 Giữa kì 1'],['ck1','📗 Cuối kì 1'],['gk2','📙 Giữa kì 2'],['ck2','📕 Cuối kì 2'],['ts10','🏆 Tuyển sinh 10']];
const MON_DE=[['all','Tất cả môn'],['toan','📐 Toán'],['van','📖 Ngữ văn'],['anh','🇬🇧 Tiếng Anh']];
let DT=[], dtLoai='gk1', dtMon='all', dtDe=null, dtIdCuoi=null, dtDong=null, dtCon=0;
function dtHien(id){['dtChon','dtLam','dtKq'].forEach(x=>$(x).classList.toggle('an',x!==id));scrollTo(0,0)}
async function taiDeThi(){try{DT=await lay('/api/dethi')}catch(e){DT=[]}veDtLoc();veDtDs()}
function dtChonLoai(k){dtLoai=k;veDtLoc();veDtDs()}
function dtChonMon(k){dtMon=k;veDtLoc();veDtDs()}
function veDtLoc(){
  $('dtLoai').innerHTML=LOAI_DE.map(([k,t])=>`<button type="button" class="nut ${k===dtLoai?'':'phu2'}" onclick="dtChonLoai('${k}')">${t} <small>(${DT.filter(d=>d.loai===k).length})</small></button>`).join('');
  $('dtMon').innerHTML=MON_DE.map(([k,t])=>`<button type="button" class="nut nho ${k===dtMon?'':'phu2'}" style="margin-top:0" onclick="dtChonMon('${k}')">${t}</button>`).join('');
}
function veDtDs(){
  const best=doc('dt_best',{});
  const ds=DT.filter(d=>d.loai===dtLoai&&(dtMon==='all'||d.mon===dtMon));
  ds.sort((a,b)=>(b.that-a.that)||a.id.localeCompare(b.id));
  $('dtDs').innerHTML=ds.length?ds.map(d=>`<div class="the mon dtThe" onclick="vaoThi('${d.id}')">
    <div class="ic" style="background:${MAU[d.mon]||'#e0e7ff'}">${d.icon}</div><h3 style="font-size:17px">${d.ten}</h3>
    <p>${d.that?'Đề thật · '+d.nguon:'Đề ôn luyện · '+d.nguon}</p>
    <div class="chips"><span class="chip">${d.so_cau} câu</span><span class="chip">⏰ ${d.thoi_gian} phút</span>${d.nam?`<span class="chip">${d.nam}</span>`:''}${d.that?'<span class="chip that">Đề thật</span>':''}</div>
    <div class="best">${best[d.id]!=null?'🏅 Điểm cao nhất: <b>'+best[d.id]+'</b>':'Chưa làm'}</div>
    <span class="chip">Vào thi →</span></div>`).join(''):'<p class="phu">Chưa có đề nào ở mục này.</p>';
}
async function vaoThi(id){
  let d;try{d=await lay('/api/dethi/'+encodeURIComponent(id))}catch(e){return alert('Không tải được đề.')}
  if(d.loi)return alert(d.loi);
  clearInterval(dtDong);dtDe=d;dtIdCuoi=id;
  $('dtTen').textContent=d.ten;
  $('dtCauDs').innerHTML=d.cau.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)} ${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="t${i}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#dtCauDs input').forEach(r=>r.onchange=()=>{
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked));dtTien()});
  dtTien();dtCon=d.thoi_gian*60;dtGioHT();
  dtDong=setInterval(()=>{dtCon--;dtGioHT();if(dtCon<=0){nopDeThi();alert('⏰ Hết giờ! Bài đã được nộp tự động.')}},1000);
  dtHien('dtLam');
}
function dtTien(){
  const n=document.querySelectorAll('#dtCauDs input:checked').length,t=dtDe?dtDe.cau.length:0;
  $('dtTienDo').style.width=(t?n/t*100:0)+'%';$('dtDaLam').textContent=`${n}/${t} câu`;
}
function dtGioHT(){const m=Math.floor(dtCon/60),s=dtCon%60;$('dtGio').textContent=`⏰ ${m}:${String(s).padStart(2,'0')}`}
function thoatDeThi(){if(!confirm('Thoát và bỏ bài đang làm?'))return;clearInterval(dtDong);dtDe=null;veDtDs();dtHien('dtChon')}
async function nopDeThi(){
  clearInterval(dtDong);
  const d0=dtDe;if(!d0)return;dtDe=null;
  const tl=d0.cau.map((c,i)=>{const r=document.querySelector(`input[name=t${i}]:checked`);return r?+r.value:-1});
  let kq;try{kq=await post('/api/dethi/cham',{id:d0.id,tra_loi:tl})}catch(e){dtDe=d0;return alert('Không nộp được bài, hãy thử lại.')}
  if(kq.loi)return alert(kq.loi);
  if(window.ghiHoatDong)window.ghiHoatDong({mon:d0.mon||'toan',diem:kq.diem,loai:'de_thi',thong_tin:kq.ten||''});
  const mau=kq.diem>=8?'#10b981':kq.diem>=5?'#f59e0b':'#ef4444';
  $('dtKqTen').textContent=kq.ten;$('dtKqDiem').textContent=kq.diem;$('dtKqDiem').style.color=mau;
  $('dtKqVong').style.background=`conic-gradient(${mau} ${kq.diem*36}deg,#e2e8f0 0)`;
  $('dtKqNx').textContent=`Đúng ${kq.dung}/${kq.tong} câu — `+(kq.diem>=9?'Xuất sắc! 🏆':kq.diem>=7?'Khá tốt! 👍':kq.diem>=5?'Đạt, cần ôn thêm 📚':'Cố gắng hơn nhé 💪');
  kqCuoi=kq.chi_tiet;
  $('dtKqCt').innerHTML=kq.chi_tiet.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)} ${c.hoi} ${c.chon===c.dap_an?'✅':'❌'}</h4>`+
    c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':(j===c.chon?'sai':'')}"><span class="kt">${'ABCD'[j]}</span>${l}</div>`).join('')+
    `<div class="giai">${c.chon===-1?'⚠️ Bạn chưa chọn đáp án. ':''}${c.giai?'💡 '+c.giai:'Đáp án đúng: '+'ABCD'[c.dap_an]}</div>
    <button class="nut phu2 nho" onclick="hoiCau(${i})">🤖 Nhờ AI giải thích kỹ hơn</button></div>`).join('');
  const best=doc('dt_best',{});if(best[d0.id]==null||kq.diem>best[d0.id])best[d0.id]=kq.diem;luu('dt_best',best);
  const ls=doc('ls10',[]);ls.unshift({mon:kq.ten,diem:kq.diem,luc:new Date().toLocaleString('vi-VN')});luu('ls10',ls.slice(0,50));
  dtHien('dtKq');if(kq.diem>=8)phaoHoa();
}

/* ================= ĐỘNG TỪ BẤT QUY TẮC ================= */
let VB=[], vbNhom='all', vbThuoc=new Set(), vbQDs=[];
const NHOM_VB=['A-A-A','A-B-A','A-B-B','A-A-B','A-B-C'];
const f1=s=>String(s).split('/')[0].trim();
function dangVB(v){const a=f1(v.v1),b=f1(v.v2),c=f1(v.v3);return a===b&&b===c?'A-A-A':a===c?'A-B-A':b===c?'A-B-B':a===b?'A-A-B':'A-B-C'}
async function taiVB(){
  try{VB=(await lay('/api/dongtu')).map(v=>Object.assign(v,{dang:dangVB(v)}))}catch(e){VB=[]}
  const r=doc('dongtu',[]);vbThuoc=new Set(Array.isArray(r)?r:[]);
  veVB();
}
function vbChonNhom(k){vbNhom=k;veVB()}
function veVB(){
  if(!$('vbBody'))return;
  const chips=[['all','Tất cả',VB.length]].concat(NHOM_VB.map(k=>[k,k,VB.filter(v=>v.dang===k).length]),
    [['chua','⏳ Chưa thuộc',VB.filter(v=>!vbThuoc.has(v.v1)).length],['thuoc','✅ Đã thuộc',VB.filter(v=>vbThuoc.has(v.v1)).length]]);
  $('vbNhom').innerHTML=chips.map(([k,t,n])=>`<button type="button" class="nut nho ${k===vbNhom?'':'phu2'}" style="margin-top:0" onclick="vbChonNhom('${k}')">${t} <small>(${n})</small></button>`).join('');
  const q=$('vbTim').value.trim().toLowerCase();
  const ds=VB.filter(v=>{
    if(vbNhom==='thuoc'&&!vbThuoc.has(v.v1))return false;
    if(vbNhom==='chua'&&vbThuoc.has(v.v1))return false;
    if(NHOM_VB.indexOf(vbNhom)>=0&&v.dang!==vbNhom)return false;
    return !q||(v.v1+' '+v.v2+' '+v.v3+' '+v.nghia).toLowerCase().includes(q);
  });
  $('vbBody').innerHTML=ds.length?ds.map(v=>`<tr class="${vbThuoc.has(v.v1)?'thuoc':''}">
    <td><input type="checkbox" aria-label="Đã thuộc ${v.v1}" ${vbThuoc.has(v.v1)?'checked':''} onchange="vbDoi('${v.v1}',this.checked)"></td>
    <td class="v1">${v.v1}<button type="button" class="loa2" aria-label="Nghe ${v.v1}" onclick="vbNghe('${v.v1}')">🔊</button></td>
    <td class="k cc">${v.v2.replace(/\//g,' / ')}</td><td class="k cc">${v.v3.replace(/\//g,' / ')}</td>
    <td class="cc">${v.nghia}</td><td><span class="dang">${v.dang}</span></td></tr>`).join(''):'<tr><td colspan="6" style="text-align:center;color:var(--mo);padding:24px">Không tìm thấy động từ phù hợp.</td></tr>';
  $('vbTong').textContent=VB.length;$('vbThuoc').textContent=VB.filter(v=>vbThuoc.has(v.v1)).length;
  $('vbCon').textContent=VB.length-VB.filter(v=>vbThuoc.has(v.v1)).length;
  $('vbBang').classList.toggle('che',$('vbChe').checked);
}
function vbDoi(v1,on){if(on)vbThuoc.add(v1);else vbThuoc.delete(v1);luu('dongtu',[...vbThuoc]);veVB()}
function vbNghe(v1){
  const v=VB.find(x=>x.v1===v1);if(!v)return;
  const t=s=>s.replace(/\//g,' or ');
  noi(v.v1+'. '+t(v.v2)+'. '+t(v.v3),0.8);
}
function quizVB(){
  const chua=VB.filter(v=>!vbThuoc.has(v.v1)),nguon=chua.length>=10?chua:VB;
  vbQDs=nguon.slice().sort(()=>Math.random()-.5).slice(0,10);
  $('vbQDs').innerHTML=vbQDs.map((v,i)=>`<div class="vbQ"><b>${i+1}. ${v.v1}</b><span style="color:var(--mo)">(${v.nghia})</span>
    <input type="text" id="vq2_${i}" placeholder="V2" autocomplete="off" autocapitalize="off" spellcheck="false">
    <input type="text" id="vq3_${i}" placeholder="V3" autocomplete="off" autocapitalize="off" spellcheck="false"><span id="vqk_${i}"></span></div>`).join('');
  $('vbQKq').textContent='';$('vbQuiz').classList.remove('an');$('vbQuiz').scrollIntoView({behavior:'smooth',block:'start'});
}
function dongQuizVB(){$('vbQuiz').classList.add('an')}
const okVB=(nhap,dapan)=>{const n=String(nhap||'').trim().toLowerCase();return n!==''&&String(dapan).toLowerCase().split('/').map(s=>s.trim()).indexOf(n)>=0};
function chamVB(){
  let d=0;
  vbQDs.forEach((v,i)=>{
    const a=okVB($('vq2_'+i).value,v.v2),b=okVB($('vq3_'+i).value,v.v3);
    $('vqk_'+i).innerHTML=(a&&b)?' ✅':` ❌ <span class="tu d">${v.v2.replace(/\//g,' / ')}</span><span class="tu d">${v.v3.replace(/\//g,' / ')}</span>`;
    if(a&&b){d++;vbThuoc.add(v.v1)}
  });
  luu('dongtu',[...vbThuoc]);
  $('vbQKq').innerHTML=`🎯 Đúng cả V2 và V3: <b>${d}/${vbQDs.length}</b> — những từ đúng đã được đánh dấu "đã thuộc".`;
  veVB();if(vbQDs.length&&d===vbQDs.length)phaoHoa();
}

/* ================= DỰNG GIAO DIỆN MỚI VÀO TRANG CŨ ================= */
function dungGiaoDien(){
  ham('nav',()=>{
    const nav=$q('.nav'),tabs=document.createElement('div');tabs.className='tabs';
    [...nav.querySelectorAll('.tab')].forEach(b=>tabs.appendChild(b));
    const tao=(t,txt)=>{const b=document.createElement('button');b.className='tab';b.dataset.t=t;b.textContent=txt;b.onclick=()=>window.moTab(t);return b};
    tabs.insertBefore(tao('dethi','🏆 Đề thi'),tabs.querySelector('.tab[data-t="nghe"]'));
    const tNoi=tabs.querySelector('.tab[data-t="noi"]'),tVb=tao('dongtu','📒 Động từ BQT');
    if(tNoi)tNoi.after(tVb);else tabs.appendChild(tVb);
    nav.appendChild(tabs);
    const tk=document.createElement('button');tk.id='tkNut';tk.className='tab dnNut';tk.textContent='🔐 Đăng nhập';tk.onclick=nutTaiKhoan;nav.appendChild(tk);
  });
  ham('home',()=>{
    const grid=$q('#home .luoi'),ai=[...grid.children].find(e=>/moChat/.test(e.getAttribute('onclick')||''))||null;
    const the=(ic,bg,ten,mota,js)=>{const d=document.createElement('div');d.className='the mon';d.setAttribute('onclick',js);
      d.innerHTML=`<div class="ic" style="background:${bg}">${ic}</div><h3>${ten}</h3><p>${mota}</p>`;return d};
    grid.insertBefore(the('🏆','#fef3c7','Đề thi','Đề giữa kì, cuối kì lớp 9 và đề tuyển sinh 10',"moTab('dethi')"),ai);
    grid.insertBefore(the('📒','#e0f2fe','Động từ bất quy tắc','Bảng V1 – V2 – V3, nghe phát âm, tự kiểm tra',"moTab('dongtu')"),ai);
    const h1=$q('#home .hero h1'),c=document.createElement('div');c.id='chaoHero';c.className='chaoHero an';h1.parentNode.insertBefore(c,h1);
  });
  ham('lythuyet',()=>{
    const d=document.createElement('div');d.className='monTab';d.id='ltHk';
    d.innerHTML=[[0,'Cả năm'],[1,'📘 Học kì 1'],[2,'📗 Học kì 2']].map(([h,t])=>`<button type="button" class="nut nho ${h===hkLT?'':'phu2'}" style="margin-top:0" data-h="${h}" onclick="chonHkLT(${h})">${t}</button>`).join('');
    $('ltTab').after(d);$('ltTim').oninput=veLT;
  });
  ham('luyende',()=>{const p=$q('#deChon .phu');if(p)p.textContent='Chọn Học kì 1, Học kì 2 hoặc Cả năm để chỉ làm những câu bạn đã học. Mỗi lần làm ưu tiên câu chưa làm và đảo thứ tự; hết giờ sẽ tự nộp bài.'});
  ham('trang moi',()=>{
    $q('.wrap').insertAdjacentHTML('beforeend',`
<section class="trang" id="dethi">
  <div id="dtChon">
    <h2 class="tt">🏆 Đề thi</h2>
    <p class="phu">Đề giữa kì, cuối kì lớp 9 và đề tuyển sinh 10. Làm như thi thật: bấm giờ, nộp bài, xem lời giải.</p>
    <div class="monTab" id="dtLoai"></div>
    <div class="monTab" id="dtMon"></div>
    <div class="bao info">ℹ️ <b>Đề ôn luyện</b> được ghép tự động từ ngân hàng câu hỏi theo từng học kì (không phải đề gốc của trường hay sở). Muốn thêm <b>đề thật</b>, bỏ file đề vào thư mục <code>de_thi</code> (có sẵn file mẫu trong đó).</div>
    <div class="luoi" id="dtDs"></div>
  </div>
  <div id="dtLam" class="an">
    <div class="bar"><b id="dtTen"></b><div class="tien"><div id="dtTienDo"></div></div><span id="dtDaLam" class="chip"></span><span class="gio" id="dtGio"></span>
      <button type="button" class="nut phu2 nho" style="margin-top:0" onclick="thoatDeThi()">Thoát</button></div>
    <div id="dtCauDs"></div>
    <div style="text-align:center;margin-top:10px"><button class="nut" onclick="nopDeThi()">📮 Nộp bài</button></div>
  </div>
  <div id="dtKq" class="an">
    <div class="the" style="text-align:center">
      <h2 id="dtKqTen" style="margin:0"></h2>
      <div class="vong" id="dtKqVong"><div id="dtKqDiem"></div></div>
      <p id="dtKqNx" style="font-size:18px;font-weight:600"></p>
      <div class="dk"><button class="nut" onclick="vaoThi(dtIdCuoiHT())">🔁 Làm lại đề này</button><button class="nut phu2" onclick="veDtDs();dtHien('dtChon')">📋 Chọn đề khác</button></div>
    </div>
    <h3>Đáp án & lời giải</h3><div id="dtKqCt"></div>
  </div>
</section>
<section class="trang" id="dongtu">
  <h2 class="tt">📒 Bảng động từ bất quy tắc</h2>
  <p class="phu">Tra cứu, nghe phát âm, che cột để tự kiểm tra và đánh dấu những động từ đã thuộc.</p>
  <div class="thongke">
    <div class="the"><b id="vbTong">0</b>Động từ trong bảng</div>
    <div class="the"><b id="vbThuoc">0</b>Đã thuộc</div>
    <div class="the"><b id="vbCon">0</b>Còn lại</div>
  </div>
  <div class="the" style="margin-bottom:16px">
    <input class="timkiem" id="vbTim" placeholder="🔍 Tìm động từ... (vd: go, went, đi)" autocomplete="off">
    <div class="monTab" id="vbNhom" style="margin-bottom:10px"></div>
    <div class="dk" style="justify-content:flex-start">
      <label style="display:flex;gap:8px;align-items:center;font-weight:600;cursor:pointer"><input type="checkbox" id="vbChe" style="width:18px;height:18px;accent-color:#6366f1">🙈 Che V2, V3 và nghĩa để tự kiểm tra (bấm vào ô mờ để xem)</label>
      <button type="button" class="nut hong nho" style="margin-top:0" onclick="quizVB()">🎯 Kiểm tra nhanh 10 từ</button>
    </div>
  </div>
  <div class="the an" id="vbQuiz" style="margin-bottom:16px">
    <h3 style="margin-top:0">🎯 Kiểm tra nhanh: viết V2 và V3</h3>
    <p class="phu" style="margin-bottom:6px">Nếu có hai cách viết (vd: learnt / learned), điền cách nào cũng được.</p>
    <div id="vbQDs"></div>
    <div class="dk" style="justify-content:flex-start;margin-top:14px"><button type="button" class="nut" onclick="chamVB()">✅ Nộp và chấm</button><button type="button" class="nut phu2" onclick="dongQuizVB()">Đóng</button></div>
    <p id="vbQKq" style="font-size:17px;font-weight:600"></p>
  </div>
  <div class="the" style="padding:0;overflow:hidden">
    <div style="overflow:auto;max-height:70vh">
      <table class="vbBang" id="vbBang"><thead><tr><th>Thuộc</th><th>V1 · nguyên mẫu</th><th>V2 · quá khứ</th><th>V3 · quá khứ phân từ</th><th>Nghĩa</th><th>Dạng</th></tr></thead><tbody id="vbBody"></tbody></table>
    </div>
  </div>
  <div class="the" style="margin-top:18px"><h3 style="margin-top:0">💡 Mẹo nhớ theo dạng</h3>
    <ul class="vbLegend">
      <li><span class="dang">A-A-A</span> Ba dạng giống nhau: cut – cut – cut, put – put – put, hit – hit – hit</li>
      <li><span class="dang">A-B-A</span> V1 giống V3: come – came – come, run – ran – run, become – became – become</li>
      <li><span class="dang">A-B-B</span> V2 giống V3: buy – bought – bought, teach – taught – taught, make – made – made</li>
      <li><span class="dang">A-A-B</span> V1 giống V2: beat – beat – beaten</li>
      <li><span class="dang">A-B-C</span> Ba dạng khác nhau: go – went – gone, see – saw – seen, write – wrote – written</li>
    </ul></div>
</section>`);
    $('vbTim').oninput=veVB;$('vbChe').onchange=veVB;
    $('vbBody').addEventListener('click',e=>{const td=e.target.closest&&e.target.closest('td.cc');if(td&&$('vbChe').checked)td.classList.toggle('lo')});
  });
  ham('auth',()=>{dungAuth();dungTaiKhoan()});
  document.addEventListener('keydown',e=>{
    if(e.key!=='Escape')return;
    const t=$('tkLop');if(t&&!t.classList.contains('an'))return dongTaiKhoan();
    const a=$('authLop');if(a&&!a.classList.contains('an'))dungKhach();
  });
}
const dtIdCuoiHT=()=>dtIdCuoi;

/* ================= ĐƯA RA NGOÀI ĐỂ HTML VÀ SCRIPT CŨ GỌI ĐƯỢC ================= */
Object.assign(window,{luu,doc,moTab,chonHkLT,veLT,taiMon,veChonDe,resetCauDaLam,batDau,batDauAnh,luyenTuLT,nopBai,capNhatCheDo,
  nutTaiKhoan,dungKhach,dongAuth,datCheDoAuth,doiMK,moTaiKhoan,dongTaiKhoan,huyLienKet,dongBoNgay,dangXuat,
  dtChonLoai,dtChonMon,veDtDs,dtHien,vaoThi,nopDeThi,thoatDeThi,dtIdCuoiHT,
  vbChonNhom,vbDoi,vbNghe,quizVB,dongQuizVB,chamVB});

/* ================= KHỞI ĐỘNG ================= */
dungGiaoDien();
khoiDong().then(()=>{
  ham('lichSu',()=>{lichSuChat=doc('chat10',[])});
  ham('chat',()=>{veChat();capNhatCheDo()});
  ham('boot',()=>{
    if(window.__BOOT_ORIG)window.__BOOT_ORIG();
    else{taiLT();taiMon();taiNghe();taiNoi();capNhatTK();setTimeout(taiMon,800)}
  });
  taiDeThi();taiVB();
});
})();
"""

_DA_GAN = False


def gan_vao(g):
    """Gắn mọi thứ vào file chính. `g` là globals() của thi_vao_10.py."""
    global _DA_GAN
    if _DA_GAN:
        return
    _DA_GAN = True
    try:
        import sys
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    # 1) dữ liệu câu hỏi: gán học kì, sửa câu xếp nhầm môn
    chuyen, trung = chuan_hoa_ngan_hang(g["CAU_HOI"])
    # 2) dựng đề thi
    so_on, so_ngoai, canh_bao = xay_dung_de_thi(g["CAU_HOI"])
    # 3) máy chủ: thêm đường dẫn mới, giữ nguyên các đường dẫn cũ
    lop = g["XuLy"]
    get_goc, post_goc = lop.do_GET, lop.do_POST

    def do_GET(self):
        if not _xu_ly_get(self, g):
            get_goc(self)

    def do_POST(self):
        if not _xu_ly_post(self, g):
            post_goc(self)

    lop.do_GET, lop.do_POST = do_GET, do_POST
    # 4) trợ lý AI: phải đăng nhập + giới hạn số lượt
    chat_goc = g["xu_ly_chat"]

    def xu_ly_chat_moi(du_lieu, *a, **kw):
        nguoi = getattr(_TLS, "nguoi", None)
        duoc, _ = g["co_ai"]()
        if duoc:
            if YEU_CAU_DANG_NHAP_AI and not nguoi:
                cau = ""
                for m in reversed(du_lieu.get("messages", [])):
                    if m.get("role") == "user" and isinstance(m.get("content"), str):
                        cau = m["content"]
                        break
                return {"reply": "🔒 Hãy **đăng nhập** (nút ở góc trên bên phải) để dùng trợ lý AI nhé!\n\n"
                                 + g["tra_loi_offline"](cau), "che_do": "offline"}
            if _het_luot_ai(nguoi["id"] if nguoi else "khach"):
                return {"reply": "⏳ Bạn đã hỏi AI khá nhiều trong 1 giờ qua. Nghỉ một lát rồi hỏi tiếp nhé!",
                        "che_do": "offline"}
        return chat_goc(du_lieu, *a, **kw)

    g["xu_ly_chat"] = xu_ly_chat_moi
    # 5) giao diện: chèn CSS + JS vào trang
    h = g["HTML"]
    dong_boot = "taiLT(); taiMon(); taiNghe(); taiNoi(); capNhatTK();"
    if dong_boot in h:
        h = h.replace(dong_boot, "window.__BOOT_ORIG = function(){ " + dong_boot + " };", 1)
    h = h.replace("</head>", "<style>\n" + CSS_MO_RONG + "\n</style>\n</head>", 1)
    h = h.replace("</body>", "<script>\n" + JS_MO_RONG + "\n</script>\n</body>", 1)
    g["HTML"] = h

    print("  ➕ Mở rộng: đã bật Tài khoản, Đề thi, Động từ bất quy tắc, chia Học kì")
    print("     • Đăng nhập Google: " + ("BẬT" if google_client_id() else "chưa cấu hình (xem hướng dẫn trên màn hình đăng nhập)"))
    print("     • Đề thi: %d đề ôn luyện + %d đề thật (thư mục de_thi)" % (so_on, so_ngoai))
    if chuyen or trung:
        print("     • Đã chuyển %d câu Toán nằm nhầm trong Ngữ văn sang môn Toán (bỏ %d câu trùng)" % (chuyen, trung))
    for cb in canh_bao:
        print("     ⚠️ de_thi/" + cb)

# ==============================================================
# NÂNG CẤP TÍCH HỢP: LÝ THUYẾT, VIDEO, TỰ LUẬN, XÁO TRỘN, DỊCH
# ==============================================================

VIDEO_THEO_CHU_DE = {
    "[HK1 - Ch.I.1] Khái niệm phương trình và hệ hai phương trình bậc nhất hai ẩn": "https://www.youtube-nocookie.com/embed/urD-tacUVM4",
    "[HK1 - Ch.I.2] Giải hệ hai phương trình bậc nhất hai ẩn": "https://www.youtube-nocookie.com/embed/oQa-SC8V7s0",
    "[HK1 - Ch.I.3] Giải bài toán bằng cách lập hệ phương trình": "https://www.youtube-nocookie.com/embed/42YgE2lfWtU",
    "[HK1 - Ch.II.1] Phương trình tích và phương trình chứa ẩn ở mẫu": "https://www.youtube-nocookie.com/embed/D4_am9Bgb_g",
    "[HK1 - Ch.II.2] Bất đẳng thức và bất phương trình bậc nhất một ẩn": "https://www.youtube-nocookie.com/embed/5J7SK3i8ioM",
    "[HK1 - Ch.III] Căn bậc hai, căn bậc ba và rút gọn biểu thức": "https://www.youtube-nocookie.com/embed/pm2c0dP4QFc",
    "[HK1 - Ch.IV.1] Hệ thức lượng trong tam giác vuông": "https://www.youtube-nocookie.com/embed/oO2VcndYauA",
    "[HK1 - Ch.IV.2] Tỉ số lượng giác của góc nhọn": "https://www.youtube-nocookie.com/embed/hFI8wkqMXCo",
    "[HK1 - Ch.V.1] Tính đối xứng và quan hệ vuông góc trong đường tròn": "https://www.youtube-nocookie.com/embed/rKvE22p4zxw",
    "[HK1 - Ch.V.2] Vị trí tương đối và tiếp tuyến của đường tròn": "https://www.youtube-nocookie.com/embed/NcTlTfo68uM",
    "[HK2 - Ch.VI.1] Hàm số y = ax² (a ≠ 0)": "https://www.youtube-nocookie.com/embed/TorAMk-tGN8",
    "[HK2 - Ch.VI.2] Phương trình bậc hai một ẩn": "https://www.youtube-nocookie.com/embed/_FeAeyoYPEo",
    "[HK2 - Ch.VI.3] Định lí Vi-ét và tìm hai số biết tổng, tích": "https://www.youtube-nocookie.com/embed/LKJOoYdEdNQ",
    "[HK2 - Ch.VII] Thu thập số liệu, bảng tần số và biểu đồ": "https://www.youtube-nocookie.com/embed/9C9PgEigXOw",
    "[HK2 - Ch.VIII] Xác suất của biến cố trong mô hình đơn giản": "https://www.youtube-nocookie.com/embed/mANYqNcEvrk",
    "[HK2 - Ch.IX] Đường tròn ngoại tiếp, nội tiếp và tứ giác nội tiếp": "https://www.youtube-nocookie.com/embed/weSUBtYo-6M",
    "[HK2 - Ch.X] Hình trụ, hình nón và hình cầu": "https://www.youtube-nocookie.com/embed/gVQ3sEpbklA",
    "[HK1 - Bài 1] Thế giới kì ảo": "https://www.youtube-nocookie.com/embed/zMIFHLxUCA0",
    "[HK1 - Bài 2] Những cung bậc tâm trạng": "https://www.youtube-nocookie.com/embed/Sj7FufmVhy4",
    "[HK1 - Bài 3] Hồn nước nằm trong tiếng mẹ cha": "https://www.youtube-nocookie.com/embed/TNBS8fgpbgs",
    "[HK1 - Bài 4] Khám phá vẻ đẹp văn chương": "https://www.youtube-nocookie.com/embed/VVyDze3ABqk",
    "[HK1 - Bài 5] Đối diện với nỗi đau": "https://www.youtube-nocookie.com/embed/oWUw1QPXwBc",
    "[HK1 - Kỹ năng] Đọc hiểu thơ": "https://www.youtube-nocookie.com/embed/T-Qv_vC-E50",
    "[HK2 - Bài 6] Nghệ thuật chuyển thể": "https://www.youtube-nocookie.com/embed/gickFnefwDI",
    "[HK2 - Bài 7] Hành trình khám phá sự thật": "https://www.youtube-nocookie.com/embed/D5Ju6HXLh6U",
    "[HK2 - Bài 8] Tiếng nói của lương tri": "https://www.youtube-nocookie.com/embed/UgBt1dB0QYE",
    "[HK2 - Kỹ năng] Viết bài nghị luận xã hội": "https://www.youtube-nocookie.com/embed/kdX7Cohn1aA",
    "[HK2 - Bài 9] Đi tới những chân trời mới": "https://www.youtube-nocookie.com/embed/1mh8tej94To",
    "[HK2 - Bài 10] Những di tích lịch sử và danh thắng": "https://www.youtube-nocookie.com/embed/r3pnuAXdiSs",
    "[HK2 - Kỹ năng] Nói và nghe": "https://www.youtube-nocookie.com/embed/eG861KYWNWE",
    "[HK1 - Unit 1] Local community": "https://www.youtube-nocookie.com/embed/J1A5ySaoV5w",
    "[HK1 - Unit 2] City life": "https://www.youtube-nocookie.com/embed/15aQUym5kns",
    "[HK1 - Unit 3] Healthy living for teens": "https://www.youtube-nocookie.com/embed/GR49OZkq1cU",
    "[HK1 - Unit 4] Remembering the past": "https://www.youtube-nocookie.com/embed/Evt7HyRyQnM",
    "[HK1 - Unit 5] Our experiences": "https://www.youtube-nocookie.com/embed/_LwdJbfpkJI",
    "[HK1 - Unit 6] Vietnamese lifestyle: then and now": "https://www.youtube-nocookie.com/embed/sfDl1jSy95g",
    "[HK2 - Unit 7] Natural wonders of the world": "https://www.youtube-nocookie.com/embed/wG3OtjJaEKI",
    "[HK2 - Unit 8] Tourism": "https://www.youtube-nocookie.com/embed/fetoiOT_R8g",
    "[HK2 - Unit 9] Global warming": "https://www.youtube-nocookie.com/embed/HYgqoJqcvBw",
    "[HK2 - Unit 10] Space": "https://www.youtube-nocookie.com/embed/gHh_CCewSZU",
    "[HK2 - Unit 11] Changing roles in society": "https://www.youtube-nocookie.com/embed/q23eiy7zQvo",
    "[HK2 - Unit 12] Career choices": "https://www.youtube-nocookie.com/embed/P4BdVX7R6DE",
}


def _bt(ten, noi_dung):
    return {"ten": ten, "noi_dung": noi_dung, "video": VIDEO_THEO_CHU_DE[ten]}


LY_THUYET_NANG_CAP = {
    "toan": [
        _bt("[HK1 - Ch.I.1] Khái niệm phương trình và hệ hai phương trình bậc nhất hai ẩn", """
<ul>
<li><b>Phương trình bậc nhất một ẩn:</b> dạng <span class="ct">ax + b = 0</span> với <span class="ct">a ≠ 0</span>. Nghiệm là <span class="ct">x = −b/a</span>.</li>
<li><b>Phương trình bậc nhất hai ẩn:</b> dạng <span class="ct">ax + by = c</span>, trong đó a, b không đồng thời bằng 0. Mỗi cặp (x; y) thỏa mãn là một nghiệm.</li>
<li><b>Hệ hai phương trình bậc nhất hai ẩn:</b> gồm hai phương trình bậc nhất hai ẩn. Cặp (x; y) là nghiệm chung nếu thỏa mãn đồng thời cả hai phương trình.</li>
<li>Hệ có thể có một nghiệm, vô số nghiệm hoặc không có nghiệm. Khi hai đường thẳng biểu diễn hai phương trình trùng nhau thì hệ có vô số nghiệm; khi song song thì hệ vô nghiệm.</li>
<li>Điều kiện của ẩn trong bài toán thường gắn với miền giá trị: số tự nhiên, số dương, tuổi, độ dài, số lượng...</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Hệ {x + y = 5; x − y = 1} có nghiệm (3; 2) vì 3 + 2 = 5 và 3 − 2 = 1.</div>
<div class="vd"><b>Bài tập nhanh:</b> Kiểm tra xem (1; 4) có phải nghiệm của hệ {x + y = 5; 2x − y = −2} hay không.</div>
"""),
        _bt("[HK1 - Ch.I.2] Giải hệ hai phương trình bậc nhất hai ẩn", """
<ul>
<li><b>Phương pháp thế:</b> từ một phương trình biểu diễn một ẩn theo ẩn kia, rồi thế vào phương trình còn lại. Sau khi tìm một ẩn, thế ngược lại để tìm ẩn còn lại.</li>
<li><b>Phương pháp cộng đại số:</b> nhân mỗi phương trình với một số thích hợp để hệ số của một ẩn bằng nhau hoặc đối nhau, sau đó cộng hoặc trừ hai phương trình.</li>
<li>Luôn kiểm tra nghiệm bằng cách thế vào cả hai phương trình ban đầu.</li>
<li>Nếu sau biến đổi được mệnh đề sai thì hệ vô nghiệm; nếu được mệnh đề đúng thì hệ có vô số nghiệm.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> {2x + y = 7; x − y = 2}. Cộng hai phương trình được 3x = 9 nên x = 3. Thế vào x − y = 2 được y = 1.</div>
<div class="vd"><b>Lỗi thường gặp:</b> Đổi dấu nhân cả hai vế nhưng quên đổi dấu các hạng trong dấu ngoặc.</div>
"""),
        _bt("[HK1 - Ch.I.3] Giải bài toán bằng cách lập hệ phương trình", """
<ul>
<li><b>Bước 1 - Chọn ẩn:</b> xác định rõ hai đại lượng cần tìm; ghi kèm đơn vị nếu có.</li>
<li><b>Bước 2 - Đặt điều kiện:</b> ẩn thường phải là số tự nhiên, số dương, tuổi hợp lệ...</li>
<li><b>Bước 3 - Lập hệ:</b> mỗi quan hệ trong đề tương ứng với một phương trình. Chú ý phân biệt tổng, hiệu, tích, tỉ lệ.</li>
<li><b>Bước 4 - Giải hệ:</b> dùng thế hoặc cộng đại số.</li>
<li><b>Bước 5 - Kiểm tra và kết luận:</b> đối chiếu điều kiện, trả lời đầy đủ cả hai ẩn.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Tổng hai số bằng 19, hiệu của số lớn và số nhỏ bằng 5. Đặt số lớn x, số nhỏ y: {x + y = 19; x − y = 5}. Nghiệm (12; 7).</div>
"""),
        _bt("[HK1 - Ch.II.1] Phương trình tích và phương trình chứa ẩn ở mẫu", """
<ul>
<li><b>Phương trình tích:</b> <span class="ct">A(x)B(x) = 0</span> ⇔ <span class="ct">A(x) = 0</span> hoặc <span class="ct">B(x) = 0</span>. Không được chia cả hai vế cho biểu thức có thể bằng 0.</li>
<li><b>Phương trình chứa ẩn ở mẫu:</b> trước hết phải xác định điều kiện mẫu thức khác 0.</li>
<li>Quy đồng mẫu, biến đổi về nhân tích, giải rồi loại các nghiệm làm mẫu bằng 0.</li>
<li>Với phương trình dạng <span class="ct">A/B = 0</span> (B ≠ 0), nghiệm thỏa mãn A = 0 và B ≠ 0.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> (2x − 1)(x + 3) = 0 ⇒ x = 1/2 hoặc x = −3.</div>
<div class="vd"><b>Ví dụ:</b> (x + 1)/(x − 2) = 2. Điều kiện x ≠ 2. Ta có x + 1 = 2x − 4 ⇒ x = 5, thỏa mãn điều kiện.</div>
"""),
        _bt("[HK1 - Ch.II.2] Bất đẳng thức và bất phương trình bậc nhất một ẩn", """
<ul>
<li><b>Tính chất:</b> cộng hoặc trừ cùng một số ở hai vế giữ nguyên chiều bất đẳng thức.</li>
<li>Nhân hoặc chia hai vế với số dương giữ nguyên chiều; nhân hoặc chia với số âm phải đổi chiều.</li>
<li><b>Bất phương trình bậc nhất:</b> dạng <span class="ct">ax + b &gt; 0</span>, <span class="ct">≥ 0</span>, <span class="ct">&lt; 0</span> hoặc <span class="ct">≤ 0</span> với a ≠ 0.</li>
<li>Tập nghiệm thường là một nửa khoảng, có thể bao gồm hoặc không bao gồm điểm biên. Biểu diễn trên trục số bằng đường tròn đặc khi lấy điểm biên, đường tròn rỗng khi không lấy.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> −3x + 5 ≤ 11 ⇒ −3x ≤ 6. Chia cho −3 và đổi chiều: x ≥ −2.</div>
"""),
        _bt("[HK1 - Ch.III] Căn bậc hai, căn bậc ba và rút gọn biểu thức", """
<ul>
<li><b>Căn bậc hai số học:</b> √a xác định với a ≥ 0 và √a ≥ 0. Hằng đẳng thức quan trọng: <span class="ct">√(a²) = |a|</span>.</li>
<li><b>Tính chất:</b> √(AB) = √A·√B với A, B ≥ 0; √(A/B) = √A/√B với A ≥ 0, B &gt; 0.</li>
<li><b>Đưa thừa số ra ngoài:</b> nếu A ≥ 0 thì √(A²B) = A√B. Muốn đưa vào trong, nhân thừa số vào dưới dấu căn và bình phương nó.</li>
<li><b>Trục căn thức ở mẫu:</b> nhân tử và mẫu với biểu thức liên hợp, ví dụ <span class="ct">1/(√a − √b) = (√a + √b)/(a − b)</span> khi a ≠ b.</li>
<li><b>Căn bậc ba:</b> ³√a tồn tại với mọi số thực a và ³√(a³) = a. Căn bậc ba không mang dấu tuyệt đối như căn bậc hai.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> √48 − √27 = 4√3 − 3√3 = √3.</div>
<div class="vd"><b>Ví dụ:</b> √(3 − √10)² = |3 − √10| = √10 − 3 vì 3 &lt; √10.</div>
"""),
        _bt("[HK1 - Ch.IV.1] Hệ thức lượng trong tam giác vuông", """
<ul>
<li>Cho tam giác ABC vuông tại A, đường cao AH lên BC. Gọi BC = a, AB = c, AC = b; CH = b', BH = c', AH = h.</li>
<li><b>Pi-ta-go:</b> <span class="ct">a² = b² + c²</span>.</li>
<li><b>Hệ thức cạnh góc vuông:</b> <span class="ct">b² = a·b'</span> và <span class="ct">c² = a·c'</span>.</li>
<li><b>Hệ thức đường cao:</b> <span class="ct">h² = b'·c'</span>.</li>
<li>Các hệ thức tương đương: <span class="ct">a·h = b·c</span>; <span class="ct">1/h² = 1/b² + 1/c²</span>.</li>
<li>Khi giải bài toán, hãy vẽ hình, gọi đúng cạnh và hình chiếu trước khi áp dụng công thức.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Tam giác vuông có hai cạnh góc vuông 6 cm và 8 cm. Cạnh huyền bằng 10 cm.</div>
"""),
        _bt("[HK1 - Ch.IV.2] Tỉ số lượng giác của góc nhọn", """
<ul>
<li>Trong tam giác vuông, với góc nhọn α: <span class="ct">sin α = đối/huyền</span>, <span class="ct">cos α = kề/huyền</span>, <span class="ct">tan α = đối/kề</span>, <span class="ct">cot α = kề/đối</span>.</li>
<li>Góc nhọn có sin và cos đều nhỏ hơn 1; tan và cot có thể lớn hơn 1.</li>
<li>Hệ thức <span class="ct">sin²α + cos²α = 1</span>; <span class="ct">tan α = sin α/cos α</span>; <span class="ct">tan α·cot α = 1</span>.</li>
<li>Hai góc phụ nhau α + β = 90° thì <span class="ct">sin α = cos β</span>, <span class="ct">cos α = sin β</span>, <span class="ct">tan α = cot β</span>.</li>
<li>Một số giá trị thường dùng: sin30° = 1/2, cos30° = √3/2, tan30° = √3/3; sin45° = cos45° = √2/2; sin60° = √3/2, cos60° = 1/2.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Biết cạnh đối góc 30° bằng 5 cm thì cạnh huyền bằng 10 cm vì sin30° = 5/h.</div>
"""),
        _bt("[HK1 - Ch.V.1] Tính đối xứng và quan hệ vuông góc trong đường tròn", """
<ul>
<li>Đường tròn có tâm đối xứng là tâm đường tròn; mọi đường thẳng đi qua tâm là trục đối xứng.</li>
<li>Đường kính vuông góc với dây thì đi qua trung điểm của dây; ngược lại, đường đi qua trung điểm dây và vuông góc với dây thì đi qua tâm.</li>
<li>Nếu dây AB vuông góc đường kính CD tại H thì <span class="ct">AH = BH</span> và các cung AC, CB bằng nhau.</li>
<li>Với bán kính R và khoảng cách d từ tâm đến dây, nửa độ dài dây bằng <span class="ct">√(R² − d²)</span>, nên độ dài dây là <span class="ct">2√(R² − d²)</span>.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Đường tròn bán kính 5 cm, khoảng cách từ tâm đến dây là 3 cm. Nửa dây bằng 4 cm nên dây dài 8 cm.</div>
"""),
        _bt("[HK1 - Ch.V.2] Vị trí tương đối và tiếp tuyến của đường tròn", """
<ul>
<li>Đường thẳng và đường tròn (O; R) có khoảng cách từ O đến đường thẳng là d: cắt nhau hai điểm nếu d &lt; R; tiếp xúc nếu d = R; không giao nhau nếu d &gt; R.</li>
<li>Tiếp tuyến tại điểm A vuông góc với bán kính OA. Đoạn từ điểm P ngoài đường tròn đến tiếp điểm A có độ dài <span class="ct">PA = √(OP² − R²)</span>.</li>
<li>Hai tiếp tuyến từ một điểm ngoài bằng nhau; tia nối điểm đó với tâm là tia phân giác của góc tạo bởi hai tiếp tuyến và góc tạo bởi hai bán kính đến tiếp điểm.</li>
<li>Hai đường tròn có thể ngoài nhau, tiếp xúc ngoài, cắt nhau, tiếp xúc trong hoặc chứa nhau; so sánh d = OO' với R + r và |R − r|.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Điểm P cách tâm O 13 cm, đường tròn có bán kính 5 cm. Tiếp tuyến PA dài √(13² − 5²) = 12 cm.</div>
"""),
        _bt("[HK2 - Ch.VI.1] Hàm số y = ax² (a ≠ 0)", """
<ul>
<li>Đồ thị hàm số <span class="ct">y = ax²</span> là parabol đi qua gốc tọa độ O(0; 0), nhận trục Oy làm trục đối xứng.</li>
<li>Nếu a &gt; 0, parabol bề lõm lên, hàm số đồng biến trên (0; +∞), nghịch biến trên (−∞; 0), đạt giá trị nhỏ nhất bằng 0 tại x = 0.</li>
<li>Nếu a &lt; 0, parabol bề lõm xuống, hàm số đồng biến trên (−∞; 0), nghịch biến trên (0; +∞), đạt giá trị lớn nhất bằng 0 tại x = 0.</li>
<li>|a| càng lớn thì parabol càng hẹp; |a| càng nhỏ thì parabol càng rộng.</li>
<li>Phương trình <span class="ct">ax² = b</span> có nghiệm khi b/a ≥ 0. Khi b = 0 có nghiệm kép x = 0.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Với y = 2x², các điểm (0; 0), (1; 2), (−1; 2), (2; 8), (−2; 8) giúp vẽ parabol.</div>
"""),
        _bt("[HK2 - Ch.VI.2] Phương trình bậc hai một ẩn", """
<ul>
<li>Dạng chuẩn: <span class="ct">ax² + bx + c = 0</span> với a ≠ 0. Biệt thức <span class="ct">Δ = b² − 4ac</span>.</li>
<li>Δ &gt; 0: hai nghiệm phân biệt <span class="ct">x₁,₂ = (−b ± √Δ)/(2a)</span>.</li>
<li>Δ = 0: nghiệm kép <span class="ct">x₁ = x₂ = −b/(2a)</span>. Δ &lt; 0: vô nghiệm.</li>
<li>Các cách giải: dùng công thức nghiệm, nhân tích, đưa về dạng (x + m)² = n, hoặc đặt ẩn phụ khi phương trình có dạng đối xứng.</li>
<li>Với bài toán thực tế, phải kiểm tra nghiệm có thỏa điều kiện hay không.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> x² − 5x + 6 = 0 có Δ = 1 và hai nghiệm x = 2, x = 3.</div>
"""),
        _bt("[HK2 - Ch.VI.3] Định lí Vi-ét và tìm hai số biết tổng, tích", """
<ul>
<li>Với phương trình <span class="ct">ax² + bx + c = 0</span>, nếu có hai nghiệm x₁, x₂ thì <span class="ct">x₁ + x₂ = −b/a</span> và <span class="ct">x₁·x₂ = c/a</span>.</li>
<li>Ngược lại, hai số x₁, x₂ là nghiệm của <span class="ct">X² − SX + P = 0</span>, với S = x₁ + x₂ và P = x₁·x₂, khi S² − 4P ≥ 0.</li>
<li>Vi-ét giúp tính nhanh biểu thức đối xứng như <span class="ct">x₁² + x₂² = S² − 2P</span>; <span class="ct">1/x₁ + 1/x₂ = S/P</span> nếu P ≠ 0.</li>
<li>Không áp dụng công thức nghiệm khi chưa chắc phương trình có hai nghiệm; cần kiểm tra Δ trước trong một số dạng bài.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Tìm hai số có tổng 13 và tích 36. Phương trình X² − 13X + 36 = 0 có nghiệm 4 và 9.</div>
"""),
        _bt("[HK2 - Ch.VII] Thu thập số liệu, bảng tần số và biểu đồ", """
<ul>
<li>Dữ liệu thống kê thường được thu thập bằng khảo sát, đo đạc, thống kê. Cần chọn phạm vi và cỡ mẫu phù hợp.</li>
<li><b>Bảng tần số:</b> liệt kê các giá trị hoặc khoảng giá trị và số lần xuất hiện. Tổng tần số bằng cỡ mẫu N.</li>
<li><b>Biểu đồ tần số:</b> biểu diễn trực quan bằng cột, đoạn thẳng hoặc đường thẳng; cột càng cao thể hiện tần số càng lớn.</li>
<li><b>Tần số tương đối:</b> <span class="ct">fᵢ = mᵢ/N</span>; nếu tính phần trăm thì nhân 100%. Tổng các tần số tương đối bằng 1.</li>
<li>Khi so sánh các biểu đồ, cần xét cả cỡ mẫu, thang đo và đơn vị; không chỉ nhìn chiều cao cột.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Lớp có 40 học sinh, 10 học sinh thích môn Toán. Tần số tương đối là 10/40 = 0,25 = 25%.</div>
"""),
        _bt("[HK2 - Ch.VIII] Xác suất của biến cố trong mô hình đơn giản", """
<ul>
<li><b>Không gian mẫu</b> là tập hợp tất cả kết quả có thể xảy ra của một phép thử ngẫu nhiên.</li>
<li><b>Biến cố</b> là tập con của không gian mẫu. Xác suất của biến cố A trong mô hình đồng khả năng là <span class="ct">P(A) = n(A)/n(Ω)</span>.</li>
<li>Xác suất luôn nằm trong khoảng [0; 1]. Biến cố chắc chắn có xác suất 1, biến cố không thể có xác suất 0.</li>
<li>Khi gieo xúc xắc cân đối hoặc rút thẻ ngẫu nhiên từ hộp khuấy đều, các kết quả thường được coi là đồng khả năng.</li>
<li>Phải phân biệt "có ít nhất một" với "đúng một"; dùng phần bù hoặc liệt kê để tránh đếm trùng.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Gieo một xúc xắc, xác suất xuất hiện số chẵn là 3/6 = 1/2.</div>
"""),
        _bt("[HK2 - Ch.IX] Đường tròn ngoại tiếp, nội tiếp và tứ giác nội tiếp", """
<ul>
<li><b>Đường tròn ngoại tiếp tam giác</b> đi qua ba đỉnh; tâm là giao điểm ba đường trung tuyến, gọi là tâm ngoại tiếp.</li>
<li><b>Đường tròn nội tiếp tam giác</b> tiếp xúc với ba cạnh; tâm là giao điểm ba đường phân giác, gọi là tâm nội tiếp.</li>
<li>Đa giác đều có đường tròn ngoại tiếp và nội tiếp đồng tâm; mỗi đa giác đều có tâm quay và một số trục đối xứng tùy số cạnh.</li>
<li><b>Góc ở tâm</b> bằng hai lần góc nội tiếp cùng chắn một cung; góc nội tiếp chắn nửa đường tròn bằng 90°.</li>
<li><b>Tứ giác nội tiếp:</b> bốn đỉnh nằm trên một đường tròn; tổng hai góc đối bằng 180°. Điều kiện tương đương: một góc bằng góc đối của góc kề.</li>
<li><b>Phép quay:</b> giữ nguyên khoảng cách, chiều và độ dài; dùng để nhận biết hình có trục quay hoặc dựng hình đối xứng.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Trong tứ giác nội tiếp ABCD, nếu ∠A = 70° thì ∠C = 180° − 70° = 110°.</div>
"""),
        _bt("[HK2 - Ch.X] Hình trụ, hình nón và hình cầu", """
<ul>
<li><b>Hình trụ:</b> có hai đáy là hai đường tròn bằng nhau, đường sinh vuông góc trục. <span class="ct">Sₓq = 2πrh</span>; <span class="ct">V = πr²h</span>.</li>
<li><b>Hình nón:</b> có đáy là đường tròn, đỉnh và đường sinh l. <span class="ct">Sₓq = πrl</span>; <span class="ct">V = ⅓πr²h</span>, với <span class="ct">l² = r² + h²</span>.</li>
<li><b>Hình cầu:</b> có tâm O, bán kính R. Diện tích mặt cầu <span class="ct">S = 4πR²</span>; thể tích <span class="ct">V = ⁴⁄₃πR³</span>.</li>
<li>Trong bài toán thực tế, cần đổi đơn vị cho thống nhất trước khi tính, ví dụ 1 dm³ = 1 lít.</li>
<li>Khi tính diện tích vật liệu, có thể cần cộng diện tích đáy hoặc trừ các phần không cần phủ tùy yêu cầu.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Hình trụ r = 3 cm, h = 5 cm có Sₓq = 30π cm² và V = 45π cm³.</div>
"""),
    ],
    "van": [
        _bt("[HK1 - Bài 1] Thế giới kì ảo", """
<ul>
<li>Truyện truyền kì kết hợp yếu tố kì ảo, hoang đường với đời sống con người; nhân vật thường gặp thế lực siêu nhiên, phép màu hoặc hiện tượng lạ.</li>
<li>Cốt truyện có thể phi logic theo thực tế nhưng phản ánh khát vọng công lý, lòng nhân ái, sự phản kháng trước áp bức.</li>
<li>Khi phân tích, cần nêu yếu tố kì ảo, yếu tố thực, cách tác giả gửi gắm tư tưởng và hình tượng tiêu biểu.</li>
<li><b>Thực hành tiếng Việt:</b> từ Hán Việt, điển tích, điển cố, cách hiểu nghĩa theo ngữ cảnh.</li>
<li><b>Viết:</b> mở bài nêu vấn đề, thân bài giải thích và lý giải, kết bài khẳng định thái độ.</li>
</ul>
<div class="vd"><b>Gợi ý phân tích:</b> Phép màu trong truyện không chỉ tạo hồn hứng mà còn giúp người kể thể hiện mong ước tốt đẹp của con người.</div>
"""),
        _bt("[HK1 - Bài 2] Những cung bậc tâm trạng", """
<ul>
<li>Thơ trữ tình thường bộc lộ tình cảm, cảm xúc của người trước thiên nhiên, cuộc sống, con người.</li>
<li>Cần xác định mạch cảm xúc: trạng thái ban đầu, biến chuyển và kết quả; tìm hình ảnh, từ ngữ gây ấn tượng.</li>
<li>Thơ song thất lục bát có cấu trúc câu và vần chặt chẽ, nhịp điệu giàu biến cảm; phân tích cả nội dung lẫn hình thức.</li>
<li>Các biện pháp tu từ thường gặp: nhân hóa, so sánh, ẩn dụ, nói quá, nói giảm nói tránh.</li>
<li>Khi phân tích tác phẩm, tránh chỉ liệt kê biện pháp; phải chỉ ra tác dụng và liên hệ với cảm xúc của tác giả.</li>
</ul>
<div class="vd"><b>Ví dụ:</b> Một hình ảnh mưa có thể gợi nỗi buồn, sự cô đơn hoặc kỷ niệm; ý nghĩa phụ thuộc vào ngữ cảnh và giọng điệu bài thơ.</div>
"""),
        _bt("[HK1 - Bài 3] Hồn nước nằm trong tiếng mẹ cha", """
<ul>
<li>Truyện thơ Nôm có đặc điểm riêng về thể thơ, lời thoại, nhân vật, cốt truyện và tình huống truyện.</li>
<li>Người đọc cần nhận diện lời người kể, lời nhân vật, sự chuyển đổi góc nhìn và thái độ của tác giả.</li>
<li>Cảnh ngụ tình là tình huống đối thoại hoặc lời thoại hàm chứa tâm trạng, quan hệ nhân vật thay vì chỉ miêu tả cảnh vật.</li>
<li>Chú ý dẫn trực tiếp, dẫn gián tiếp, trích dẫn; dùng dấu câu và động từ tường thuật để làm rõ cách trích dẫn.</li>
<li>Khi viết, cần dẫn chứng ngắn gọn, chính xác và giải thích chứng minh cho luận điểm.</li>
</ul>
<div class="vd"><b>Gợi ý:</b> Phân tích một lời thoại tiêu biểu bằng cách nêu người nói, người nghe, hoàn cảnh, nội dung và tâm trạng.</div>
"""),
        _bt("[HK1 - Bài 4] Khám phá vẻ đẹp văn chương", """
<ul>
<li>Văn nghị luận có luận đề, luận điểm, lí lẽ và bằng chứng. Luận điểm phải đúng, rõ, gắn với luận đề chung.</li>
<li>Lí lẽ giải thích vì sao luận điểm đúng; bằng chứng có thể là sự việc, số liệu, câu chuyện, tác phẩm.</li>
<li>Cách lập luận cơ bản: diễn giải, phân tích, so sánh, bác bỏ, tổng hợp.</li>
<li>Một bài văn tốt cần có thái độ rõ ràng của người viết, ngôn ngữ phù hợp với người đọc.</li>
<li>Không nên lặp lại cùng một ý; mỗi đoạn nên tập trung vào một luận điểm.</li>
</ul>
<div class="vd"><b>Dàn ý gợi ý:</b> Mở bài: dẫn dắt và nêu luận đề. Thân bài: hai hoặc ba luận điểm có lý và chứng. Kết bài: khẳng định giá trị và lời kêu gọi phù hợp.</div>
"""),
        _bt("[HK1 - Bài 5] Đối diện với nỗi đau", """
<ul>
<li>Kịch là loại hình văn học thể hiện qua hành động và lời thoại trên sân khấu.</li>
<li>Xung đột kịch là mâu thuẫn giữa các nhân vật hoặc trong nội tâm nhân vật; diễn tiến qua các tình huống.</li>
<li>Lời thoại giúp thể hiện tính cách, mối quan hệ và tư tưởng; hành động, sân khấu, âm nhạc góp phần tạo ý nghĩa.</li>
<li>Khi phân tích tác phẩm, cần xác định kết cấu, tuyến truyện, nhân vật và chủ đề.</li>
<li>Không chỉ kể lại cốt truyện; phải giải thích cách nghệ thuật làm nên giá trị của tác phẩm.</li>
</ul>
<div class="vd"><b>Gợi ý:</b> Liên hệ tình huống truyện với xung đột giữa cá tính, đạo đức và hoàn cảnh lịch sử.</div>
"""),
        _bt("[HK1 - Kỹ năng] Đọc hiểu thơ", """
<ul>
<li>Đọc kĩ đề, xác định tên bài, tác giả, thể thơ, phong cách.</li>
<li>Tìm từ khóa, hình ảnh, biện pháp tu từ, giọng điệu và cấu trúc câu thơ.</li>
<li>Xác định chủ thể trữ tình, đối tượng được nói tới và mối quan hệ giữa chúng.</li>
<li>Nêu cảm xúc chủ đạo, sau đó chỉ ra các cung bậc chuyển biến nếu có.</li>
<li>Giải thích ý nghĩa bằng cách kết hợp chứng minh từ văn bản, không tách rời hình thức và nội dung.</li>
</ul>
<div class="vd"><b>Khung trả lời:</b> Hình ảnh/biện pháp → đặc điểm → tác dụng → cảm xúc/chủ đề.</div>
"""),
        _bt("[HK2 - Bài 6] Nghệ thuật chuyển thể", """
<ul>
<li>Chuyển thể là biến một tác phẩm từ thể loại này sang thể loại khác, ví dụ văn bản thành kịch, điện ảnh, hội họa.</li>
<li>Cần so sánh yếu tố được giữ lại và yếu tố được sáng tạo: cốt truyện, nhân vật, không gian, thời gian, ngôn ngữ.</li>
<li>Mỗi thể loại có phương tiện biểu hiện riêng; sự thay đổi phương tiện có thể làm phong phú thêm ý nghĩa tác phẩm.</li>
<li>Phân tích cả điểm giống và khác, không chỉ kể nội dung bản chuyển thể.</li>
</ul>
<div class="vd"><b>Gợi ý:</b> Lời văn được chuyển thành hình ảnh, ánh sáng, âm thanh hoặc hành động sân khấu như thế nào?</div>
"""),
        _bt("[HK2 - Bài 7] Hành trình khám phá sự thật", """
<ul>
<li>Truyện trinh thám thường có tội ác hay bí ẩn, manh mối, quá trình điều tra và phát hiện sự thật.</li>
<li>Người đọc cần theo dõi trình tự sự kiện, các chi tiết manh mối và suy luận logic.</li>
<li>Tác giả có thể che giấu thông tin, đánh lạc hướng hoặc để nhân vật suy luận sai trước khi đi đến kết quả.</li>
<li>Cần đánh giá tính thuyết phục của manh mối và sự logic của lời giải.</li>
<li>Chủ đề có thể vượt ra ngoài vụ án để phản ánh con người, đạo đức và xã hội.</li>
</ul>
<div class="vd"><b>Gợi ý:</b> Chọn một manh mối, giải thích vai trò của nó trong quá trình phá án và tâm trạng nhân vật.</div>
"""),
        _bt("[HK2 - Bài 8] Tiếng nói của lương tri", """
<ul>
<li>Văn bản nghị luận xã hội thường bàn về một vấn đề của đời sống: đạo đức, giáo dục, môi trường, công nghệ.</li>
<li>Xác định vấn đề, quan điểm của người viết, các luận điểm và bằng chứng.</li>
<li>Thái độ có thể đồng tình, phản đối, cảnh tỉnh hoặc kêu gọi hành động.</li>
<li>Cần đánh giá tính thuyết phục của lập luận và sự phù hợp của dẫn chứng.</li>
<li>Khi viết bài mới, chọn vấn đề gần gũi, có phạm vi rõ ràng và khả năng lấy chứng minh.</li>
</ul>
<div class="vd"><b>Dàn ý:</b> Vấn đề → nguyên nhân → hậu quả → giải pháp → trách nhiệm cá nhân và cộng đồng.</div>
"""),
        _bt("[HK2 - Kỹ năng] Viết bài nghị luận xã hội", """
<ul>
<li><b>Mở bài:</b> dẫn dắt tự nhiên, giới hạn vấn đề và nêu quan điểm.</li>
<li><b>Thân bài:</b> mỗi đoạn có một ý chính; lập luận phải đi từ giải thích đến chứng minh, liên hệ.</li>
<li><b>Bài văn nghị luận về một vấn đề cần giải quyết</b> cần phân tích nguyên nhân, hậu quả và đề xuất giải pháp khả thi.</li>
<li><b>Bài văn nghị luận về một tư tưởng, đạo lý</b> cần làm rõ khái niệm, giá trị, biểu hiện và cách thực hành.</li>
<li><b>Kết bài:</b> khẳng định lại thông điệp, có lời kêu gọi phù hợp, tránh huỷ hoặc chung chung.</li>
</ul>
<div class="vd"><b>Mẹo:</b> Một dẫn chứng cụ thể có giá trị hơn nhiều câu khái quát; sau dẫn chứng phải giải thích nó chứng minh điều gì.</div>
"""),
        _bt("[HK2 - Bài 9] Đi tới những chân trời mới", """
<ul>
<li>Văn bản nhật dụng phục vụ mục đích giao tiếp, trao đổi thông tin hoặc tổ chức hoạt động.</li>
<li>Cần xác định người viết, người nhận, mục đích và kênh giao tiếp.</li>
<li>Thư, biểu mẫu, thông báo, báo cáo có cấu trúc và phong cách riêng; ngôn ngữ phải rõ, lịch sự, chính xác.</li>
<li>Văn bản đa phương thức kết hợp lời văn với hình ảnh, bảng biểu, âm thanh; mỗi phương tiện có tác dụng riêng.</li>
<li>Khi viết, hãy kiểm tra thông tin, chính tả, định dạng và tính phù hợp với người nhận.</li>
</ul>
<div class="vd"><b>Gợi ý viết thư:</b> Chào hỏi → nêu mục đích → triển khai nội dung → cảm ơn/chúc hỏi → ký tên.</div>
"""),
        _bt("[HK2 - Bài 10] Những di tích lịch sử và danh thắng", """
<ul>
<li>Văn bản thông tin cung cấp kiến thức về địa điểm, lịch sử, kiến trúc, cảnh quan hoặc giá trị văn hóa.</li>
<li>Thuyết minh trả lời các câu hỏi: cái gì, ở đâu, khi nào, như thế nào, có giá trị ra sao.</li>
<li>Cấu trúc thường gồm: giới thiệu chung → đặc điểm → giá trị → cách bảo vệ, phát huy.</li>
<li>Có thể kết hợp số liệu, niên đại, tên riêng và hình ảnh để tăng tính thuyết phục.</li>
<li>Khi nói hoặc viết, cần thể hiện sự trân trọng và trách nhiệm bảo vệ di sản.</li>
</ul>
<div class="vd"><b>Dàn ý mẫu:</b> Vị trí và lịch sử → nét kiến trúc nổi bật → giá trị lịch sử/văn hóa → hoạt động bảo tồn phù hợp.</div>
"""),
        _bt("[HK2 - Kỹ năng] Nói và nghe", """
<ul>
<li>Khi nghe, xác định chủ đề, người nói, mục đích và các thông tin chính; ghi lại từ khóa.</li>
<li>Khi thuyết minh, chuẩn bị dàn ý, sắp xếp thông tin theo trình tự hợp lý.</li>
<li>Giọng nói cần rõ, vừa phải; dùng từ ngữ chính xác, tránh đọc quá nhanh.</li>
<li>Có thể dùng phương tiện phi ngôn ngữ như hình ảnh, bảng biểu để minh họa.</li>
<li>Khi trao đổi, lắng nghe ý kiến khác và phản hồi lịch sự.</li>
</ul>
<div class="vd"><b>Khung thuyết minh:</b> Mở đầu thu hút → giới thiệu đối tượng → phân tích đặc điểm → nêu giá trị → kết thúc.</div>
"""),
    ],
    "anh": [
        _bt("[HK1 - Unit 1] Local community", """
<ul>
<li><b>Từ vựng:</b> nghề nghiệp, dịch vụ địa phương, địa điểm trong cộng đồng, hoạt động tình nguyện.</li>
<li><b>Ngữ pháp:</b> question words before to-infinitives: <i>where to go, what to do, how to get there, when to start</i>.</li>
<li><b>Cụm động từ:</b> <i>help out, give away, set up, clean up, look after</i>.</li>
<li><b>Giao tiếp:</b> hỏi và chỉ dẫn địa điểm, mời gọi tham gia hoạt động cộng đồng.</li>
<li><b>Ví dụ:</b> Could you tell me <i>where to buy fresh vegetables</i>? We need more volunteers <i>to help out</i> at the library.</li>
</ul>
"""),
        _bt("[HK1 - Unit 2] City life", """
<ul>
<li><b>Từ vựng:</b> đời sống đô thị, giao thông, nhà ở, tiện ích, vấn đề đô thị.</li>
<li><b>Ngữ pháp:</b> so sánh kép với <i>the + comparative ..., the + comparative ...</i>, ví dụ <i>The more convenient public transport is, the fewer private cars people use</i>.</li>
<li><b>So sánh hơn/kém:</b> ôn lại tính từ dài/ngắn, <i>more/less ... than</i>, <i>as ... as</i>.</li>
<li><b>Cụm động từ:</b> <i>get around, rush hour, take up, cut down on</i>.</li>
<li><b>Viết:</b> so sánh cuộc sống ở thành phố và nông thôn bằng hai đoạn văn có lập luận rõ.</li>
</ul>
"""),
        _bt("[HK1 - Unit 3] Healthy living for teens", """
<ul>
<li><b>Từ vựng:</b> sức khỏe thể chất, tinh thần, dinh dưỡng, thói quen, quản lí thời gian.</li>
<li><b>Ngữ pháp:</b> câu điều kiện loại 1: <i>If + S + V(s/es), S + will/can + V</i>.</li>
<li><b>Unless:</b> <i>unless = if ... not</i>. Ví dụ: <i>Unless you sleep enough, you will feel tired</i>.</li>
<li><b>Động từ khuyết thiếu:</b> <i>should, ought to, must, have to</i> để đưa ra lời khuyên hoặc yêu cầu.</li>
<li><b>Viết:</b> một kế hoạch sống khỏe trong 7 ngày với các hành động cụ thể.</li>
</ul>
"""),
        _bt("[HK1 - Unit 4] Remembering the past", """
<ul>
<li><b>Từ vựng:</b> kỷ niệm, di sản, lối sống trước đây, thay đổi.</li>
<li><b>Ngữ pháp:</b> câu ước <i>wish + past simple</i> diễn tả điều không có thật ở hiện tại: <i>I wish I knew the answer</i>.</li>
<li><b>Quá khứ tiếp diễn:</b> <i>was/were + V-ing</i>; dùng <i>when</i> cho hành động ngắn cắt ngang, <i>while</i> cho hành động đang diễn ra.</li>
<li><b>Ví dụ:</b> <i>While I was walking home, it started to rain</i>.</li>
<li><b>Kể chuyện:</b> sắp xếp sự việc theo mốc thời gian và dùng từ nối như <i>then, after that, finally</i>.</li>
</ul>
"""),
        _bt("[HK1 - Unit 5] Our experiences", """
<ul>
<li><b>Từ vựng:</b> trải nghiệm, du lịch, học tập, khám phá, cảm xúc.</li>
<li><b>Ngữ pháp:</b> hiện tại hoàn thành <i>have/has + V3</i> diễn tả trải nghiệm và kết quả liên hệ đến hiện tại.</li>
<li><b>Trạng từ:</b> <i>already, yet, just, ever, never, for, since</i>. Phân biệt <i>for</i> (khoảng thời gian) và <i>since</i> (mốc bắt đầu).</li>
<li><b>Ví dụ:</b> <i>I have visited Ha Long Bay once</i>; <i>She has lived here since 2020</i>.</li>
<li><b>Viết:</b> kể một trải nghiệm đáng nhớ theo trình tự, nêu bài học rút ra.</li>
</ul>
"""),
        _bt("[HK1 - Unit 6] Vietnamese lifestyle: then and now", """
<ul>
<li><b>Từ vựng:</b> thay đổi lối sống, gia đình, việc nhà, giao tiếp, truyền thống.</li>
<li><b>Ngữ pháp:</b> động từ theo sau bởi V-ing hoặc to-infinitive: <i>enjoy doing, want to do, decide to do, keep doing</i>.</li>
<li><b>So sánh thì:</b> dùng quá khứ đơn cho thói quen xưa, hiện tại đơn cho thói quen hiện tại.</li>
<li><b>Ví dụ:</b> People <i>used to write letters</i>, but now they often <i>send messages</i>.</li>
<li><b>Nói:</b> trình bày ba thay đổi quan trọng trong lối sống học sinh Việt Nam.</li>
</ul>
"""),
        _bt("[HK2 - Unit 7] Natural wonders of the world", """
<ul>
<li><b>Từ vựng:</b> kì quan thiên nhiên, địa chất, sinh vật, bảo vệ môi trường.</li>
<li><b>Ngữ pháp:</b> câu tường thuật dạng câu hỏi Yes/No và Wh-. Ví dụ: <i>She asked me if I had seen the cave</i>.</li>
<li>Khi tường thuật, lùi thì: <i>am/is → was; are → were; can → could; will → would</i>; đại từ và trạng từ thời gian cũng thay đổi theo ngữ cảnh.</li>
<li><b>Cụm từ:</b> <i>be famous for, be formed by, be home to, be in danger</i>.</li>
<li><b>Viết:</b> giới thiệu một kì quan và nêu cách bảo vệ nó.</li>
</ul>
"""),
        _bt("[HK2 - Unit 8] Tourism", """
<ul>
<li><b>Từ vựng:</b> du lịch, điểm đến, di sản, trải nghiệm, phát triển bền vững.</li>
<li><b>Ngữ pháp:</b> mệnh đề quan hệ xác định: <i>who, whom, which, that, whose, where</i>.</li>
<li><b>Phân biệt:</b> <i>who/that</i> cho người; <i>which/that</i> cho vật; <i>whose</i> chỉ sở hữu; <i>where</i> chỉ nơi chốn.</li>
<li><b>Ví dụ:</b> The guide <i>who showed us around</i> was very friendly. The village <i>where they live</i> is peaceful.</li>
<li><b>Viết:</b> một bài quảng bá du lịch có mở đầu hấp dẫn, thông tin cụ thể và lời kêu gọi.</li>
</ul>
"""),
        _bt("[HK2 - Unit 9] Global warming", """
<ul>
<li><b>Từ vựng:</b> hiệu ứng nhà kính, khí thải, năng lượng tái tạo, giảm thiểu rác thải.</li>
<li><b>Ngữ pháp:</b> câu bị động ở các thì thường gặp: <i>is/are + V3; was/were + V3; has/have been + V3</i>.</li>
<li><b>Ví dụ:</b> Many trees <i>are cut down</i> every year. A new recycling system <i>has been introduced</i>.</li>
<li><b>Cụm động từ:</b> <i>cut down, give off, take action, switch off, throw away</i>.</li>
<li><b>Viết:</b> đề xuất ba hành động giảm hiệu ứng nhà kính tại trường học.</li>
</ul>
"""),
        _bt("[HK2 - Unit 10] Space", """
<ul>
<li><b>Từ vựng:</b> không gian, vệ tinh, hành tinh, khám phá, công nghệ vũ trụ.</li>
<li><b>Ngữ pháp:</b> câu điều kiện loại 2: <i>If + S + V2/ed, S + would/could + V</i>.</li>
<li>Dùng loại 2 cho tình huống không có thật ở hiện tại hoặc giả định: <i>If there were no gravity, we would float</i>.</li>
<li><b>Phân biệt:</b> <i>was</i> thường dùng trong văn nói; <i>were</i> có thể dùng cho mọi chủ ngữ trong văn trang trọng.</li>
<li><b>Nói:</b> trình bày lợi ích và rủi ro của việc khám phá không gian.</li>
</ul>
"""),
        _bt("[HK2 - Unit 11] Changing roles in society", """
<ul>
<li><b>Từ vựng:</b> vai trò xã hội, bình đẳng giới, trách nhiệm, thay đổi gia đình.</li>
<li><b>Ngữ pháp:</b> động từ khiếm khuyết và biến đổi: <i>must → had to; can → could; should → should have + V3</i> để nói về quá khứ.</li>
<li><b>Ví dụ:</b> She <i>had to work harder</i> last year. You <i>should have told me earlier</i>.</li>
<li><b>Cụm từ:</b> <i>take responsibility for, play a role in, break down barriers, support equality</i>.</li>
<li><b>Viết:</b> nêu sự thay đổi vai trò của nam và nữ trong gia đình hiện đại.</li>
</ul>
"""),
        _bt("[HK2 - Unit 12] Career choices", """
<ul>
<li><b>Từ vựng:</b> nghề nghiệp, kỹ năng, định hướng, thị trường lao động.</li>
<li><b>Ngữ pháp:</b> câu điều kiện loại 3: <i>If + S + had + V3, S + would/could have + V3</i>.</li>
<li>Loại 3 diễn tả điều không xảy ra trong quá khứ: <i>If I had studied harder, I would have passed the exam</i>.</li>
<li><b>Cụm động từ:</b> <i>apply for, prepare for, take up, give up, work out</i>.</li>
<li><b>Viết:</b> một bức thư xin việc ngắn gồm mục đích, kỹ năng, kinh nghiệm và mong muốn phỏng vấn.</li>
</ul>
"""),
    ],
}


TU_LUAN_TOAN = [
    {"id": "t1", "hk": 1, "cau": "Giải hệ phương trình: {2x + y = 7; x − y = 2}.", "goi_y": "Cộng hai phương trình để khử y.", "dap_an": "Cộng hai phương trình: 3x = 9 nên x = 3. Thế vào x − y = 2 được y = 1. Nghiệm là (3; 1)."},
    {"id": "t2", "hk": 1, "cau": "Giải bài toán: Tổng hai số bằng 19, hiệu của số lớn và số nhỏ bằng 5. Tìm hai số đó.", "goi_y": "Đặt số lớn x, số nhỏ y và lập hệ theo tổng, hiệu.", "dap_an": "{x + y = 19; x − y = 5}. Cộng được 2x = 24 nên x = 12, y = 7. Hai số là 12 và 7."},
    {"id": "t3", "hk": 1, "cau": "Giải phương trình (2x − 1)(x + 3) = 0.", "goi_y": "Dùng tính chất tích bằng 0.", "dap_an": "2x − 1 = 0 hoặc x + 3 = 0, suy ra x = 1/2 hoặc x = −3."},
    {"id": "t4", "hk": 1, "cau": "Giải phương trình (x + 1)/(x − 2) = 2 và kiểm tra điều kiện xác định.", "goi_y": "Đặt mẫu khác 0 rồi quy đồng.", "dap_an": "Điều kiện x ≠ 2. x + 1 = 2(x − 2) ⇒ x = 5. Nghiệm x = 5 thỏa mãn điều kiện."},
    {"id": "t5", "hk": 1, "cau": "Giải bất phương trình −3x + 5 ≤ 11 và biểu diễn tập nghiệm trên trục số.", "goi_y": "Nhớ đổi chiều khi chia hai vế với số âm.", "dap_an": "−3x ≤ 6 ⇒ x ≥ −2. Tập nghiệm [−2; +∞), lấy điểm −2."},
    {"id": "t6", "hk": 1, "cau": "Rút gọn biểu thức √48 − √27 + √12.", "goi_y": "Đưa các thừa số chẵn ra ngoài dấu căn.", "dap_an": "√48 = 4√3, √27 = 3√3, √12 = 2√3. Kết quả 3√3."},
    {"id": "t7", "hk": 1, "cau": "Trục căn thức ở mẫu: 6/(√5 − 2).", "goi_y": "Nhân liên hợp √5 + 2 vào tử và mẫu.", "dap_an": "6(√5 + 2)/(5 − 4) = 6√5 + 12."},
    {"id": "t8", "hk": 1, "cau": "Tam giác vuông có hai cạnh góc vuông 6 cm và 8 cm. Tính cạnh huyền, đường cao và hai hình chiếu.", "goi_y": "Dùng Pi-ta-go rồi hệ thức cạnh góc vuông và đường cao.", "dap_an": "Cạnh huyền 10 cm. Gọi hình chiếu trên cạnh 6 là 3,6 cm; trên cạnh 8 là 6,4 cm. Đường cao 4,8 cm."},
    {"id": "t9", "hk": 1, "cau": "Cho góc nhọn α có sin α = 3/5. Tính cos α, tan α và cot α.", "goi_y": "Dùng sin²α + cos²α = 1 và tỉ số giữa sin, cos.", "dap_an": "cos α = 4/5, tan α = 3/4, cot α = 4/3."},
    {"id": "t10", "hk": 1, "cau": "Đường tròn (O; 5 cm), điểm P cách O 13 cm. Kẻ tiếp tuyến PA. Tính PA.", "goi_y": "Tam giác OAP vuông tại A.", "dap_an": "PA = √(OP² − OA²) = √(169 − 25) = 12 cm."},
    {"id": "t11", "hk": 2, "cau": "Cho hàm số y = −2x². Nêu đỉnh, trục đối xứng, chiều biến thiên và giá trị lớn nhất.", "goi_y": "Dùng tính chất parabol khi a < 0.", "dap_an": "Đỉnh O(0; 0), trục đối xứng Oy. Đồng biến trên (−∞; 0), nghịch biến trên (0; +∞), GTLN bằng 0 tại x = 0."},
    {"id": "t12", "hk": 2, "cau": "Giải phương trình x² − 5x + 6 = 0 bằng hai cách.", "goi_y": "Nhân tích và công thức nghiệm.", "dap_an": "x² − 5x + 6 = (x − 2)(x − 3) = 0. Hai nghiệm 2 và 3. Công thức nghiệm cho Δ = 1 và cùng kết quả."},
    {"id": "t13", "hk": 2, "cau": "Tìm hai số biết tổng bằng 13 và tích bằng 36.", "goi_y": "Lập phương trình X² − SX + P = 0.", "dap_an": "X² − 13X + 36 = 0 ⇒ X = 4 hoặc X = 9. Hai số là 4 và 9."},
    {"id": "t14", "hk": 2, "cau": "Phương trình x² − 3x − 10 = 0 có hai nghiệm x₁, x₂. Tính x₁² + x₂².", "goi_y": "Dùng Vi-ét: x₁² + x₂² = (x₁ + x₂)² − 2x₁x₂.", "dap_an": "x₁ + x₂ = 3, x₁x₂ = −10. x₁² + x₂² = 9 + 20 = 29."},
    {"id": "t15", "hk": 2, "cau": "Một lớp có 40 học sinh, 10 người thích Toán, 14 người thích Văn, 16 người thích Anh. Tính tần số tương đối của mỗi môn.", "goi_y": "Chia tần số cho cỡ mẫu 40.", "dap_an": "Toán 25%, Văn 35%, Anh 40%."},
    {"id": "t16", "hk": 2, "cau": "Gieo một xúc xắc cân đối. Tính xác suất xuất hiện số nguyên tố.", "goi_y": "Số nguyên tố trên xúc xắc là 2, 3, 5.", "dap_an": "Có 3 kết quả thuận lợi trên 6 kết quả, xác suất bằng 1/2."},
    {"id": "t17", "hk": 2, "cau": "Tứ giác ABCD nội tiếp đường tròn, góc A bằng 70°. Tính góc C và góc B biết góc D bằng 95°.", "goi_y": "Tổng hai góc đối trong tứ giác nội tiếp bằng 180°.", "dap_an": "∠C = 110°. ∠B = 180° − 95° = 85°."},
    {"id": "t18", "hk": 2, "cau": "Tính diện tích xung quanh và thể tích hình trụ có bán kính 3 cm, chiều cao 5 cm.", "goi_y": "Dùng Sxq = 2πrh và V = πr²h.", "dap_an": "Sxq = 30π cm², V = 45π cm³."},
    {"id": "t19", "hk": 2, "cau": "Hình nón có bán kính đáy 3 cm, chiều cao 4 cm. Tính đường sinh, diện tích xung quanh và thể tích.", "goi_y": "Tính đường sinh bằng Pi-ta-go rồi áp dụng công thức hình nón.", "dap_an": "Đường sinh 5 cm. Sxq = 15π cm², V = 12π cm³."},
    {"id": "t20", "hk": 2, "cau": "Một hình cầu có bán kính 3 cm. Tính diện tích mặt cầu và thể tích.", "goi_y": "Dùng S = 4πR² và V = 4/3πR³.", "dap_an": "S = 36π cm², V = 36π cm³."},
]


TU_LUAN_ANH = [
    {"id": "a1", "hk": 1, "cau": "Write a paragraph (80–100 words) about a useful place in your neighbourhood.", "yeu_cau": "Nêu địa điểm, dịch vụ, lý do hữu ích và cảm nhận của bạn.", "goi_y": "Opening: introduce the place. Body: describe services and people. Ending: explain why you like it.", "bai_mau": "There is a small community library near my house. It is a useful place because students can borrow books and study quietly. Volunteers also organise reading clubs at weekends. I often go there after school and borrow books about science. The library helps me learn new things and make friends."},
    {"id": "a2", "hk": 1, "cau": "Write two sentences using question words before to-infinitives.", "yeu_cau": "Dùng where, what hoặc how trước to + V.", "goi_y": "Ví dụ: I don't know where to go.", "bai_mau": "Could you tell me where to buy fresh vegetables? We need to decide what to do next."},
    {"id": "a3", "hk": 1, "cau": "Write a paragraph (100–120 words) comparing city life and countryside life.", "yeu_cau": "Dùng so sánh kép ít nhất một lần và nêu quan điểm.", "goi_y": "The more ..., the more ...; however; in my opinion.", "bai_mau": "City life offers more job opportunities, while the countryside is quieter and cleaner. The more convenient public transport is, the easier daily life becomes. However, traffic and pollution can be serious problems in cities. In my opinion, both places have advantages, but the best choice depends on each person's needs."},
    {"id": "a4", "hk": 1, "cau": "Write three sentences about healthy habits using first conditional.", "yeu_cau": "Mỗi câu có if + hiện tại đơn và will/can.", "goi_y": "If you sleep enough, you will feel better.", "bai_mau": "If you exercise regularly, you will stay healthy. If you eat more vegetables, you can improve your diet. If you sleep enough, you will concentrate better at school."},
    {"id": "a5", "hk": 1, "cau": "Write a short story (100–120 words) about a memorable childhood experience.", "yeu_cau": "Dùng quá khứ đơn, quá khứ tiếp diễn và từ nối thời gian.", "goi_y": "One day, while I was ..., I ...; then; finally.", "bai_mau": "One summer afternoon, while I was playing near a river, I saw a small bird fall from its nest. I called my brother, and we carefully put it back. The mother bird soon returned. It was a small event, but I still remember how happy we felt."},
    {"id": "a6", "hk": 1, "cau": "Write three sentences using present perfect with for, since or ever.", "yeu_cau": "Phân biệt for và since.", "goi_y": "I have lived here for five years. She has studied English since 2022.", "bai_mau": "I have lived in this city for five years. She has studied English since 2022. Have you ever visited a museum?"},
    {"id": "a7", "hk": 1, "cau": "Write a paragraph (100–120 words) about changes in Vietnamese teenagers' lifestyle.", "yeu_cau": "So sánh thì quá khứ và hiện tại, dùng used to.", "goi_y": "In the past, ...; nowadays, ...; however.", "bai_mau": "Vietnamese teenagers' lifestyle has changed a lot. In the past, they used to write letters and meet friends more often. Nowadays, they send messages and study online. Technology makes communication faster, but teenagers should still spend time with their families and take care of their health."},
    {"id": "a8", "hk": 2, "cau": "Write a paragraph (100–120 words) about a natural wonder in Viet Nam.", "yeu_cau": "Giới thiệu địa điểm, đặc điểm và cách bảo vệ.", "goi_y": "Ha Long Bay is famous for ...; It should be protected by ...", "bai_mau": "Ha Long Bay is one of the most famous natural wonders in Viet Nam. It is well known for thousands of limestone islands and clear water. The beautiful scenery attracts many visitors every year. However, tourism can create waste and damage the environment. We should protect the bay by reducing plastic waste and following local rules."},
    {"id": "a9", "hk": 2, "cau": "Write a reported question based on: He said to me, 'Do you like this city?'", "yeu_cau": "Chuyển sang câu tường thuật dạng Yes/No.", "goi_y": "Dùng asked + if/whether và lùi thì.", "bai_mau": "He asked me if I liked that city."},
    {"id": "a10", "hk": 2, "cau": "Write a paragraph (100–120 words) advertising a tourist destination to foreign visitors.", "yeu_cau": "Dùng mệnh đề quan hệ ít nhất hai lần.", "goi_y": "The place which ...; Visitors who ...; the town where ...", "bai_mau": "Hoi An is a charming town where history meets modern life. Visitors who come here can walk through old streets and try local food. The yellow houses, which were built many years ago, create a special atmosphere. You should visit at night when colourful lanterns light up the river."},
    {"id": "a11", "hk": 2, "cau": "Write a paragraph (100–120 words) suggesting ways for your school to reduce global warming.", "yeu_cau": "Dùng câu bị động ít nhất hai lần.", "goi_y": "Lights should be switched off; waste must be reduced.", "bai_mau": "Our school can help reduce global warming in several ways. Lights should be switched off when classrooms are empty. More trees should be planted around the school yard. Plastic bottles must be replaced with reusable bottles. If every student takes small actions, our school can become greener."},
    {"id": "a12", "hk": 2, "cau": "Write three second conditional sentences about space exploration.", "yeu_cau": "Mỗi câu có if + quá khứ và would/could.", "goi_y": "If there were no gravity, we would ...", "bai_mau": "If there were no gravity, we would float. If humans could live on Mars, we would learn more about space. If I were an astronaut, I would explore the Moon."},
    {"id": "a13", "hk": 2, "cau": "Write a paragraph (100–120 words) about changing roles in your family.", "yeu_cau": "Nêu thay đổi, lợi ích và trách nhiệm của các thành viên.", "goi_y": "In the past ...; Nowadays ...; Everyone should ...", "bai_mau": "Family roles have changed in recent years. In the past, fathers usually earned money and mothers did most housework. Nowadays, both parents work and share chores. Children also help with cleaning and cooking. These changes make family life fairer, but everyone should still spend time together and support one another."},
    {"id": "a14", "hk": 2, "cau": "Write a short application letter for a summer volunteer job.", "yeu_cau": "80–100 words, nêu kỹ năng, kinh nghiệm và mong muốn.", "goi_y": "Dear Sir/Madam; I am writing to apply for ...; I would appreciate ...", "bai_mau": "Dear Sir/Madam, I am writing to apply for the summer volunteer position at your centre. I am friendly, responsible and good at English. I have helped organise school events and worked with younger students. I would like to gain experience and help the community. I am available from June to August and would appreciate the opportunity to join your team. Yours faithfully, Minh"},
    {"id": "a15", "hk": 2, "cau": "Write three third conditional sentences about your studies.", "yeu_cau": "Dùng had + V3 và would have + V3.", "goi_y": "If I had studied harder, I would have passed.", "bai_mau": "If I had studied harder, I would have passed the test. If we had left earlier, we would not have missed the bus. If she had practised more, she would have spoken more confidently."},
]


TU_LUAN_VAN = [
    {"id": "v1", "cau": "Nghị luận về giá trị của việc đọc sách đối với học sinh.", "goi_y": "Mở bài: đọc sách mở rộng tri thức và nhân cách. Thân bài: tri thức, ngôn ngữ, tư duy, tình cảm. Kết bài: kêu gọi xây dựng thói quen đọc.", "bai_mau": "Đọc sách là một cách đầu tư cho tương lai. Sách không chỉ cung cấp tri thức mà còn giúp học sinh rèn luyện ngôn ngữ, tư duy và lòng nhân ái. Mỗi cuốn sách mở ra một chân trời mới."},
    {"id": "v2", "cau": "Nghị luận về ý nghĩa của thất bại trong quá trình trưởng thành.", "goi_y": "Làm rõ thất bại không phải là kết thúc; phân tích bài học, sự kiên trì và cách đứng dậy.", "bai_mau": "Thất bại không phải là dấu chấm hết mà là một phần của hành trình trưởng thành. Điều quan trọng là biết nhìn nhận nguyên nhân, rút kinh nghiệm và tiếp tục nỗ lực."},
    {"id": "v3", "cau": "Nghị luận về việc sống thật với bản thân.", "goi_y": "Khái niệm sống thật; giá trị đối với cá nhân; điều kiện giữ được bản sắc; liên hệ học sinh.", "bai_mau": "Sống thật với bản thân là dám nghĩ, dám lựa chọn và chịu trách nhiệm về lựa chọn của mình. Cuộc sống đẹp hơn khi ta không đánh đổi giá trị bản thân để làm hài lòng tất cả mọi người."},
    {"id": "v4", "cau": "Nghị luận về lòng tự trọng của người trẻ.", "goi_y": "Tự trọng không phải là tự cao; gắn với danh dự, trách nhiệm, lời nói và việc làm.", "bai_mau": "Tự trọng là biết giữ gìn phẩm giá và hành động có trách nhiệm. Người trẻ có lòng tự trọng sẽ không dễ dàng từ bỏ đạo đức vì lợi ích nhỏ."},
    {"id": "v5", "cau": "Nghị luận về lòng biết ơn trong đời sống gia đình và xã hội.", "goi_y": "Biết ơn cha mẹ, thầy cô, người giúp đỡ mình; biểu hiện bằng hành động cụ thể.", "bai_mau": "Lòng biết ơn làm ấm áp các mối quan hệ và giúp con người sống nhân hậu hơn. Biết ơn không chỉ nói bằng lời mà còn thể hiện qua sự quan tâm và trách nhiệm mỗi ngày."},
    {"id": "v6", "cau": "Nghị luận về trách nhiệm bảo vệ môi trường của học sinh.", "goi_y": "Nguyên nhân, hậu quả; giải pháp cá nhân và tập thể; vai trò của học sinh.", "bai_mau": "Môi trường là nền tảng của cuộc sống, nên bảo vệ môi trường là trách nhiệm của mỗi người. Học sinh có thể bắt đầu bằng những việc nhỏ: tiết kiệm điện, phân loại rác và hạn chế đồ nhựa."},
    {"id": "v7", "cau": "Nghị luận về sức mạnh của lòng nhân ái.", "goi_y": "Nhân ái là gì; tác dụng đối với người cho và người nhận; biểu hiện cụ thể.", "bai_mau": "Lòng nhân ái có sức mạnh kết nối con người và xoa dịu nỗi đau. Một hành động giúp đỡ đúng lúc có thể thay đổi niềm tin và cuộc sống của một người."},
    {"id": "v8", "cau": "Nghị luận về mối quan hệ giữa ước mơ và hành động.", "goi_y": "Ước mơ định hướng; hành động hiện thực hóa; cần kiên trì và kế hoạch.", "bai_mau": "Ước mơ là điểm đến, còn hành động là con đường dẫn ta tới đó. Không có ước mơ, con người dễ mất phương hướng; không có hành động, ước mơ chỉ là điều xa vời."},
    {"id": "v9", "cau": "Nghị luận về giá trị của thời gian đối với tuổi học trò.", "goi_y": "Thời gian có hạn; quản lí thời gian; tránh lãng phí; cân bằng học và nghỉ.", "bai_mau": "Thời gian là tài sản quý giá không thể mua lại. Tuổi học trò cần biết sắp xếp thời gian để học tập hiệu quả, giữ gìn sức khỏe và theo đuổi đam mê."},
    {"id": "v10", "cau": "Nghị luận về việc sử dụng công nghệ một cách có trách nhiệm.", "goi_y": "Lợi ích; tác hại khi lạm dụng; giải pháp cân bằng.", "bai_mau": "Công nghệ mang lại nhiều lợi ích nhưng cũng có thể gây nghiện và phân tán nếu được sử dụng vô tội vạ. Điều cần thiết là đặt mục tiêu rõ ràng và kiểm soát thời gian dùng thiết bị."},
    {"id": "v11", "cau": "Nghị luận về tinh thần đoàn kết trong cuộc sống.", "goi_y": "Đoàn kết tạo sức mạnh; điều kiện; liên hệ lớp học, gia đình, cộng đồng.", "bai_mau": "Đoàn kết là sức mạnh giúp con người vượt qua khó khăn. Một tập thể vững mạnh cần sự tin tưởng, chia sẻ và cùng hướng tới mục tiêu chung."},
    {"id": "v12", "cau": "Nghị luận về việc tôn trọng sự khác biệt.", "goi_y": "Khác biệt là tự nhiên; tôn trọng tạo môi trường cởi mở; tránh kì thị.", "bai_mau": "Mỗi con người có hoàn cảnh, năng lực và quan điểm riêng. Tôn trọng sự khác biệt giúp ta học hỏi lẫn nhau và xây dựng một cộng đồng nhân văn hơn."},
    {"id": "v13", "cau": "Nghị luận về vai trò của thất bại trong việc rèn luyện ý chí.", "goi_y": "Khám phá khía cạnh ý chí, khác với v2; dùng chứng minh phù hợp.", "bai_mau": "Thất bại là dịp để ý chí được thử thách. Người biết đứng dậy sau lần ngã sẽ trở nên bền bỉ, tự tin và sẵn sàng đối mặt với những khó khăn tiếp theo."},
    {"id": "v14", "cau": "Nghị luận về trách nhiệm của người trẻ với tương lai đất nước.", "goi_y": "Học tập, rèn luyện đạo đức, kỹ năng, sáng tạo; hành động cụ thể.", "bai_mau": "Tương lai đất nước gắn liền với sự trưởng thành của thế hệ trẻ. Mỗi người trẻ cần trau dồi tri thức, giữ gìn đạo đức và dám chịu trách nhiệm để cống hiến."},
    {"id": "v15", "cau": "Nghị luận về việc giữ gìn bản sắc văn hóa trong thời đại toàn cầu hóa.", "goi_y": "Bản sắc là gì; giá trị; cách giữ gìn và phát huy; cởi mở nhưng không đánh mất mình.", "bai_mau": "Bản sắc văn hóa là nét riêng giúp mỗi dân tộc khẳng định mình. Trong thời đại toàn cầu hóa, chúng ta cần cởi mở tiếp thu cái mới nhưng vẫn trân trọng và giữ gìn những giá trị truyền thống quý báu."},
]


TU_LUAN = {"toan": TU_LUAN_TOAN, "anh": TU_LUAN_ANH, "van": TU_LUAN_VAN}


CSS_NANG_CAP = r"""
.videoLT{margin:14px 0 4px;border:1px solid var(--vien);border-radius:14px;background:#f8faff;overflow:hidden}
.videoLT summary{cursor:pointer;padding:11px 14px;font-weight:700;color:var(--p);list-style:none}
.videoLT summary::-webkit-details-marker{display:none}
.videoLT iframe{display:block;width:100%;aspect-ratio:16/9;border:0;background:#000}
.ncKhung{display:grid;gap:14px}
.ncTabs{display:flex;gap:8px;flex-wrap:wrap}
.ncTabs .nut{margin-top:0}
.ncTextarea{width:100%;min-height:240px;resize:vertical;padding:14px 16px;border:2px solid var(--vien);border-radius:14px;font:inherit;line-height:1.7;outline:0}
.ncTextarea:focus{border-color:var(--p);box-shadow:0 0 0 4px rgba(99,102,241,.12)}
.ncMeta{display:flex;gap:12px;flex-wrap:wrap;align-items:center;color:var(--mo);font-size:13.5px}
.ncGoiY{white-space:pre-wrap;line-height:1.75;background:#f8faff;border-left:4px solid var(--p);padding:14px 16px;border-radius:10px;margin-top:14px}
.ncDich{display:grid;gap:12px}
.ncDich select{max-width:180px}
.ncDichKq{min-height:100px;white-space:pre-wrap;line-height:1.7;background:#f8faff;border:1px solid var(--vien);border-radius:14px;padding:14px 16px}
.ncXao{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.ncXao button{margin-top:0}
@media(max-width:600px){.ncTabs .nut{flex:1 1 120px}.ncDich select{max-width:none}}
"""


JS_NANG_CAP = r"""
(function(){
'use strict';
const $=id=>document.getElementById(id);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const lay=u=>fetch(u,{cache:'no-store'}).then(r=>r.json());
const post=(u,b)=>fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{}),cache:'no-store'}).then(r=>r.json());
const xao=ds=>{const a=ds.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const TEN_TL={toan:'Toán',anh:'Tiếng Anh',van:'Ngữ văn'};
let TL={toan:[],anh:[],van:[]}, tlMon='toan', tlDs=[], tlViTri=0;

function chenGiaoDien(){
  const tabs=document.querySelector('.tabs')||document.querySelector('.nav');
  if(tabs&&!$('tlTabNav')){
    const b=document.createElement('button');b.id='tlTabNav';b.className='tab';b.dataset.t='tuluan';b.textContent='Tự luận';b.onclick=()=>window.moTab('tuluan');tabs.appendChild(b);
  }
  const grid=document.querySelector('#home .luoi');
  if(grid&&!$('tlHomeCard')){
    const d=document.createElement('div');d.id='tlHomeCard';d.className='the mon';d.setAttribute('onclick',"moTab('tuluan')");
    d.innerHTML='<div class="ic" style="background:#ede9fe">Viết</div><h3>Tự luận</h3><p>Bài tập Toán, viết Tiếng Anh và 15 đề văn nghị luận</p>';
    grid.insertBefore(d,grid.lastElementChild);
  }
  const wrap=document.querySelector('.wrap');
  if(wrap&&!$('tuluan')){
    wrap.insertAdjacentHTML('beforeend',`<section class="trang" id="tuluan">
      <h2 class="tt">Tự luận Toán, Tiếng Anh và Ngữ văn</h2>
      <p class="phu">Chọn môn, bốc ngẫu nhiên bài tập, viết bài và xem gợi ý. Bản nháp được lưu trên trình duyệt.</p>
      <div class="ncTabs" id="tlTabs"></div>
      <div class="the ncKhung" style="margin-top:16px">
        <div class="ncXao"><button type="button" class="nut phu2 nho" style="margin-top:0" onclick="tlNgauNhien()">Bốc ngẫu nhiên</button><button type="button" class="nut phu2 nho" style="margin-top:0" onclick="tlChuyen(-1)">Bài trước</button><button type="button" class="nut phu2 nho" style="margin-top:0" onclick="tlChuyen(1)">Bài tiếp</button><span id="tlViTri" class="chip"></span></div>
        <div><span class="chip" id="tlHk"></span><h3 id="tlCau" style="line-height:1.6;margin-bottom:8px"></h3><p id="tlYeuCau" style="color:var(--mo);line-height:1.7"></p></div>
        <textarea class="ncTextarea" id="tlNhap" placeholder="Viết bài làm của bạn tại đây..."></textarea>
        <div class="ncMeta"><span id="tlDemTu">0 từ</span><span id="tlLuuTxt"></span></div>
        <div class="ncXao"><button type="button" class="nut nho" style="margin-top:0" onclick="tlLuu()">Lưu bản nháp</button><button type="button" class="nut phu2 nho" style="margin-top:0" onclick="tlGoiY()">Xem gợi ý / đáp án</button><button type="button" class="nut phu2 nho" style="margin-top:0" onclick="tlGuiAI()">Nhờ AI nhận xét</button></div>
        <div class="ncGoiY an" id="tlGoiYBox"></div>
      </div>
    </section>`);
    $('tlNhap').addEventListener('input',()=>{tlDem();clearTimeout(window.__tlLuuTimer);window.__tlLuuTimer=setTimeout(tlLuu,700)});
  }
  const ngheBar=document.querySelector('#nghe .dk.the');
  if(ngheBar&&!$('ngheXaoNut')){
    ngheBar.insertAdjacentHTML('beforeend','<button type="button" class="nut phu2 nho" id="ngheXaoNut" style="margin-top:0" onclick="ngheXaoTron()">Xáo trộn bài nghe và câu chép</button>');
  }
  const noiTab=$('noiTab');
  if(noiTab&&!$('noiXaoNut')){
    noiTab.insertAdjacentHTML('afterend','<div class="ncXao" style="margin:10px 0 16px"><button type="button" class="nut phu2 nho" id="noiXaoNut" style="margin-top:0" onclick="noiXaoTron()">Xáo trộn câu nói</button></div>');
  }
  const noiSec=$('noi');
  if(noiSec&&!$('dichBox')){
    noiSec.insertAdjacentHTML('beforeend',`<div class="the ncDich" id="dichBox" style="margin-top:18px">
      <h3 style="margin:0">Dịch và nói theo kiểu Google Dịch</h3>
      <p class="phu" style="margin:0">Dịch cần kết nối Internet. Có thể nhập văn bản hoặc bấm micro để nhận diện giọng nói.</p>
      <div class="dk" style="justify-content:center">
        <select id="dichNguon" aria-label="Ngôn ngữ nguồn"><option value="auto">Tự nhận diện</option><option value="vi">Tiếng Việt</option><option value="en">Tiếng Anh</option><option value="fr">Tiếng Pháp</option><option value="ja">Tiếng Nhật</option><option value="ko">Tiếng Hàn</option><option value="zh-CN">Tiếng Trung</option></select>
        <button type="button" class="nut phu2 nho" style="margin-top:0" onclick="dichDoiNguon()">Đổi chiều</button>
        <select id="dichDich" aria-label="Ngôn ngữ đích"><option value="vi">Tiếng Việt</option><option value="en">Tiếng Anh</option><option value="fr">Tiếng Pháp</option><option value="ja">Tiếng Nhật</option><option value="ko">Tiếng Hàn</option><option value="zh-CN">Tiếng Trung</option></select>
      </div>
      <textarea class="ncTextarea" id="dichNhap" style="min-height:110px" placeholder="Nhập hoặc đọc nội dung cần dịch..."></textarea>
      <div class="ncXao"><button type="button" class="nut nho" style="margin-top:0" onclick="dichVanBan(event)">Dịch</button><button type="button" class="nut phu2 nho" style="margin-top:0" onclick="dichMic()">Nói để nhập</button><button type="button" class="nut phu2 nho" style="margin-top:0" onclick="dichDoc()">Đọc kết quả</button></div>
      <div class="ncDichKq" id="dichKq">Kết quả dịch sẽ hiện ở đây.</div>
    </div>`);
  }
}

async function taiTuLuan(){
  try{const d=await lay('/api/tu-luan');TL=d&&typeof d==='object'?d:{toan:[],anh:[],van:[]}}catch(e){TL={toan:[],anh:[],van:[]}}
  veTlTabs();chonTlMon('toan');
}
function veTlTabs(){
  if(!$('tlTabs'))return;
  $('tlTabs').innerHTML=Object.keys(TEN_TL).map(k=>`<button type="button" class="nut ${k===tlMon?'':'phu2'}" onclick="chonTlMon('${k}')">${TEN_TL[k]} (${(TL[k]||[]).length})</button>`).join('');
}
function chonTlMon(mon){
  if(!TL[mon])return;
  tlMon=mon;tlDs=(TL[mon]||[]).slice();tlViTri=0;veTlTabs();hienTl();
}
function hienTl(){
  const b=tlDs[tlViTri];if(!b)return;
  $('tlViTri').textContent=`Bài ${tlViTri+1}/${tlDs.length}`;
  $('tlHk').textContent=b.hk?('Học kì '+b.hk):'Tuyển sinh';
  $('tlCau').textContent=b.cau||'';
  $('tlYeuCau').textContent=b.yeu_cau||'';
  $('tlNhap').value='';
  try{$('tlNhap').value=JSON.parse(localStorage.getItem('nc_tl_'+tlMon+'_'+b.id)||'""')}catch(e){}
  $('tlGoiYBox').classList.add('an');$('tlGoiYBox').textContent='';$('tlLuuTxt').textContent='';tlDem();
}
function tlChuyen(buoc){if(!tlDs.length)return;tlLuu();tlViTri=(tlViTri+buoc+tlDs.length)%tlDs.length;hienTl()}
function tlNgauNhien(){if(!tlDs.length)return;tlLuu();tlDs=xao(tlDs);tlViTri=0;hienTl()}
function tlDem(){const t=($('tlNhap')?$('tlNhap').value:'').trim();$('tlDemTu').textContent=t?t.split(/\s+/).length+' từ':'0 từ'}
function tlLuu(){
  const b=tlDs[tlViTri];if(!b)return false;
  try{localStorage.setItem('nc_tl_'+tlMon+'_'+b.id,JSON.stringify($('tlNhap').value));$('tlLuuTxt').textContent='Đã lưu bản nháp';return true}catch(e){$('tlLuuTxt').textContent='Không lưu được bản nháp';return false}
}
function tlGoiY(){
  const b=tlDs[tlViTri];if(!b)return;
  const box=$('tlGoiYBox');box.classList.remove('an');
  box.textContent=(b.goi_y?'Gợi ý: '+b.goi_y:'')+(b.dap_an?'\n\nĐáp án: '+b.dap_an:'')+(b.bai_mau?'\n\nBài mẫu tham khảo: '+b.bai_mau:'');
}
async function tlGuiAI(){
  const b=tlDs[tlViTri];if(!b)return;
  const bv=$('tlNhap').value.trim();if(!bv)return alert('Bạn hãy viết bài trước khi nhờ AI nhận xét.');
  $('tlGoiYBox').classList.remove('an');$('tlGoiYBox').textContent='Đang gửi bài cho AI...';
  const prompt=`Hãy nhận xét bài tự luận môn ${TEN_TL[tlMon]} cho học sinh lớp 9.\nĐề bài: ${b.cau}\nYêu cầu: ${b.yeu_cau||'Trình bày đúng kiến thức, rõ ràng và phù hợp chương trình.'}\nBài làm:\n${bv}\nHãy chỉ ra ưu điểm, lỗi/sai sót, cách sửa và cho một mức điểm gợi ý nếu phù hợp.`;
  try{const r=await post('/api/chat',{messages:[{role:'user',content:prompt}]});$('tlGoiYBox').textContent=r.reply||r.loi||'Không nhận được phản hồi.'}catch(e){$('tlGoiYBox').textContent='Không kết nối được AI. Bạn vẫn có thể xem gợi ý hoặc đáp án mẫu.'}
}

function ngheXaoTron(){
  if(typeof BN==='undefined'||!BN.length)return;
  const ds=xao(BN);BN.splice(0,BN.length,...ds);
  const cp=xao(CHEP);CHEP.splice(0,CHEP.length,...cp);
  if(typeof chonBai==='function')chonBai(0);
  if(typeof cauChep==='function')cauChep(0);
}
function noiXaoTron(){
  if(typeof BNOI==='undefined'||!Object.keys(BNOI).length)return;
  Object.keys(BNOI).forEach(k=>{BNOI[k]=xao(BNOI[k])});
  const k=typeof nhomNoi!=='undefined'&&nhomNoi?nhomNoi:Object.keys(BNOI)[0];
  if(typeof chonNhom==='function')chonNhom(k);
}

let recDich=null;
function dichMic(){
  const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR)return alert('Trình duyệt chưa hỗ trợ nhận diện giọng nói. Hãy dùng Chrome hoặc Edge.');
  const src=$('dichNguon').value;
  const ngonNgu={vi:'vi-VN',en:'en-US',fr:'fr-FR',ja:'ja-JP',ko:'ko-KR','zh-CN':'zh-CN'};
  const lang=src==='auto'?'en-US':(ngonNgu[src]||'en-US');
  recDich=new SR();recDich.lang=lang;recDich.interimResults=false;recDich.maxAlternatives=1;
  recDich.onstart=()=>{$('dichKq').textContent='Đang nghe, hãy nói...'};
  recDich.onresult=e=>{$('dichNhap').value=[...e.results].map(r=>r[0].transcript).join(' ');$('dichKq').textContent='Đã nhận giọng nói. Bấm Dịch để chuyển ngôn ngữ.'};
  recDich.onerror=e=>{$('dichKq').textContent='Không nhận diện được giọng nói ('+e.error+').'};
  recDich.start();
}
async function dichVanBan(ev){
  const text=$('dichNhap').value.trim();if(!text)return alert('Bạn hãy nhập nội dung cần dịch.');
  const b=ev&&ev.currentTarget?ev.currentTarget:null;if(b)b.disabled=true;
  $('dichKq').textContent='Đang dịch...';
  try{const r=await post('/api/dich',{van_ban:text,nguon:$('dichNguon').value,dich:$('dichDich').value});$('dichKq').textContent=r.ket_qua||r.loi||'Không nhận được kết quả.'}catch(e){$('dichKq').textContent='Không thể kết nối dịch vụ. Hãy kiểm tra Internet rồi thử lại.'}finally{if(b)b.disabled=false}
}
function dichDoiNguon(){
  const a=$('dichNguon'),b=$('dichDich');
  if(a.value==='auto')a.value=b.value==='vi'?'en':'vi';
  const x=a.value;a.value=b.value;b.value=x;
  const t=$('dichNhap').value;$('dichNhap').value=$('dichKq').textContent;$('dichKq').textContent=t;
}
function dichDoc(){
  const text=$('dichKq').textContent.trim();if(!text)return;
  speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang=$('dichDich').value;u.rate=.95;speechSynthesis.speak(u);
}

Object.assign(window,{taiTuLuan,veTlTabs,chonTlMon,hienTl,tlChuyen,tlNgauNhien,tlDem,tlLuu,tlGoiY,tlGuiAI,ngheXaoTron,noiXaoTron,dichMic,dichVanBan,dichDoiNguon,dichDoc});
chenGiaoDien();
taiTuLuan();
})();
"""


def _tra_nc(self, obj, ma=200):
    data = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    self.gui_bytes(data, ma=ma)


def dich_google(van_ban, nguon="auto", dich="vi"):
    tham_so = urllib.parse.urlencode({
        "client": "gtx", "sl": nguon, "tl": dich, "dt": "t", "q": van_ban,
    })
    req = urllib.request.Request(
        "https://translate.googleapis.com/translate_a/single?" + tham_so,
        headers={"User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=12) as phan_hoi:
        du_lieu = json.loads(phan_hoi.read().decode("utf-8"))
    return "".join(phan[0] for phan in du_lieu[0] if phan and phan[0]).strip()


# ==============================================================
# NÂNG CẤP NGÂN HÀNG: 1.000 CÂU/MÔN, LỌC THEO BÀI VÀ DẠNG BÀI
# ==============================================================

DANG_TOAN = {
    "he_pt": ("Hệ phương trình bậc nhất hai ẩn", 1, "ch1", 100),
    "pt_bac_nhat": ("Phương trình bậc nhất một ẩn", 1, "ch1", 40),
    "pt_tich": ("Phương trình tích", 1, "ch2", 50),
    "pt_mau": ("Phương trình chứa ẩn ở mẫu", 1, "ch2", 50),
    "bat_dang": ("Bất đẳng thức và bất phương trình", 1, "ch2", 60),
    "can": ("Căn bậc hai và căn bậc ba", 1, "ch3", 68),
    "rut_gon": ("Rút gọn biểu thức chứa căn", 1, "ch3", 40),
    "trong_can": ("Trục căn thức ở mẫu", 1, "ch3", 20),
    "ham_bac_nhat": ("Hàm số bậc nhất và đường thẳng", 1, "ch1", 60),
    "tam_giac": ("Tam giác vuông và hệ thức lượng", 1, "ch4", 50),
    "ti_so": ("Tỉ số lượng giác", 1, "ch4", 30),
    "duong_tron": ("Đường tròn, đối xứng và tiếp tuyến", 1, "ch5", 32),
    "ham_bac_hai": ("Hàm số y = ax²", 2, "ch6", 70),
    "pt_bac_hai": ("Phương trình bậc hai một ẩn", 2, "ch6", 90),
    "viet": ("Định lí Vi-ét", 2, "ch6", 80),
    "trung_phuong": ("Phương trình trùng phương", 2, "ch6", 20),
    "thong_ke": ("Thu thập số liệu, bảng tần số và biểu đồ", 2, "ch7", 30),
    "xac_suat": ("Xác suất của biến cố", 2, "ch8", 30),
    "tu_giac": ("Tứ giác nội tiếp đường tròn", 2, "ch9", 30),
    "hinh_hoc": ("Hình trụ, hình nón và hình cầu", 2, "ch10", 50),
}

DANG_VAN = {
    "the_gioi_ki_ao": ("Thế giới kì ảo", 1, "bai1", 45),
    "nung_cung_bac": ("Những cung bậc tâm trạng", 1, "bai2", 45),
    "hon_nuoc": ("Hồn nước nằm trong tiếng mẹ cha", 1, "bai3", 45),
    "kham_pha_ve_dep": ("Khám phá vẻ đẹp văn chương", 1, "bai4", 45),
    "doi_dien_noi_dau": ("Đối diện với nỗi đau", 1, "bai5", 45),
    "doc_hieu_tho": ("Đọc hiểu thơ", 1, "ky_nang", 70),
    "ky_nang_viet": ("Kĩ năng viết văn lớp 9", 1, "ky_nang", 80),
    "chuyen_the": ("Nghệ thuật chuyển thể", 2, "bai6", 45),
    "hanh_trinh_su_that": ("Hành trình khám phá sự thật", 2, "bai7", 45),
    "tieng_noi_luong_tri": ("Tiếng nói của lương tri", 2, "bai8", 45),
    "nghi_luan": ("Viết bài nghị luận xã hội", 2, "ky_nang", 90),
    "chan_troi": ("Đi tới những chân trời mới", 2, "bai9", 45),
    "di_tich": ("Di tích lịch sử và danh thắng", 2, "bai10", 45),
    "noi_nghe": ("Nói và nghe", 2, "ky_nang", 35),
    "doc_hieu": ("Đọc hiểu văn bản", 2, "ky_nang", 75),
    "tu_tuong": ("Tư tưởng, đạo lí và giá trị nhân sinh", 1, "tong_hop", 50),
    "dan_chung": ("Văn học dân gian và truyền thống", 2, "tong_hop", 50),
    "ngon_ngu": ("Ngôn ngữ và biện pháp tu từ", 1, "tong_hop", 100),
}

DANG_ANH = {
    "phat_am": ("Phát âm và trọng âm", 0, "u1", 50),
    "tu_vung": ("Từ vựng và cụm từ", 0, "u1", 138),
    "ngon_ngu": ("Câu, từ loại và thì cơ bản", 0, "u1", 52),
    "to_inf": ("Động từ nguyên mẫu có to", 1, "u1", 50),
    "so_sanh": ("So sánh hơn, nhất và so sánh kép", 1, "u2", 60),
    "ht_hoan_thanh": ("Hiện tại hoàn thành", 1, "u5", 80),
    "dk1": ("Câu điều kiện loại 1", 1, "u3", 60),
    "bi_dong": ("Câu bị động", 2, "u7", 80),
    "qua_khu": ("Quá khứ đơn và quá khứ tiếp diễn", 1, "u4", 80),
    "menh_de_qh": ("Mệnh đề quan hệ", 2, "u7", 60),
    "tuong_thuat": ("Câu tường thuật", 2, "u8", 50),
    "dong_tu_khuyet": ("Động từ khiếm khuyết", 2, "u11", 60),
    "dk2": ("Câu điều kiện loại 2", 2, "u10", 50),
    "dk3": ("Câu điều kiện loại 3", 2, "u12", 40),
    "doc_hieu": ("Đọc hiểu", 0, "u4", 50),
    "viet_cau": ("Viết và viết lại câu", 2, "u12", 40),
}

TEN_DON_VI = {
    "toan": {"ch1": "Chương I", "ch2": "Chương II", "ch3": "Chương III", "ch4": "Chương IV",
             "ch5": "Chương V", "ch6": "Chương VI", "ch7": "Chương VII", "ch8": "Chương VIII",
             "ch9": "Chương IX", "ch10": "Chương X"},
    "van": {"bai1": "Bài 1", "bai2": "Bài 2", "bai3": "Bài 3", "bai4": "Bài 4", "bai5": "Bài 5",
            "bai6": "Bài 6", "bai7": "Bài 7", "bai8": "Bài 8", "bai9": "Bài 9", "bai10": "Bài 10",
            "ky_nang": "Kĩ năng", "tong_hop": "Tổng hợp"},
    "anh": {"u%d" % i: "Unit %d" % i for i in range(1, 13)},
}


def _ten_don_vi(ma, code):
    return TEN_DON_VI.get(ma, {}).get(code, code or "Tổng hợp")


def _dap_hoi(dung, sai, hat):
    ds = []
    for x in [dung] + list(sai):
        if x not in ds:
            ds.append(x)
        if len(ds) == 4:
            break
    for n in range(1, 5):
        if len(ds) == 4:
            break
        x = "Không đủ dữ kiện %d" % n
        if x not in ds:
            ds.append(x)
    random.Random(str(hat)).shuffle(ds)
    return ds, ds.index(dung)


def _cau_moi(hoi, dung, sai, giai, hk, don_vi, dang, hat):
    lua_chon, dap_an = _dap_hoi(dung, sai, hat)
    return {"hoi": hoi, "lua_chon": lua_chon, "dap_an": dap_an, "giai": giai,
            "hk": hk, "don_vi": don_vi, "dang": dang}


def _khoa_cau(c):
    return c["hoi"].strip(), tuple(c["lua_chon"])


def _tao_du_cau(mon, dang, so_can, ham_tao):
    da_co = {_khoa_cau(c) for c in mon["cau"] if c.get("dang") == dang}
    tat_ca = {_khoa_cau(c) for c in mon["cau"]}
    so_da = len(da_co)
    for n in range(1, max(80, so_can * 8) + 1):
        if so_da >= so_can:
            break
        c = ham_tao(dang, n, so_da)
        if not c:
            continue
        k = _khoa_cau(c)
        if k not in da_co and k not in tat_ca:
            mon["cau"].append(c)
            da_co.add(k)
            tat_ca.add(k)
            so_da += 1
    if so_da < so_can:
        raise RuntimeError("Không tạo đủ câu cho %s/%s: %d/%d" % (mon["ten"], dang, so_da, so_can))


def _tao_toan(code, n, stt):
    hk, don = DANG_TOAN[code][1], DANG_TOAN[code][2]
    if code == "he_pt":
        x, y = n + 1, 2 * n + 3
        s, d = x + y, x - y
        return _cau_moi("Hệ phương trình { x + y = %d ; x − y = %d } có nghiệm là:" % (s, d),
                        "(%d; %d)" % (x, y), ["(%d; %d)" % (y, x), "(%d; %d)" % (s, d), "(%d; %d)" % (-x, -y)],
                        "Cộng hai phương trình: 2x = %d nên x = %d; suy ra y = %d." % (s + d, x, y),
                        hk, don, code, (code, n))
    if code == "pt_bac_nhat":
        a, x = n % 7 + 2, -n - 1
        b = -a * x
        return _cau_moi("Nghiệm của phương trình %dx + (%d) = 0 là:" % (a, b), "x = %d" % x,
                        ["x = %d" % (-x), "x = %d" % (x + 1), "x = %d" % a],
                        "Đưa hằng số sang vế phải rồi chia cho %d: x = (%d)/%d = %d." % (a, -b, a, x), hk, don, code, (code, n))
    if code == "pt_tich":
        a, b = n + 1, n + 23
        return _cau_moi("Tập nghiệm của phương trình (x − %d)(x − %d) = 0 là:" % (a, b), "{%d; %d}" % (a, b),
                        ["{%d; %d}" % (-a, -b), "{%d; %d}" % (a, b + 1), "{%d; %d}" % (-a, b)],
                        "Tích bằng 0 khi một nhân tử bằng 0, do đó x = %d hoặc x = %d." % (a, b), hk, don, code, (code, n))
    if code == "pt_mau":
        x, a, b, m = n + 3, n % 3 + 2, n + 4, n % 4 + 2
        c = m * (x - b) - a * x
        return _cau_moi("Giải phương trình (%dx + (%d))/(x − %d) = %d (x ≠ %d)." % (a, c, b, m, b), "x = %d" % x,
                        ["x = %d" % b, "x = %d" % (-x), "x = %d" % (x + 2)],
                        "Nhân hai vế với x − %d: %dx + (%d) = %d(x − %d). Giải được x = %d, thỏa mãn x ≠ %d." % (b, a, c, m, b, x, b),
                        hk, don, code, (code, n))
    if code == "bat_dang":
        a, t, b = n % 8 + 2, n - 12, n % 5 - 2
        return _cau_moi("Tập nghiệm của bất phương trình %dx + (%d) ≤ %dx + (%d) là:" % (a, b, a, a * t + b),
                        "x ≤ %d" % t, ["x ≥ %d" % t, "x < %d" % (t + 1), "x > %d" % (t - 1)],
                        "Hai vế cùng chứa %dx + (%d), nên bất phương trình tương đương 0 ≤ %d(x − %d), suy ra x ≤ %d." % (a, b, a, t, t),
                        hk, don, code, (code, n))
    if code == "can":
        a, b, op = n + 3, n % 11 + 2, n % 2
        v1, v2 = a * a, b * b
        hoi = "Giá trị của √%d %s √%d bằng:" % (v1, "+" if op == 0 else "−", v2)
        val = a + b if op == 0 else a - b
        return _cau_moi(hoi, str(val), [str(a * b), str(v1 + v2), str(v1 - v2)],
                        "Căn bậc hai số học của %d là %d, của %d là %d; kết quả là %d." % (v1, a, v2, b, val),
                        hk, don, code, (code, n))
    if code == "rut_gon":
        a, b, k = n % 7 + 1, n % 6 + 2, n + 1
        rad = (b * k) ** 2
        return _cau_moi("Rút gọn biểu thức %d√%d + %d√%d ta được:" % (a, rad, 9 - a, rad), "%d√%d" % (9 * b * k, b * k),
                        ["%d√%d" % (9 * b, k), "%d" % (9 * rad), "%d√%d" % (9 * b * k, 9 * b * k)],
                        "√%d = %d nên biểu thức bằng (%d + %d)·%d√%d." % (rad, b * k, a, 9 - a, 9, b * k),
                        hk, don, code, (code, n))
    if code == "trong_can":
        a, b, t = n + 2, n + 1, n % 9 + 1
        return _cau_moi("Trục căn thức ở mẫu: %d/(√%d − √%d) bằng:" % (t, a, b), "%d(√%d + √%d)" % (t, a, b),
                        ["%d(√%d − √%d)" % (t, a, b), "√%d + √%d" % (a, b), "%d" % t],
                        "Nhân tử và mẫu với √%d + √%d; mẫu thành %d − %d = 1." % (a, b, a, b), hk, don, code, (code, n))
    if code == "ham_bac_nhat":
        a, b, loai = n % 6 + 1, n * 3 - 15, n % 3
        if loai == 0:
            return _cau_moi("Đồ thị hàm số y = %dx + %d cắt trục hoành tại điểm có hoành độ:" % (a, b), "x = %s" % _so_thuc(-b, a),
                            ["x = %d" % b, "x = %d" % a, "x = %s" % _so_thuc(b, a)],
                            "Cho y = 0: %dx + %d = 0 nên x = −b/a." % (a, b), hk, don, code, (code, n))
        if loai == 1:
            return _cau_moi("Hệ số góc của đường thẳng y = %d − %dx là:" % (b, a), str(-a), [str(a), str(b), str(-b)],
                            "Viết y = −%dx + %d; hệ số góc là −%d." % (a, b, a), hk, don, code, (code, n))
        return _cau_moi("Điểm M(0; %d) có thuộc đồ thị hàm số y = %dx + %d không?" % (b, a, b), "Có",
                        ["Không", "Chỉ khi a = 0", "Chỉ khi b = 0"], "Thay x = 0 vào hàm số được y = %d." % b, hk, don, code, (code, n))
    if code == "tam_giac":
        m, k = n + 2, 1
        a, b, c = m * m - 1, 2 * m, m * m + 1
        return _cau_moi("Tam giác vuông có hai cạnh góc vuông %d cm và %d cm. Cạnh huyền dài:" % (a, b), "%d cm" % c,
                        ["%d cm" % (a + b), "%d cm" % (m * m - 2), "%d cm" % (m * m + 2)],
                        "Theo Pi-ta-go: c = √(%d² + %d²) = %d cm." % (a, b, c), hk, don, code, (code, n))
    if code == "ti_so":
        k, loai = n + 1, n % 3
        a, b, c = 3 * k, 4 * k, 5 * k
        ten = ("sin α", "cos α", "tan α")[loai]
        dung = ("%d/%d" % (a, c), "%d/%d" % (b, c), "%d/%d" % (a, b))[loai]
        sai = [("%d/%d" % (b, c), "%d/%d" % (a, c), "%d/%d" % (b, a)),
               ("%d/%d" % (a, c), "%d/%d" % (a, b), "%d/%d" % (c, b)),
               ("%d/%d" % (a, b), "%d/%d" % (c, a), "%d/%d" % (b, c))][loai]
        return _cau_moi("Tam giác vuông có cạnh đối góc α là %d cm, cạnh kề là %d cm và cạnh huyền %d cm. Giá trị %s là:" % (a, b, c, ten),
                        dung, sai, "Dùng đúng cạnh tương ứng với tỉ số lượng giác của góc α.", hk, don, code, (code, n))
    if code == "duong_tron":
        r, loai = n + 2, n % 4
        if loai == 0:
            return _cau_moi("Đường tròn bán kính %d cm có chu vi là:" % r, "%dπ cm" % (2 * r), ["%dπ cm" % r, "%dπ cm²" % (r * r), "%d cm" % r],
                            "Chu vi đường tròn C = 2πR = %dπ cm." % (2 * r), hk, don, code, (code, n))
        if loai == 1:
            return _cau_moi("Đường tròn bán kính %d cm có diện tích là:" % r, "%dπ cm²" % (r * r), ["%dπ cm²" % (2 * r), "%dπ cm" % (r * r), "%d cm²" % (2 * r)],
                            "Diện tích S = πR² = %dπ cm²." % (r * r), hk, don, code, (code, n))
        if loai == 2:
            return _cau_moi("Dây AB dài %d cm trong đường tròn bán kính %d cm. Khoảng cách từ tâm đến dây là:" % (2 * (r - 1), r), "1 cm",
                            ["%d cm" % (r - 1), "%d cm" % r, "%d cm" % (r + 1)],
                            "Nửa dây dài %d cm; d = √(%d² − %d²) = 1 cm." % (r - 1, r, r - 1), hk, don, code, (code, n))
        p = r * r + (r + 2) ** 2
        return _cau_moi("Điểm P cách tâm O một khoảng %d cm. Tiếp tuyến PA của đường tròn bán kính %d cm dài:" % (p, r), "%d cm" % (r + 2),
                        ["%d cm" % (r - 2), "%d cm" % p, "%d cm" % (2 * r)],
                        "PA = √(OP² − OA²) = √(%d² − %d²) = %d cm." % (p, r, r + 2), hk, don, code, (code, n))
    if code == "ham_bac_hai":
        a, h, k = (-1 if n % 2 else 1) * (n % 4 + 1), n - 12, n % 9 - 4
        return _cau_moi("Parabol (P): y = %d(x − (%d))² + %d có đỉnh là:" % (a, h, k), "I(%d; %d)" % (h, k),
                        ["I(%d; %d)" % (-h, k), "I(%d; %d)" % (h, -k), "O(0; 0)"],
                        "Dạng y = a(x − h)² + k có đỉnh I(h; k) = I(%d; %d)." % (h, k), hk, don, code, (code, n))
    if code == "pt_bac_hai":
        p, q = n + 1, n + 19
        return _cau_moi("Tập nghiệm của phương trình x² − %dx + %d = 0 là:" % (p + q, p * q), "{%d; %d}" % (p, q),
                        ["{%d; %d}" % (-p, -q), "{%d; %d}" % (p, q + 1), "{%d; %d}" % (-p, q)],
                        "Phân tích: (x − %d)(x − %d) = 0 nên x = %d hoặc x = %d." % (p, q, p, q), hk, don, code, (code, n))
    if code == "viet":
        p, q, loai = n + 1, n + 17, n % 4
        s, t = p + q, p * q
        dung = (str(s), str(t), str(s * s - 2 * t), "%s/%s" % (s, t))[loai]
        ten = ("x₁ + x₂", "x₁·x₂", "x₁² + x₂²", "1/x₁ + 1/x₂")[loai]
        hoi = "Cho x₁, x₂ là hai nghiệm của x² − %dx + %d = 0. Giá trị %s bằng:" % (s, t, ten)
        giai = "Theo Vi-ét: x₁ + x₂ = %d, x₁x₂ = %d. %s = %s." % (s, t, ten, dung)
        return _cau_moi(hoi, dung, [str(s - t), str(t - s), str(s + t)], giai, hk, don, code, (code, n))
    if code == "trung_phuong":
        t1, t2 = n + 2, n + 9
        return _cau_moi("Đặt t = x² (t ≥ 0), phương trình x⁴ − %dx² + %d = 0 trở thành phương trình nào?" % (t1 + t2, t1 * t2),
                        "t² − %dt + %d = 0" % (t1 + t2, t1 * t2), ["t² + %dt + %d = 0" % (t1 + t2, t1 * t2),
                        "t² − %dt − %d = 0" % (t1 + t2, t1 * t2), "t² + %dt − %d = 0" % (t1 + t2, t1 * t2)],
                        "Vì x⁴ = (x²)² = t² nên thay trực tiếp t = x² vào phương trình.", hk, don, code, (code, n))
    if code == "thong_ke":
        n_all, n_good = 40 + n * 5, n + 3
        pt = n_good * 100 // n_all
        return _cau_moi("Một lớp có %d học sinh, trong đó %d em thích môn Toán. Tần số tương đối của nhóm thích Toán là:" % (n_all, n_good),
                        "%d%%" % pt, ["%d%%" % (n_good * 100 // max(1, n_all - n_good)), "%d em" % n_good, "%d%%" % min(100, pt + 10)],
                        "Tần số tương đối = %d/%d × 100%% = %d%%." % (n_good, n_all, pt), hk, don, code, (code, n))
    if code == "xac_suat":
        do, vang, chon = n + 1, n + 4, n % 3
        if chon == 0:
            return _cau_moi("Một túi có %d viên bi đỏ và %d viên bi vàng. Lấy ngẫu nhiên một viên, xác suất lấy được bi đỏ là:" % (do, vang),
                            "%d/%d" % (do, do + vang), ["%d/%d" % (vang, do + vang), "%d/%d" % (do, vang), "1/2"],
                            "Có %d kết quả thuận lợi trong tổng số %d viên bi." % (do, do + vang), hk, don, code, (code, n))
        mat = n % 6 + 1
        return _cau_moi("Gieo một xúc xắc cân đối. Xác suất xuất hiện mặt có %d chấm là:" % mat, "1/6",
                        ["%d/6" % mat, "1/%d" % mat, "0"],
                        "Xúc xắc có 6 mặt đều nhau, mỗi mặt là một kết quả thuận lợi duy nhất.", hk, don, code, (code, n))
    if code == "tu_giac":
        a = n % 120 + 20
        return _cau_moi("Tứ giác ABCD nội tiếp đường tròn có góc A = %d°. Góc C đối diện bằng:" % a, "%d°" % (180 - a),
                        ["%d°" % a, "%d°" % (360 - a), "%d°" % (90 - a)],
                        "Trong tứ giác nội tiếp, tổng hai góc đối bằng 180° nên góc C = 180° − %d°." % a, hk, don, code, (code, n))
    r, h, loai = n + 1, n + 3, n % 3
    if loai == 0:
        return _cau_moi("Hình trụ có bán kính đáy %d cm, chiều cao %d cm. Thể tích là:" % (r, h), "%dπ cm³" % (r * r * h),
                        ["%dπ cm³" % (2 * r * h), "%dπ cm²" % (r * r * h), "%dπ cm³" % (r * h * h)],
                        "V = πr²h = π·%d²·%d = %dπ cm³." % (r, h, r * r * h), hk, don, code, (code, n))
    if loai == 1:
        return _cau_moi("Hình nón có bán kính đáy %d cm, chiều cao %d cm. Thể tích là:" % (r, h), "%dπ/3 cm³" % (r * r * h),
                        ["%dπ cm³" % (r * r * h), "%dπ/3 cm²" % (r * r * h), "%dπ cm³" % (r * h * h)],
                        "V = ⅓πr²h = %dπ/3 cm³." % (r * r * h), hk, don, code, (code, n))
    return _cau_moi("Hình cầu bán kính %d cm có diện tích mặt cầu là:" % r, "%dπ cm²" % (4 * r * r),
                    ["%dπ cm²" % (r * r), "%dπ cm³" % (4 * r * r * r), "%dπ cm²" % (2 * r * r)],
                    "S = 4πR² = 4π·%d² = %dπ cm²." % (r, 4 * r * r), hk, don, code, (code, n))


def _so_thuc(tu, mau):
    from math import gcd
    g = gcd(abs(tu), abs(mau))
    tu, mau = tu // g, mau // g
    if mau == 1:
        return str(tu)
    return "%d/%d" % (tu, mau)


TAC_PHAM_VAN = {
    "the_gioi_ki_ao": ("Thế giới kì ảo", [
        "Kết hợp yếu tố kì ảo với đời sống con người để phơi bày hiện thực.",
        "Nhân vật gặp thế lực siêu nhiên, phép màu hoặc hiện tượng lạ.",
        "Sử dụng hư cấu để phản ánh khát vọng và nỗi sợ của con người.",
        "Hoàn cảnh truyện thường lạ kì nhưng vẫn gắn với vấn đề nhân sinh.",
        "Chi tiết kì ảo có thể mang ý nghĩa biểu tượng.",
        "Người đọc cần phân biệt mức độ chân thực của sự việc trong truyện.",
        "Truyền kì không chỉ giải trí mà còn gợi suy ngẫm.",
        "Nhân vật được khắc họa qua hành động trước những tình huống bất ngờ.",
        "Giọng văn thường giàu trí tưởng tượng và kịch tính."]),
    "nung_cung_bac": ("Những cung bậc tâm trạng", [
        "Làm nổi bật những bước chuyển tình cảm của nhân vật.",
        "Tâm trạng thay đổi theo diễn biến của câu chuyện.",
        "Chi tiết khách quan giúp người đọc nhận ra nội tâm nhân vật.",
        "Lời nói, hành động và suy nghĩ phối hợp tạo nên cung bậc cảm xúc.",
        "Nỗi buồn, lo lắng, vui mừng có thể đan xen.",
        "Cách kể chậm lại làm nổi bật khoảnh khắc quan trọng.",
        "Mâu thuẫn nội tâm góp phần tạo chiều sâu nhân vật.",
        "Người kể chuyện có thể điều chỉnh khoảng cách cảm xúc với nhân vật.",
        "Cung bậc tâm trạng góp phần thể hiện chủ đề tác phẩm."]),
    "hon_nuoc": ("Hồn nước nằm trong tiếng mẹ cha", [
        "Tình cảm gia đình được thể hiện sâu sắc qua từ ngữ giản dị.",
        "Tiếng nói của người mẹ gắn với kí ức và nếp sống gia đình.",
        "Hình ảnh hồn nước gợi nét văn hóa làng quê Việt Nam.",
        "Chi tiết đời thường có giá trị tự sự và biểu cảm cao.",
        "Tình yêu thương được truyền tải bằng sự quan tâm cụ thể.",
        "Ngôn ngữ giàu chất thơ nhưng vẫn gần gũi.",
        "Tác phẩm gợi nhớ về cội nguồn và gia đình.",
        "Hành động nhỏ của người thân có thể để lại dấu ấn lâu dài.",
        "Kí ức tuổi thơ gắn với không gian sống của nhân vật."]),
    "kham_pha_ve_dep": ("Khám phá vẻ đẹp văn chương", [
        "Vẻ đẹp nằm ở sự hài hòa giữa nội dung và hình thức.",
        "Ngôn ngữ, hình ảnh và cấu trúc cùng góp phần tạo giá trị thẩm mĩ.",
        "Chi tiết nghệ thuật cần được đọc trong mối liên hệ với chủ đề.",
        "Cảm xúc của người đọc gắn với trải nghiệm và hiểu biết của họ.",
        "Một tác phẩm có thể có nhiều lớp ý nghĩa.",
        "Biện pháp tu từ tạo sức biểu cảm khi phù hợp với ngữ cảnh.",
        "Sự đơn giản đôi khi tạo ra vẻ đẹp tinh tế.",
        "Việc đọc lại giúp phát hiện những giá trị nghệ thuật mới.",
        "Vẻ đẹp văn chương không chỉ là câu chữ trau chuốt."]),
    "doi_dien_noi_dau": ("Đối diện với nỗi đau", [
        "Nỗi đau là một phần của trải nghiệm sống của con người.",
        "Nhân vật có thể vượt qua nỗi đau bằng sự thấu hiểu và sẻ chia.",
        "Tác phẩm đề cập trách nhiệm của cộng đồng trước nỗi đau.",
        "Cách ứng xử với nỗi đau phản ánh nhân cách.",
        "Kí ức và lời kể giúp con người chữa lành.",
        "Không nên bỏ qua hoặc xúc phạm nỗi đau của người khác.",
        "Sự đồng cảm tạo ra sức mạnh kết nối.",
        "Người trẻ cần học cách nhìn nhận thất bại và mất mát.",
        "Văn chương có thể mở ra cách hiểu nhân văn hơn."]),
    "chuyen_the": ("Nghệ thuật chuyển thể", [
        "Chuyển thể là việc chuyển tác phẩm sang một loại hình nghệ thuật khác.",
        "Người chuyển thể cần giữ được giá trị cốt lõi của tác phẩm gốc.",
        "Hình ảnh, âm thanh và diễn xuất có thể bổ sung ý nghĩa mới.",
        "Không phải mọi chi tiết trong tác phẩm gốc đều cần được giữ nguyên.",
        "So sánh hai phiên bản giúp nhận ra đặc điểm riêng của từng loại hình.",
        "Ngôn ngữ điện ảnh khác với ngôn ngữ văn bản.",
        "Chuyển thể đòi hỏi sự sáng tạo và hiểu biết về tác phẩm.",
        "Khán giả cần phân tích cả tác phẩm gốc và phiên bản chuyển thể.",
        "Thông điệp của tác phẩm có thể được trình bày theo cách mới."]),
    "hanh_trinh_su_that": ("Hành trình khám phá sự thật", [
        "Sự thật cần được khám phá bằng chứng cứ và lập luận.",
        "Nhân vật không dễ dàng tin vào những thông tin ban đầu.",
        "Hành trình tìm sự thật thường gắn với mâu thuẫn và thử thách.",
        "Tác phẩm phản ánh giá trị của tư duy phản biện.",
        "Dẫn chứng phải được kiểm chứng trước khi đưa ra kết luận.",
        "Sự kiện và nhận định cần được phân biệt rõ.",
        "Tìm sự thật đòi hỏi lòng dũng cảm và trách nhiệm.",
        "Thông tin sai lệch có thể ảnh hưởng đến quyết định của con người.",
        "Kết thúc tác phẩm thường mở ra suy ngẫm về công lý."]),
    "tieng_noi_luong_tri": ("Tiếng nói của lương tri", [
        "Lương tri giúp con người phân biệt đúng sai trong hành động.",
        "Nhân vật phải đối diện với lựa chọn mang tính đạo đức.",
        "Lời nói và hành động của nhân vật phản ánh trách nhiệm.",
        "Tác phẩm lên án sự vô cảm trước nỗi đau của người khác.",
        "Giá trị công lý được đặt lên trên lợi ích cá nhân.",
        "Sự im lặng trước cái sai cũng có thể mang ý nghĩa đạo đức.",
        "Nhân vật chính thường phải trả giá cho lựa chọn của mình.",
        "Tác phẩm khơi gợi trách nhiệm của người đọc.",
        "Lương tri cần được thể hiện bằng hành động cụ thể."]),
    "chan_troi": ("Đi tới những chân trời mới", [
        "Hành trình mở rộng hiểu biết và thay đổi cách nhìn của con người.",
        "Nhân vật học được từ những trải nghiệm mới.",
        "Chân trời mới gợi ý về khát vọng vượt qua giới hạn.",
        "Tình bạn và sự hợp tác giúp con người tiến xa hơn.",
        "Thất bại trong hành trình có thể trở thành bài học.",
        "Tác phẩm khuyến khích tinh thần khám phá.",
        "Sự thay đổi của nhân vật được thể hiện qua hành động.",
        "Kinh nghiệm mới giúp nhân vật trưởng thành hơn.",
        "Hành trình không chỉ là di chuyển mà còn là trải nghiệm nội tâm."]),
    "di_tich": ("Những di tích lịch sử và danh thắng", [
        "Di tích lưu giữ dấu ấn lịch sử và văn hóa của cộng đồng.",
        "Việc bảo vệ di tích gắn với trách nhiệm của mỗi người.",
        "Thuyết minh cần thông tin chính xác và có hệ thống.",
        "Danh thắng góp phần phát triển du lịch và giáo dục.",
        "Không nên khai thác vượt quá khả năng chịu tải của di tích.",
        "Giá trị của di tích nằm ở cả vật chất và câu chuyện lịch sử.",
        "Viếng thăm di tích giúp nâng cao hiểu biết về cội nguồn.",
        "Hình ảnh và số liệu làm nội dung thuyết minh sinh động hơn.",
        "Bảo tồn di tích là bảo tồn bản sắc dân tộc."]),
}

VAN_SAI = [
    "Tác phẩm không có bất kì giá trị nghệ thuật nào.",
    "Chi tiết nghệ thuật chỉ nhằm kéo dài bài viết.",
    "Nhân vật hoàn toàn không thay đổi suốt tác phẩm.",
    "Chủ đề chỉ xoay quanh cảnh vật thiên nhiên.",
    "Ngôn ngữ luôn phức tạp mới là hay.",
    "Không cần dẫn chứng khi phân tích tác phẩm.",
    "Hành động của nhân vật không liên quan đến chủ đề.",
    "Tác phẩm chỉ phù hợp với một nhóm độc giả rất hẹp.",
    "Mọi chi tiết trong truyện đều là sự thật lịch sử.",
    "Người đọc không cần hiểu ngữ cảnh tác phẩm.",
    "Cảm xúc trong văn bản là do người viết tuyên bố trực tiếp.",
    "Văn bản không thể gợi ra suy ngẫm.",
]

VAN_KY_NANG = [
    ("Mở bài cần dẫn dắt vào vấn đề và nêu được luận điểm.", "Mở bài nên kể hết câu chuyện trước khi vào đề.", "Mở bài chỉ cần viết một câu hỏi.", "Mở bài không cần liên hệ với đề bài."),
    ("Thân bài cần triển khai lập luận và dẫn chứng.", "Thân bài chỉ liệt kê ý không giải thích.", "Thân bài nên tránh mọi dẫn chứng.", "Thân bài không cần mạch lập luận."),
    ("Kết bài cần khẳng định lại ý nghĩa và có thể có lời kêu gọi.", "Kết bài nên mở ra một vấn đề hoàn toàn khác.", "Kết bài chỉ viết lại đề bài.", "Kết bài không cần liên hệ với thân bài."),
    ("Luận điểm phải rõ ràng, đúng trọng tâm.", "Luận điểm càng mơ hồ càng tốt.", "Luận điểm không cần được bảo vệ.", "Luận điểm có thể đổi liên tục trong bài."),
    ("Luận cứ cần phù hợp và có sức thuyết phục.", "Luận cứ chỉ cần dài.", "Luận cứ có thể không liên quan đến luận điểm.", "Luận cứ nên tránh dẫn chứng thực tế."),
    ("Dẫn chứng điển hình giúp bài nghị luận sâu sắc hơn.", "Dẫn chứng chỉ nên là tên người nổi tiếng.", "Dẫn chứng không cần được giải thích.", "Dẫn chứng nên càng ít càng tốt."),
    ("Liên hệ bản thân cần cụ thể và có hành động phù hợp.", "Liên hệ bản thân chỉ cần hứa hẹn chung chung.", "Liên hệ bản thân phải lặp lại toàn bộ bài mẫu.", "Liên hệ bản thân không cần thật."),
    ("Câu văn cần mạch lạc và đúng chính tả.", "Lỗi chính tả không ảnh hưởng đến bài viết.", "Câu văn càng rối càng thể hiện suy nghĩ sâu.", "Không cần đọc lại bài trước khi nộp."),
    ("Nên lập dàn ý trước khi viết bài hoàn chỉnh.", "Viết bài không cần xác định ý chính.", "Dàn ý làm giảm chất lượng bài viết.", "Chỉ cần viết liên tục mà không kiểm tra."),
    ("Cần phân biệt diễn đạt và sao chép nguyên văn.", "Sao chép nguyên văn luôn được đánh giá cao.", "Không cần ghi nguồn khi dùng ý của người khác.", "Diễn đạt lại làm mất hoàn toàn ý nghĩa."),
    ("Đoạn văn cần có câu chủ đề và câu triển khai.", "Mỗi câu trong đoạn nên nói một ý không liên quan.", "Đoạn văn không cần thứ tự ý.", "Câu chủ đề luôn phải nằm cuối đoạn."),
    ("Cách liên kết câu giúp người đọc theo dõi dễ hơn.", "Từ nối không có tác dụng gì.", "Nên tránh mọi từ nối.", "Mạch văn chỉ phụ thuộc vào độ dài câu."),
    ("Khi đọc hiểu, cần xác định từ khóa trong câu hỏi.", "Chỉ cần đọc lướt và chọn đáp án dài nhất.", "Không cần đối chiếu thông tin trong bài.", "Mọi từ trong bài đều quan trọng như nhau."),
    ("Thông tin suy luận phải dựa trên dữ kiện của văn bản.", "Suy luận có thể bịa thêm chi tiết.", "Suy luận chỉ dựa vào cảm xúc cá nhân.", "Không cần kiểm tra lại suy luận."),
    ("Ý chính của đoạn văn thường được thể hiện qua nhiều câu.", "Ý chính luôn là câu đầu tiên.", "Ý chính chỉ nằm ở tiêu đề.", "Không thể xác định ý chính của đoạn."),
    ("Thuyết minh cần giới thiệu đối tượng và các đặc điểm.", "Thuyết minh chỉ cần nêu cảm nhận cá nhân.", "Thuyết minh không cần thông tin.", "Thuyết minh nên viết như một câu chuyện."),
    ("Viết thư cần đúng đối tượng và mục đích.", "Thư không cần lời chào và lời kết.", "Có thể dùng cùng một nội dung cho mọi đối tượng.", "Ngôn ngữ thư không cần lịch sự."),
    ("Khi viết lại câu, phải giữ nguyên ý chính.", "Có thể xóa bớt thông tin quan trọng.", "Chỉ cần câu mới dài hơn câu cũ.", "Không cần kiểm tra ngữ pháp."),
    ("Nên đọc to để nhận ra câu khó hiểu.", "Đọc to không giúp cải thiện bài viết.", "Chỉ cần đọc trong đầu khi đã chắc chắn.", "Không cần sửa câu quá dài."),
    ("Sửa lỗi diễn đạt giúp bài viết rõ ràng hơn.", "Lỗi diễn đạt không cần sửa nếu ý đã hiểu.", "Nên thêm thật nhiều tính từ vào mọi câu.", "Càng ngắn càng tốt dù thiếu thông tin."),
]


def _tao_van_ky_nang(code, n, stt):
    ds, so = (VAN_KY_NANG, 4) if code == "ky_nang_viet" else (VAN_KY_NANG[:10], 7)
    dung, s1, s2, s3 = ds[(n - 1) % len(ds)]
    mau = (n - 1) // len(ds) % so
    hoi = [
        "Nhận định nào đúng về kĩ năng viết văn lớp 9?",
        "Khi rèn luyện kĩ năng viết, em nên lựa chọn cách nào?",
        "Điều nào giúp bài viết đạt hiệu quả cao hơn?",
        "Trong quá trình viết bài, nguyên tắc nào sau đây là đúng?",
    ][mau % 4]
    if code == "doc_hieu_tho":
        hoi = "Về đọc hiểu thơ, nhận định nào sau đây chính xác?"
    return _cau_moi(hoi, dung, [s1, s2, s3], dung, 1 if code != "noi_nghe" else 2,
                    "ky_nang", code, (code, n, mau))


VAN_NGON_NGU = [
    ("Việc dân gian", "Một sự việc có thật đã xảy ra", "Một quan niệm sai lầm", "Một hiện tượng tự nhiên", "Câu 'Một con ngựa đau, cả tàu bỏ chạy' là thành ngữ."),
    ("Tục ngữ", "Một câu ngắn gọn chứa đúc kết kinh nghiệm", "Một câu đùa về nghề nghiệp", "Một tên gọi khác của nhân vật", "Tục ngữ thường mang tính giáo dục và dễ nhớ."),
    ("Ca dao", "Lời hát dân gian có vần điệu", "Bài hát chỉ dùng trong đám tang", "Một loại truyện hiện đại", "Ca dao phản ánh đời sống và tình cảm của nhân dân."),
    ("Truyện cổ tích", "Truyện hư cấu thể hiện khát vọng tốt đẹp", "Bản ghi chép hành chính", "Bài báo thời sự", "Truyện cổ tích thường có nhân vật và tình huống kì ảo."),
    ("Ẩn dụ", "Gọi tên sự vật này bằng tên sự vật khác có nét tương đồng", "Nói rõ nghĩa đen của từ", "Lặp lại một từ nhiều lần", "Ẩn dụ tạo hình ảnh giàu sức gợi."),
    ("So sánh", "Nêu sự tương đồng bằng như, bằng, as", "Phủ nhận hoàn toàn sự vật", "Mô tả bằng âm thanh", "So sánh làm nổi bật đặc điểm được so sánh."),
    ("Nhân hóa", "Gọi sự vật bằng tính cách, hành động của người", "Nói về một con số", "Đặt câu hỏi tu từ", "Nhân hóa gợi cảm xúc và sự gần gũi."),
    ("Điệp ngữ", "Lặp lại từ, cụm từ ở đầu nhiều câu", "Thay một từ bằng từ trái nghĩa", "Viết tắt tên riêng", "Điệp ngữ nhấn mạnh cảm xúc hoặc ý chính."),
    ("Nghịch lý", "Phát biểu ngược với nhận thức thông thường", "Một phép tính đúng", "Một lỗi đánh máy", "Nghịch lý buộc người đọc phải suy ngẫm."),
    ("Hỏi tu từ", "Câu hỏi không nhằm xin thông tin", "Câu hỏi cần trả lời bằng số liệu", "Một dạng bài tập toán", "Hỏi tu từ nhấn mạnh hoặc kêu gọi."),
    ("Thán từ", "Tiếng kêu biểu lộ cảm xúc", "Tên một địa danh", "Một động từ quá khứ", "Thán từ làm tăng sức biểu cảm."),
    ("Hoán dụ", "Dùng một phần để chỉ toàn thể", "Nói quá sự thật", "Giả vờ không biết điều mình biết", "Hoán dụ điển hình: 'Một mái nhà' để chỉ gia đình."),
    ("Phép điệp", "Lặp lại hình ảnh, cấu trúc để tạo nhịp điệu", "Đổi chủ ngữ giữa câu", "Dùng từ viết tắt", "Phép điệp góp phần tạo âm hưởng nghệ thuật."),
    ("Thể thơ", "Cách tổ chức câu và vần của bài thơ", "Nội dung chính trị của bài thơ", "Tên tác giả bài thơ", "Thể thơ ảnh hưởng đến nhịp đọc và cảm xúc."),
    ("Vần", "Sự tương đồng âm giữa các từ", "Màu sắc trong bài thơ", "Số câu trong bài", "Vần tạo âm hưởng và gợi cảm."),
    ("Nhịp thơ", "Khoảng dừng và độ dài các câu", "Chủ đề của tác phẩm", "Nghĩa của từng từ", "Nhịp thơ điều khiển tốc độ đọc."),
    ("Từ tượng hình", "Từ gợi hình ảnh giác quan", "Từ chỉ số đếm", "Tên một thì ngữ pháp", "Từ tượng hình giúp người đọc dễ hình dung."),
    ("Từ cảm", "Từ mang sắc thái tình cảm", "Tên riêng của địa danh", "Dấu câu", "Từ cảm thể hiện thái độ của người nói."),
    ("Ngôn ngữ trần thuật", "Ngôn ngữ kể lại sự việc", "Ngôn ngữ chỉ dùng trong thơ", "Ngôn ngữ không có chủ ngữ", "Trần thuật giúp thông tin được trình bày rõ ràng."),
    ("Ngôn ngữ miêu tả", "Ngôn ngữ tái hiện đặc điểm sự vật", "Ngôn ngữ chỉ dùng để đặt câu hỏi", "Tên một phép tu từ", "Miêu tả tạo hình ảnh cụ thể cho người đọc."),
]


def _tao_van_ngon_ngu(code, n, stt):
    dung, s1, s2, s3, giai = VAN_NGON_NGU[(n - 1) % len(VAN_NGON_NGU)]
    mau = (n - 1) // len(VAN_NGON_NGU) % 5
    hoi = ["Khái niệm nào dưới đây đúng?", "Nhận định nào phù hợp với nội dung đang học?",
           "Em hãy chọn cách giải thích chính xác nhất.", "Trong tiếng Việt, ý nào sau đây là đúng?",
           "Kiến thức nào giúp hiểu đúng văn bản?"][mau]
    return _cau_moi(hoi, dung, [s1, s2, s3], giai, (1 if (n - 1) // len(VAN_NGON_NGU) % 2 == 0 else 2) if code == "ngon_ngu" else 2,
                    "tong_hop", code, (code, n, mau))


VAN_DOC_HIEU = [
    ("Buổi sáng ở thư viện trường yên tĩch. Các bạn đọc sách, chuẩn bị bài và trao đổi nhóm nhỏ.",
     "Không gian thư viện", "Một buổi học thể dục", "Một chuyến du lịch", "Một buổi biểu diễn",
     "Các bạn đang học và trao đổi bài", "Các bạn đang thi đấu", "Các bạn đang xây trường", "Các bạn đang nấu ăn",
     "Giới thiệu không gian học tập", "Kể lại một tai nạn", "Tuyên truyền một sản phẩm", "Than phiền về thời tiết",
     "Tác giả muốn gợi không khí yên tĩnh", "Tác giả muốn kể một câu chuyện hài", "Tác giả muốn bác bỏ việc đọc sách", "Tác giả muốn quảng cáo thư viện",
     "yên tĩnh", "ồn ào", "nguy hiểm", "khó chịu"),
    ("Hoa đào nở đầu xuân, đánh dấu mùa lễ hội ở quê em. Cả làng cùng trang hoí và đón khách.",
     "Hoa đào", "Hoa hồng", "Hoa sen", "Hoa hướng dương",
     "Làng đón khách dịp Tết", "Làng trồng lúa mùa hè", "Làng xây cầu mới", "Làng tổ chức hội chạy",
     "Miêu tả không khí ngày Tết", "Giới thiệu một trường học", "Hướng dẫn trồng hoa", "Kể chuyện công nghiệp",
     "Tác giả gắn hoa đào với Tết", "Tác giả muốn khuyên không trồng hoa", "Tác giả kể về mùa đông", "Tác giả nói về du lịch biển",
     "đón khách", "đuổi khách", "đóng cửa", "đổi nghề"),
    ("Chiếc xe đạp giúp em đến trường mỗi ngày. Ngoài việc tiết kiệm tiền, em còn tập thể dục thường xuyên.",
     "Xe đạp", "Xe buýt", "Tàu hỏa", "Máy bay",
     "Tiết kiệm tiền và tập thể dục", "Đi nhanh hơn máy bay", "Tránh mọi va chạm", "Không cần đường đi",
     "Nêu lợi ích của xe đạp", "Hướng dẫn sửa xe", "Than vãn về đường phố", "Quảng cáo ô tô",
     "Xe đạp có nhiều lợi ích", "Xe đạp rất nguy hiểm", "Xe đạp không thể giúp tập thể dục", "Xe đạp chỉ dành cho trẻ nhỏ",
     "thường xuyên", "hiếm khi", "một lần", "không bao giờ"),
    ("Các bạn tình nguyện dọn vệ sinh công viên vào sáng Chủ nhật. Rác được phân loại và đưa đến điểm thu gom.",
     "Dọn công viên", "Thi đá bóng", "Học tiếng Anh", "Đi chợ",
     "Phân loại rác", "Đốt rác tại chỗ", "Chôn rác dưới đất", "Đổ rác xuống sông",
     "Kể hoạt động tình nguyện", "Giới thiệu một nghề nghiệp", "Hướng dẫn nấu ăn", "Kể chuyện giả tưởng",
     "Hoạt động bảo vệ môi trường có thể bắt đầu từ việc nhỏ", "Công viên không cần người dọn dẹp", "Rác nên được đổ xuống sông", "Tình nguyện là việc không cần thiết",
     "tình nguyện", "bắt buộc", "riêng tư", "bí mật"),
    ("Mưa lớn kéo dài khiến nhiều tuyến phố ngập nước. Người dân cùng nhau đắp bao cát và hỗ trợ người già.",
     "Ngập nước", "Nắng nóng", "Hạn hán", "Băng giá",
     "Đắp bao cát và hỗ trợ người già", "Đi nghỉ ở biển", "Mở tiệc ngoài trời", "Trồng thêm hoa",
     "Kể hậu quả của mưa lớn", "Quảng cáo đồ chống nắng", "Giới thiệu món ăn", "Nói về lịch sử thành phố",
     "Người dân thể hiện tinh thần đoàn kết", "Mọi người bỏ chạy", "Mưa không gây ngập", "Không ai cần hỗ trợ",
     "khiến", "ngăn", "xóa", "giảm hoàn toàn"),
    ("Em thích đọc sách vào buổi tối vì không gian yên tĩnh. Sau khi học xong, em chép lại những từ mới.",
     "Buổi tối", "Buổi trưa", "Sáng sớm", "Nửa đêm",
     "Chép lại từ mới", "Vẽ tranh", "Chơi thể thao", "Nấu cơm",
     "Kể thói quen học tập", "Giới thiệu một bệnh", "Hướng dẫn mua sách", "Kể về thời tiết",
     "Em tạo thói quen học đều đặn", "Em không thích sách", "Em chỉ đọc vào ban ngày", "Em không bao giờ chép từ",
     "yên tĩnh", "hỗn loạn", "đông đúc", "khó chịu"),
    ("Mùa hè ở quê em thường có nhiều hoa quả. Mẹ làm nước mía và bán ở chợ buổi sáng.",
     "Mùa hè", "Mùa thu", "Mùa đông", "Mùa xuân",
     "Làm nước mía", "Đánh bắt cá", "Thu hoạch lúa", "Dệt vải",
     "Miêu tả một việc làm quen thuộc", "Kể về chiến tranh", "Hướng dẫn lập trình", "Thuyết minh về vũ trụ",
     "Quê em có nhiều hoa quả vào mùa hè", "Quê em không có chợ", "Mẹ không bao giờ làm nước mía", "Chỉ có mùa đông mới bán nước mía",
     "thường", "chưa từng", "không thể", "hết sức hiếm"),
    ("Trường em tổ chức hội thi kể chuyện. Các bạn tự tin trước lớp và lắng nghe bạn khác.",
     "Kể chuyện", "Bơi lội", "Nấu ăn", "Lái xe",
     "Tự tin và lắng nghe", "Im lặng hoàn toàn", "Chạy trốn khỏi lớp", "Phá hoại cuộc thi",
     "Kể một hoạt động ngoại khóa", "Giới thiệu sản phẩm", "Hướng dẫn sửa máy", "Than phiền về bài học",
     "Cuộc thi giúp các bạn rèn kĩ năng nói", "Cuộc thi không có ý nghĩa", "Các bạn sợ phát biểu", "Không ai lắng nghe",
     "tự tin", "rụt rè", "tức giận", "bối rối"),
    ("Vì muốn bảo vệ rừng, cả lớp làm thùng phân loại rác. Mỗi tuần, các bạn cùng kiểm tra và ghi nhật ký.",
     "Bảo vệ rừng", "Xây hồ bơi", "Mở quán ăn", "Sửa xe",
     "Phân loại rác", "Chặt cây", "Đốt rác", "Thải rác xuống suối",
     "Kể hoạt động của cả lớp", "Thuyết minh về di tích", "Kể chuyện hoang đường", "Quảng cáo du lịch",
     "Cả lớp cùng hành động vì môi trường", "Chỉ giáo viên làm việc", "Học sinh không cần tham gia", "Rừng không cần bảo vệ",
     "mỗi tuần", "mỗi năm", "một lần duy nhất", "không bao giờ"),
    ("Sách là người bạn giúp em hiểu thêm về thế giới. Đọc sách, em học cách suy nghĩ và diễn đạt tốt hơn.",
     "Sách", "Đá", "Nước", "Đất",
     "Hiểu thế giới và diễn đạt tốt hơn", "Chạy nhanh hơn", "Trồng cây tốt hơn", "Không cần suy nghĩ",
     "Nêu giá trị của đọc sách", "Hướng dẫn in sách", "Kể về thiên tai", "Quảng cáo điện thoại",
     "Đọc sách có lợi cho tư duy", "Sách không mang lại tri thức", "Đọc sách làm em lười", "Chỉ cần đọc sách là giỏi môn thể thao",
     "người bạn", "kẻ thù", "vật cản", "món ăn"),
    ("Trước khi đến lớp, Nam kiểm tra đồ dùng học tập. Anh luôn mang theo bút, vở và thẻ học sinh.",
     "Nam", "Lan", "Hoa", "Minh",
     "Bút, vở và thẻ học sinh", "Bàn, ghế và bảng", "Nồi, chảo và đũa", "Bóng, giày và lưới",
     "Giới thiệu thói quen chuẩn bị", "Kể chuyện phòng thi", "Hướng dẫn nấu ăn", "Miêu tả sân chơi",
     "Nam chuẩn bị đồ dùng cẩn thận", "Nam thường quên đồ", "Nam không đi học", "Nam mua đồ thể thao",
     "luôn", "chưa bao giờ", "hiếm khi", "một lần"),
    ("Bác nông dân quan sát trời và lá cây để đoán thời tiết. Kinh nghiệm lâu đời giúp bác chọn ngày gieo hạt.",
     "Bác nông dân", "Cô giáo", "Bác sĩ", "Kỹ sư",
     "Quan sát trời và lá cây", "Đọc truyện tranh", "Chơi trò chơi", "Nghe nhạc",
     "Kể về kinh nghiệm nghề nghiệp", "Giới thiệu một trường học", "Hướng dẫn mua áo", "Kể về môn thể thao",
     "Kinh nghiệm giúp bác dự đoán thời tiết", "Bác không hiểu gì về cây trồng", "Thời tiết không ảnh hưởng đến gieo hạt", "Lá cây không liên quan gì",
     "lâu đời", "mới bắt đầu", "không rõ nguồn gốc", "vừa mới nghĩ ra"),
    ("Những người bạn cùng nhau sửa chiếc cầu nhỏ để bạn nhỏ đi học an toàn hơn. Mỗi người góp một việc.",
     "Sửa cầu", "Chặt cây", "Đóng thuyền", "Trồng hoa",
     "Góp sức cùng nhau", "Làm việc một mình", "Bỏ mặc bạn nhỏ", "Phá cầu khác",
     "Kể hoạt động đoàn kết", "Than phiền về giao thông", "Giới thiệu nghề cá", "Hướng dẫn chơi game",
     "Sự đoàn kết giúp hoàn thành việc có ý nghĩa", "Bạn nhỏ không cần đi học", "Cầu cũ vẫn an toàn", "Không ai cần hợp tác",
     "an toàn hơn", "nguy hiểm hơn", "khó đi hơn", "xa hơn"),
    ("Vào mùa mưa, nhiều người dân đội mưa đi làm. Các em học sinh vẫn đến trường đúng giờ.",
     "Mùa mưa", "Mùa nắng", "Mùa khô", "Mùa xuân",
     "Đến trường đúng giờ", "Nghỉ học cả tháng", "Đi chơi suốt ngày", "Không mang đồ",
     "Kể thói quen trong mùa mưa", "Giới thiệu lễ hội", "Hướng dẫn trồng rau", "Quảng cáo áo mưa",
     "Học sinh vẫn chủ động đến trường", "Mưa khiến mọi người nghỉ việc", "Không ai đội mưa", "Trường học đóng cửa",
     "đúng giờ", "muộn giờ", "không bao giờ", "bất kì lúc nào"),
    ("Mỗi khi nhìn thấy rác trên sân, Mai nhặt bỏ. Em cũng nhắc bạn giữ trường sạch và xanh.",
     "Mai", "Nam", "Bình", "Hoa",
     "Nhặt rác và nhắc bạn", "Làm hỏng cây", "Vứt rác", "Đánh bạn",
     "Kể hành động bảo vệ môi trường", "Giới thiệu một môn học", "Hướng dẫn vẽ tranh", "Kể chuyện thần tiên",
     "Mai có ý thức giữ sạch trường học", "Mai không quan tâm đến môi trường", "Bạn của Mai đều vứt rác", "Sân trường không cần sạch",
     "xanh", "bẩn", "ô nhiễm", "khô cằn"),
]


def _tao_van_doc_hieu(code, n, stt):
    p = VAN_DOC_HIEU[(n - 1) // 5 % len(VAN_DOC_HIEU)]
    k = (n - 1) % 5
    hoi = ["Đoạn văn chủ yếu nói về điều gì?", "Theo đoạn văn, hoạt động nào được nhắc đến?",
           "Mục đích chính của đoạn văn là gì?", "Ý nào sau đây phù hợp nhất với đoạn văn?",
           "Từ nào trong đoạn văn có nghĩa phù hợp với ngữ cảnh?"][k]
    dung = p[1 + k * 4]
    sai = list(p[2 + k * 4:5 + k * 4])
    return _cau_moi(hoi + "\n“" + p[0] + "”", dung, sai, "Thông tin phù hợp được thể hiện trực tiếp hoặc có thể suy ra từ đoạn văn.",
                    2, "ky_nang", code, (code, n))


VAN_NGHI_LUAN = [
    ("giá trị của đọc sách", "Đọc sách mở rộng tri thức và rèn luyện tư duy", "Sách chỉ để giải trí", "Đọc sách không cần chọn lựa", "Chỉ sách dày mới có giá trị"),
    ("thất bại", "Thất bại giúp con người rút kinh nghiệm và trưởng thành", "Thất bại chấm dứt mọi cơ hội", "Nên tránh mọi thử thách", "Thất bại không đem lại bài học"),
    ("sống thật", "Sống thật là giữ giá trị bản thân và chịu trách nhiệm", "Sống thật là làm hài lòng tất cả mọi người", "Sống thật là phủ nhận ý kiến của người khác", "Sống thật là bỏ qua đạo đức"),
    ("lòng tự trọng", "Tự trọng gắn với danh dự và trách nhiệm", "Tự trọng là tự cao tự đại", "Tự trọng là sợ mọi thất bại", "Tự trọng không cần hành động cụ thể"),
    ("lòng biết ơn", "Biết ơn thể hiện bằng lời nói và hành động cụ thể", "Biết ơn chỉ là một cảm xúc nhất thời", "Biết ơn đồng nghĩa với nợ nần", "Không cần quan tâm đến người giúp mình"),
    ("bảo vệ môi trường", "Mỗi người có thể bắt đầu bằng hành động nhỏ", "Chỉ nhà nước mới có trách nhiệm", "Môi trường không liên quan đến học sinh", "Bảo vệ môi trường là việc của tương lai"),
    ("lòng nhân ái", "Nhân ái kết nối con người và xoa dịu nỗi đau", "Nhân ái là sự ban ơn một chiều", "Nhân ái không cần sự thấu hiểu", "Giúp người khác luôn có lợi cho bản thân"),
    ("ước mơ và hành động", "Hành động cụ thể là con đường hiện thực hóa ước mơ", "Ước mơ tự nhiên sẽ trở thành hiện thực", "Chỉ cần mơ mà không cần cố gắng", "Ước mơ không cần kế hoạch"),
    ("giá trị thời gian", "Thời gian cần được sắp xếp và sử dụng có mục đích", "Thời gian là vô hạn", "Chỉ người lớn mới cần quản lí thời gian", "Lãng phí thời gian không ảnh hưởng gì"),
    ("công nghệ", "Cần sử dụng công nghệ có mục tiêu và kiểm soát", "Công nghệ không có tác hại", "Dùng thiết bị càng nhiều càng tốt", "Không cần bảo vệ dữ liệu cá nhân"),
    ("tinh thần đoàn kết", "Đoàn kết cần sự tin tưởng và chia sẻ", "Đoàn kết là làm thay người khác", "Đoàn kết không cần mục tiêu chung", "Chỉ gia đình mới cần đoàn kết"),
    ("tôn trọng khác biệt", "Khác biệt là tự nhiên và cần được tôn trọng", "Mọi người phải giống nhau", "Khác biệt luôn gây hại", "Không cần lắng nghe quan điểm khác"),
    ("ý chí", "Thất bại là dịp rèn luyện ý chí", "Người có ý chí không bao giờ thất bại", "Ý chí là cứng đầu", "Không cần học từ sai lầm"),
    ("trách nhiệm với đất nước", "Người trẻ cần trau dồi tri thức và đạo đức", "Tương lai đất nước chỉ phụ thuộc người lớn", "Học sinh không có trách nhiệm gì", "Chỉ cần nói mà không cần hành động"),
    ("bản sắc văn hóa", "Cần cởi mở tiếp thu nhưng giữ gìn giá trị cốt lõi", "Bản sắc là nguyên nhân của mọi xung đột", "Không cần giáo dục truyền thống", "Toàn cầu hóa khiến văn hóa không còn ý nghĩa"),
    ("sức khỏe tinh thần", "Cân bằng học tập, nghỉ ngơi và chia sẻ", "Áp lực phải chịu một mình", "Ngủ không liên quan đến sức khỏe", "Không cần tìm hỗ trợ khi khó khăn"),
    ("giao tiếp", "Lắng nghe và diễn đạt rõ ràng giúp tránh hiểu lầm", "Nói nhiều là giao tiếp tốt", "Không cần tôn trọng người nghe", "Giao tiếp chỉ bằng lời nói"),
    ("trách nhiệm của thanh thiếu niên", "Cần biết lựa chọn và chịu hậu quả", "Thanh thiếu niên chưa cần trách nhiệm", "Chỉ người thành công mới có trách nhiệm", "Trách nhiệm chỉ áp dụng ở trường"),
]


def _tao_van_nghi_luan(code, n, stt):
    chu_de, dung, s1, s2, s3 = VAN_NGHI_LUAN[(n - 1) % len(VAN_NGHI_LUAN)]
    khia = (n - 1) // len(VAN_NGHI_LUAN) % 5
    hoi = ["Khi triển khai luận điểm về %s, ý nào đúng?", "Để bài nghị luận về %s sâu sắc, cần chú ý điều gì?",
           "Nhận định nào phù hợp khi nghị luận về %s?", "Luận cứ nào vững chắc cho vấn đề %s?",
           "Giải pháp nào hợp lí khi nói về %s?"][khia]
    return _cau_moi(hoi % chu_de, dung, [s1, s2, s3], "Luận điểm cần đúng trọng tâm và có lập luận, dẫn chứng phù hợp.",
                    2, "ky_nang", code, (code, n, khia))


VAN_TONG_HOP = [
    ("Văn học dân gian phản ánh đời sống và tâm tưởng của nhân dân.", "Văn học dân gian chỉ do một tác giả viết.", "Văn học dân gian không có vần điệu.", "Văn học dân gian không liên quan đến đời sống."),
    ("Truyện dân gian thường thể hiện khát vọng công lý.", "Truyện dân gian luôn ca ngợi kẻ ác.", "Truyện dân gian không có nhân vật.", "Truyện dân gian chỉ nói về chiến tranh."),
    ("Câu ca dao là một phần của văn học dân gian.", "Ca dao không bao giờ có tính dân gian.", "Ca dao chỉ viết bằng tiếng nước ngoài.", "Ca dao không thể lưu truyền bằng lời."),
    ("Giá trị nhân sinh góp phần định hướng cách sống.", "Giá trị nhân sinh không ảnh hưởng hành động.", "Chỉ tài sản mới tạo giá trị con người.", "Giá trị nhân sinh không cần được rèn luyện."),
    ("Đạo lí cần được thể hiện trong quan hệ với người khác.", "Đạo lí chỉ là lời nói.", "Đạo lí không liên quan đến lương tâm.", "Đạo lí có thể thay đổi tùy lợi ích cá nhân."),
    ("Tình yêu thương giúp con người vượt qua khó khăn.", "Tình yêu thương là trách nhiệm một chiều.", "Tình yêu thương không cần sự quan tâm.", "Tình yêu thương chỉ tồn tại trong gia đình."),
    ("Trách nhiệm là nhận biết và làm tốt phần việc của mình.", "Trách nhiệm chỉ dành cho người lớn.", "Trách nhiệm không cần hành động.", "Trách nhiệm là quyền đòi hỏi người khác."),
    ("Lòng can đảm giúp con người đứng lên sau thất bại.", "Can đảm là không bao giờ sợ hãi.", "Can đảm là liều lĩnh.", "Can đảm không cần sự chuẩn bị."),
    ("Lòng khiêm tốn giúp con người tiếp tục học hỏi.", "Khiêm tốn là xem nhẹ bản thân.", "Khiêm tốn không cần tôn trọng người khác.", "Khiêm tốn là tránh mọi thành công."),
    ("Sự thật cần được bảo vệ bằng chứng cứ.", "Sự thật chỉ dựa vào lời đồn.", "Không cần phân biệt thông tin thật giả.", "Sự thật do số đông quyết định."),
    ("Công bằng là cơ sở của quan hệ xã hội.", "Công bằng nghĩa là đối xử giống hệt nhau.", "Công bằng không cần tôn trọng hoàn cảnh.", "Chỉ người mạnh mới cần công bằng."),
    ("Tự do đi kèm trách nhiệm.", "Tự do là làm bất kì điều gì.", "Tự do không cần tôn trọng người khác.", "Tự do đồng nghĩa vô kỷ luật."),
    ("Tri thức giúp con người lựa chọn tốt hơn.", "Tri thức không ảnh hưởng đến cuộc sống.", "Chỉ cần may mắn là thành công.", "Học tập không cần mục tiêu."),
    ("Lịch sử giúp hiểu hiện tại và định hướng tương lai.", "Lịch sử chỉ là những ngày tháng đã qua.", "Không cần học lịch sử.", "Hiện tại không liên quan đến quá khứ."),
    ("Văn hóa gia đình được hình thành qua lối sống hằng ngày.", "Văn hóa gia đình chỉ thể hiện trong lễ Tết.", "Gia đình không ảnh hưởng đến nhân cách.", "Không cần trao đổi trong gia đình."),
    ("Sự đồng cảm giúp thấu hiểu nỗi đau của người khác.", "Đồng cảm là đồng ý với mọi hành vi.", "Đồng cảm không cần lắng nghe.", "Đồng cảm chỉ có ở người trẻ."),
    ("Kỉ luật giúp tập thể hoạt động hiệu quả.", "Kỉ luật là hạn chế tự do cá nhân.", "Không cần quy tắc chung.", "Kỉ luật chỉ áp dụng trong trường học."),
    ("La động động là giá trị và niềm tự hào.", "Lao động chỉ nhằm kiếm tiền.", "Học sinh không cần lao động.", "Lao động không cần sự sáng tạo."),
    ("Thế hệ trẻ cần kế thừa và phát huy truyền thống.", "Truyền thống luôn lỗi thời.", "Không cần hiểu cội nguồn.", "Phát huy truyền thống là từ chối cái mới."),
    ("Mỗi con người đều có cơ hội trưởng thành.", "Chỉ tài năng mới trưởng thành được.", "Không cần nỗ lực để thay đổi.", "Môi trường không ảnh hưởng đến con người."),
]


def _tao_van_tong_hop(code, n, stt):
    dung, s1, s2, s3 = VAN_TONG_HOP[(n - 1) % len(VAN_TONG_HOP)]
    mau = (n - 1) // len(VAN_TONG_HOP) % (3 if code == "tu_tuong" else 3)
    hoi = ("Nhận định nào đúng về giá trị nhân sinh?", "Ý nào phù hợp với tư tưởng, đạo lí trong cuộc sống?",
           "Kiến thức nào giúp con người sống có trách nhiệm hơn?")[mau]
    if code == "dan_chung":
        hoi = ("Nhận định nào đúng về văn học dân gian?", "Đặc điểm nào phù hợp với truyện dân gian?",
               "Giá trị nào được thể hiện trong văn học dân gian?")[mau]
    return _cau_moi(hoi, dung, [s1, s2, s3], dung, 1 if code == "tu_tuong" else 2, "tong_hop", code, (code, n, mau))


def _tao_van(code, n, stt):
    if code in TAC_PHAM_VAN:
        ten, ds = TAC_PHAM_VAN[code]
        dung = ds[(n - 1) % len(ds)]
        mau = (n - 1) // len(ds) % 5
        hoi = ["Nhận định nào đúng về tác phẩm “%s”?" % ten, "Khi phân tích “%s”, điều nào sau đây phù hợp?" % ten,
               "Nội dung nào thể hiện đúng giá trị của “%s”?" % ten, "Trong quá trình học “%s”, em cần ghi nhận ý nào?" % ten,
               "Giải thích nào chính xác về một đặc điểm của “%s”?" % ten][mau]
        sai = [VAN_SAI[(n + i) % len(VAN_SAI)] for i in range(3)]
        hk, don = DANG_VAN[code][1], DANG_VAN[code][2]
        return _cau_moi(hoi, dung, sai, dung, hk, don, code, (code, n, mau))
    if code in ("ky_nang_viet", "doc_hieu_tho"):
        return _tao_van_ky_nang(code, n, stt)
    if code == "doc_hieu":
        return _tao_van_doc_hieu(code, n, stt)
    if code == "nghi_luan":
        return _tao_van_nghi_luan(code, n, stt)
    if code in ("ngon_ngu", "noi_nghe"):
        return _tao_van_ngon_ngu(code, n, stt)
    return _tao_van_tong_hop(code, n, stt)


ANH_PHAT_AM = [
    ("c[a]ke, n[a]me, m[a]p, l[a]ke", "map", "'map' có /æ/; các từ còn lại có /eɪ/."),
    ("w[a]nt, w[a]sh, w[a]tch, w[a]ter", "water", "'water' có âm /ɔː/ hoặc /ɑː/; các từ còn lại có /ɒ/."),
    ("cl[o]ck, sh[o]p, g[o], h[o]me", "go", "'go' có /əʊ/; các từ còn lại có /ɒ/."),
    ("s[ee], m[ee]t, h[ea]d, b[ee]", "head", "'head' có /e/; các từ còn lại có /iː/."),
    ("c[a]t, h[a]t, w[a]lk, t[a]lk", "talk", "'talk' không phát âm âm /æ/ ở vị trí gạch chân."),
    ("b[oo]k, l[oo]k, f[oo]d, g[oo]d", "food", "'food' có /uː/; các từ còn lại có /ʊ/."),
    ("th[i]s, b[i]ke, s[i]t, f[i]sh", "bike", "'bike' có /aɪ/; các từ còn lại có /ɪ/."),
    ("n[ow], h[ow], kn[ow], c[ow]", "cow", "'cow' có /aʊ/; các từ còn lại có /əʊ/."),
    ("sh[e], m[e], w[e]st, b[e]d", "bed", "'bed' có /e/; các từ còn lại có /iː/."),
    ("c[a]r, st[a]rt, f[a]ther, m[a]p", "map", "'map' có /æ/; các từ còn lại có /ɑː/."),
    ("h[ou]se, bl[ou]se, m[ou]se, c[ou]gh", "cough", "'cough' có âm /ɒ/; các từ còn lại có /aʊ/."),
    ("ph[o]ne, sh[o]w, ch[o]colate, n[o]te", "chocolate", "'chocolate' có âm /ɒ/; các từ còn lại có /əʊ/."),
    ("[ch]air, s[ch]ool, [sh]op, [c]at", "cat", "'cat' bắt đầu bằng /k/; các từ còn lại có âm gần /tʃ/."),
    ("[th]ink, pa[th], [f]ive, [v]oice", "five", "'five' bắt đầu bằng /f/; 'think', 'path' có /θ/."),
    ("[s]ea, [c]ity, [s]ugar, [c]lass", "city", "'city' bắt đầu bằng /s/; các từ còn lại bắt đầu bằng /k/."),
    ("book[s], pen[s], lamp[s], hat[s]", "pens", "'pens' kết thúc bằng /nz/; các từ còn lại kết thúc bằng /s/."),
    ("lik[e], lov[e], clos[e], watch[es]", "watches", "'watches' đọc /ɪz/; các từ còn lại đọc /z/."),
    ("walk[ed], play[ed], clean[ed], visit[ed]", "played", "'played' đọc /d/; 'walked' và 'cleaned' đọc /t/."),
]


ANH_TU_VUNG = [
    ("protect the environment", "bảo vệ môi trường", "destroy the environment", "ignore the environment", "buy the environment"),
    ("renewable energy", "năng lượng tái tạo", "năng lượng không giới hạn về tiền", "nhiên liệu hóa thạch", "rác thải nhựa"),
    ("public transport", "phương tiện giao thông công cộng", "xe đạp cá nhân", "đường cao tốc", "bãi đỗ xe"),
    ("traffic congestion", "ùn tắc giao thông", "an toàn giao thông", "luật giao thông", "vỉa hè"),
    ("reduce waste", "giảm thiểu rác thải", "tăng rác thải", "đốt rác thải", "vứt rác thải"),
    ("raise awareness", "nâng cao nhận thức", "giảm nhận thức", "che giấu thông tin", "bỏ qua vấn đề"),
    ("volunteer work", "công việc tình nguyện", "công việc bắt buộc", "việc làm ban đêm", "nghỉ ngơi"),
    ("healthy lifestyle", "lối sống lành mạnh", "lối sống bận rộn", "chế độ ăn kiêng", "thói quen đi muộn"),
    ("balanced diet", "chế độ ăn cân bằng", "chế độ ăn nhiều đường", "chế độ ăn một món", "bữa ăn muộn"),
    ("concentrate on", "tập trung vào", "bỏ qua", "tán gẫu về", "phản đối"),
    ("make a decision", "đưa ra quyết định", "trả lời câu hỏi", "kể một câu chuyện", "làm bài tập"),
    ("pay attention", "chú ý", "phân tán", "quên mất", "từ chối"),
    ("take notes", "ghi chú", "xóa bài", "đọc nhanh", "nói chuyện"),
    ("achieve a goal", "đạt được mục tiêu", "từ bỏ mục tiêu", "thay đổi mục tiêu", "che giấu mục tiêu"),
    ("cultural heritage", "di sản văn hóa", "công nghệ mới", "đường cao tốc", "sản phẩm công nghiệp"),
    ("tourist attraction", "điểm thu hút khách du lịch", "cơ quan hành chính", "nhà máy", "bệnh viện"),
    ("job opportunity", "cơ hội việc làm", "thời gian rảnh", "chi phí sinh hoạt", "kì nghỉ"),
    ("digital footprint", "dấu chân số", "dấu chân thật", "vết giày", "địa chỉ nhà"),
    ("misinformation", "thông tin sai lệch", "thông tin chính xác", "kiến thức chuyên môn", "tin tức thể thao"),
    ("endangered species", "loài có nguy cơ tuyệt chủng", "loài phổ biến", "loài thú cưng", "cây trồng"),
    ("climate change", "biến đổi khí hậu", "thay đổi thời tiết trong ngày", "bảo vệ rừng", "tiết kiệm điện"),
    ("global warming", "nóng lên toàn cầu", "mùa hè nóng", "đợt nắng nóng", "nhiệt độ phòng"),
    ("natural wonder", "kì quan thiên nhiên", "công trình nhân tạo", "trung tâm thương mại", "sân bay"),
    ("work-life balance", "cân bằng công việc và cuộc sống", "làm việc liên tục", "nghỉ hưu sớm", "tăng ca"),
    ("apply for a job", "ứng tuyển việc làm", "từ chối việc làm", "nghỉ việc", "mở công ty"),
    ("gain experience", "tích lũy kinh nghiệm", "mất kinh nghiệm", "quên kĩ năng", "tránh thử thách"),
    ("keep in touch", "giữ liên lạc", "cắt liên lạc", "tránh mặt", "xóa thông tin"),
    ("look after", "chăm sóc", "bỏ mặc", "đuổi đi", "ngăn cản"),
    ("get on well with", "quan hệ tốt với", "cãi nhau với", "tránh xa", "làm phiền"),
    ("be proud of", "tự hào về", "xấu hổ về", "sợ hãi về", "mệt mỏi vì"),
    ("be interested in", "quan tâm, hứng thú với", "không biết gì về", "chán ghét", "tránh né"),
    ("be good at", "giỏi về", "kém về", "mới bắt đầu", "ngại làm"),
    ("be responsible for", "chịu trách nhiệm về", "không liên quan đến", "từ chối", "chỉ quan sát"),
    ("be familiar with", "quen thuộc với", "xa lạ với", "sợ hãi", "bất đồng"),
    ("depend on", "phụ thuộc vào", "tách khỏi", "cạnh tranh với", "hỗ trợ"),
    ("contribute to", "góp phần vào", "cản trở", "phủ nhận", "loại bỏ"),
    ("benefit from", "được hưởng lợi từ", "chịu thiệt vì", "không liên quan", "từ chối"),
    ("deal with", "giải quyết, đối phó", "bỏ qua", "tạo ra", "che giấu"),
    ("focus on", "tập trung vào", "bỏ qua", "phản đối", "cạnh tranh"),
    ("take part in", "tham gia", "rút lui", "tổ chức", "quan sát"),
    ("set a goal", "đặt mục tiêu", "từ bỏ mục tiêu", "sai lầm", "trì hoãn"),
    ("overcome difficulties", "vượt qua khó khăn", "tạo thêm khó khăn", "tránh mọi việc", "phủ nhận khó khăn"),
    ("preserve traditions", "giữ gìn truyền thống", "xóa bỏ truyền thống", "thay đổi tất cả", "quên lịch sử"),
    ("improve skills", "cải thiện kĩ năng", "giảm kĩ năng", "bỏ học", "che giấu"),
    ("build confidence", "xây dựng sự tự tin", "làm mất tự tin", "tạo áp lực", "cô lập"),
    ("support each other", "hỗ trợ lẫn nhau", "cạnh tranh tiêu cực", "bỏ rơi nhau", "đổ lỗi"),
    ("make progress", "tiến bộ", "thụt lùi", "đứng yên", "từ bỏ"),
    ("face challenges", "đối mặt thử thách", "trốn tránh thử thách", "phủ nhận", "làm ngơ"),
    ("sustainable development", "phát triển bền vững", "khai thác tàn phá", "tăng trưởng vô hạn", "tiêu dùng vô tội vạ"),
    ("local community", "cộng đồng địa phương", "cộng đồng quốc tế", "trường học", "gia đình"),
]


def _tao_anh_phat_am(code, n, stt):
    ds, dung, giai = ANH_PHAT_AM[(n - 1) % len(ANH_PHAT_AM)]
    words = [x.strip() for x in ds.split(",")]
    sai = [x for x in words if x != dung][:3]
    u = (n - 1) // len(ANH_PHAT_AM) % 6 + 1
    hoi = ["Choose the word whose underlined part is pronounced differently: %s." % ds,
           "Which word has a different sound in the underlined part: %s?" % ds,
           "Find the odd one out by pronunciation: %s." % ds][(n - 1) % 3]
    return _cau_moi(hoi, dung, sai, giai, 1 if u <= 6 else 2, "u%d" % u, code, (code, n))


def _tao_anh_tu_vung(code, n, stt):
    dung, nghia, s1, s2, s3 = ANH_TU_VUNG[(n - 1) % len(ANH_TU_VUNG)]
    u = (n - 1) % 12 + 1
    mau = (n - 1) // len(ANH_TU_VUNG) % 3
    if mau == 0:
        hoi = "Choose the phrase closest in meaning to “%s”." % nghia
        ds, da = [dung, s1, s2, s3], 0
    elif mau == 1:
        hoi = "Choose the correct meaning of “%s”." % dung
        ds, da = [nghia, "một hoạt động không liên quan", "một việc bị cấm", "một cảm xúc tiêu cực"], 0
    else:
        hoi = "Which phrase best completes: “We should ______ to solve this problem.”"
        ds, da = [dung, s1, s2, s3], 0
    return _cau_moi(hoi, ds[da], [x for i, x in enumerate(ds) if i != da], "Cụm từ phù hợp với ngữ cảnh hoặc mang nghĩa tương ứng.",
                    1 if u <= 6 else 2, "u%d" % u, code, (code, n, mau))


ANH_SO_SANH = [
    ("city", "countryside", "crowded", "more crowded", "most crowded", "crowdeder"),
    ("car", "bicycle", "expensive", "more expensive", "most expensive", "expensiver"),
    ("movie", "book", "interesting", "more interesting", "most interesting", "interestinger"),
    ("weather", "yesterday", "bad", "worse", "baddest", "bader"),
    ("English", "Math", "difficult", "more difficult", "most difficult", "difficulter"),
    ("this bag", "that bag", "heavy", "heavier", "heaviest", "heavyer"),
    ("today", "tomorrow", "hot", "hotter", "hottest", "hotterer"),
    ("the road", "the river", "long", "longer", "longest", "longger"),
    ("this film", "the last one", "exciting", "more exciting", "most exciting", "excitinger"),
    ("my village", "the city", "quiet", "quieter", "quietest", "quieterer"),
]
ANH_BI_DONG = [
    ("trees", "are planted", "every year"), ("books", "are borrowed", "from the library"),
    ("English", "is spoken", "in many countries"), ("rice", "is grown", "in the countryside"),
    ("the bridge", "was built", "last year"), ("the room", "is cleaned", "every day"),
    ("letters", "are delivered", "every morning"), ("food", "is sold", "at the market"),
    ("the school", "was opened", "in 2010"), ("waste", "must be collected", "regularly"),
]
ANH_QUA_KHU = [
    ("visited", "our grandparents", "yesterday"), ("watched", "a documentary", "last night"),
    ("attended", "a workshop", "last week"), ("played", "football", "two days ago"),
    ("finished", "the project", "last month"), ("bought", "a new dictionary", "last Sunday"),
    ("joined", "the English club", "last year"), ("traveled", "to Hue", "last summer"),
    ("cooked", "dinner", "yesterday evening"), ("cleaned", "the classroom", "last Saturday"),
]
ANH_QUAN_HE = [
    ("book", "which", "I borrowed yesterday", "who"), ("girl", "who", "is standing by the door", "which"),
    ("man", "whose", "car is parked outside", "which"), ("place", "where", "we met last week", "who"),
    ("film", "which", "won the first prize", "where"), ("teacher", "who", "taught me English", "which"),
    ("house", "where", "my aunt lives", "who"), ("friend", "whose", "brother is a doctor", "where"),
    ("song", "which", "we listened to yesterday", "who"), ("village", "where", "the festival took place", "which"),
]
ANH_TUONG_THUAT = [
    ('He said, “I like this city.”', "He said that he liked that city.", "He said that he likes this city.", "He said that I liked that city."),
    ('Lan said, “I am studying English.”', "Lan said that she was studying English.", "Lan said that I am studying English.", "Lan said that she is study English."),
    ('Tom said, “I will visit my aunt tomorrow.”', "Tom said that he would visit his aunt the next day.", "Tom said that I will visit my aunt tomorrow.", "Tom said that he will visited his aunt tomorrow."),
    ('Mai said, “I have finished my homework.”', "Mai said that she had finished her homework.", "Mai said that I have finish my homework.", "Mai said that she has finished her homework."),
    ('They said, “We are watching a film.”', "They said that they were watching a film.", "They said that we is watching a film.", "They said that they watched a film yesterday."),
    ('Hoa said, “I can speak two languages.”', "Hoa said that she could speak two languages.", "Hoa said that I can speaks two languages.", "Hoa said that she can spoke two languages."),
    ('Nam said, “I went to Da Nang last week.”', "Nam said that he had gone to Da Nang the week before.", "Nam said that I go to Da Nang next week.", "Nam said that he has went to Da Nang last week."),
    ('She said, “Do you like music?”', "She asked me if I liked music.", "She asked me if I like music.", "She said me if did I like music."),
]
ANH_MODAL = [
    ("You ______ have told me earlier.", "should", ["must", "may", "will"], "Should have + V3 diễn tả điều lẽ ra nên làm."),
    ("You ______ wear a helmet when riding a motorbike.", "must", ["might", "would", "could"], "Must diễn tả sự bắt buộc."),
    ("You ______ stay up too late before an exam.", "shouldn't", ["must", "should", "will"], "Shouldn't diễn tả lời khuyên không nên làm."),
    ("She ______ be at home now; her light is on.", "might", ["mustn't", "would", "should"], "Might diễn tả khả năng có thể xảy ra."),
    ("We had better ______ an umbrella; it is raining.", "take", ["to take", "took", "taking"], "Had better + V không có to."),
    ("You ______ have finished the report yesterday.", "should", ["mustn't", "might", "would"], "Should have + V3 nói về trách nhiệm trong quá khứ."),
    ("He ______ speak English when he was five.", "could", ["must", "should", "may"], "Could diễn tả khả năng trong quá khứ."),
    ("You ______ touch the electric wire.", "mustn't", ["must", "should", "can"], "Mustn't diễn tả sự cấm đoán."),
    ("______ you help me carry this box?", "Could", ["Must", "Should", "Might"], "Could dùng để đề nghị lịch sự."),
    ("We ______ to book the tickets early.", "need", ["must", "should", "would"], "Need to + V diễn tả sự cần thiết."),
]
ANH_DK2 = [
    ("If I ______ a bird, I would fly around the world.", "were", "am", "will be", "had been", "Điều kiện loại 2 dùng quá khứ trong mệnh đề if."),
    ("If I had more time, I ______ a new language.", "would learn", "will learn", "learned", "had learned", "Điều kiện loại 2 dùng would + V."),
    ("If she lived closer, she ______ to school by bike.", "would go", "will go", "went", "had gone", "Mệnh đề chính dùng would + V."),
    ("If we ______ a car, we would travel more.", "had", "have", "will have", "having", "Mệnh đề if dùng quá khứ đơn."),
    ("If I ______ you, I would accept the offer.", "were", "am", "will be", "have been", "Were có thể dùng với mọi chủ ngữ trong điều kiện loại 2."),
    ("If he were taller, he ______ basketball better.", "could play", "will play", "plays", "had played", "Could diễn tả khả năng trong giả định."),
    ("If they had more money, they ______ a bigger house.", "would buy", "will buy", "bought", "had bought", "Would buy phù hợp với giả định hiện tại."),
    ("If I knew the answer, I ______ you.", "would tell", "will tell", "told", "had told", "Mệnh đề chính của điều kiện loại 2 dùng would."),
]
ANH_DK3 = [
    ("If I had studied harder, I ______ the exam.", "would have passed", "will pass", "would pass", "had passed", "Điều kiện loại 3: If + had V3, would have + V3."),
    ("If we had left earlier, we ______ the train.", "would have caught", "will catch", "would catch", "had caught", "Had left là quá khứ hoàn thành."),
    ("If she had listened carefully, she ______ the mistake.", "would have avoided", "will avoid", "would avoid", "had avoided", "Would have avoided phù hợp với hậu quả quá khứ."),
    ("If it had not rained, we ______ the picnic.", "would have had", "will have", "would have", "had", "Had not rained và would have had tạo cặp điều kiện loại 3."),
    ("If I had known the truth, I ______ differently.", "would have acted", "will act", "would act", "had acted", "Would have acted diễn tả hành động quá khứ giả định."),
    ("If they had prepared well, they ______ the competition.", "would have won", "will win", "would win", "had won", "Câu điều kiện loại 3 nói về quá khứ."),
    ("If he had asked for help, he ______ the problem.", "would have solved", "will solve", "would solve", "had solved", "Had asked tương ứng would have solved."),
    ("If we had saved more money, we ______ the trip.", "could have taken", "will take", "could take", "had taken", "Could have taken diễn tả khả năng quá khứ không xảy ra."),
]
ANH_VIET_LAI = [
    ("She is interested in reading books.", "She enjoys reading books.", "She dislikes reading books.", "She is bored with books.", "She never reads books."),
    ("They started learning English four years ago.", "They have learned English for four years.", "They learned English four years later.", "They will learn English in four years.", "They stopped learning English four years ago."),
    ("I don't have enough money to buy that laptop.", "I am not rich enough to buy that laptop.", "I have enough money to buy that laptop.", "I cannot afford to sell that laptop.", "I bought that laptop without money."),
    ("Although it was raining, they went out.", "In spite of the rain, they went out.", "Because it rained, they stayed at home.", "It rained, so they went out.", "They went out before the rain."),
    ("The boy is very smart. He solved the puzzle quickly.", "The boy who is very smart solved the puzzle quickly.", "The boy is lazy, so he did not solve the puzzle.", "The puzzle was solved by a lazy boy.", "The smart boy could not solve the puzzle."),
    ("She is too young to drive a car.", "She is not old enough to drive a car.", "She is old enough to drive a car.", "She can drive a car because she is young.", "She drove a car when she was young."),
    ("It took me two hours to finish the project.", "I spent two hours finishing the project.", "I finished the project in two hours later.", "The project took me two hours to finish yesterday.", "I did not spend any time on the project."),
    ("We haven't met each other since 2020.", "The last time we met was in 2020.", "We met each other in 2020.", "We will meet each other in 2020.", "We stopped meeting each other before 2020."),
]


def _tao_anh(code, n, stt):
    if code == "phat_am":
        return _tao_anh_phat_am(code, n, stt)
    if code == "tu_vung":
        return _tao_anh_tu_vung(code, n, stt)
    if code == "to_inf":
        u, ten, noi_dung = 1, "Lan", ["library", "museum", "bookstore", "station"][n % 4]
        return _cau_moi("Choose the correct sentence.", "Could you tell me where to find the %s?" % noi_dung,
                        ["Could you tell me where finding the %s?" % noi_dung, "Could you tell me where can I find the %s?" % noi_dung,
                         "Could you tell me where found the %s?" % noi_dung],
                        "Sau từ hỏi where, dùng động từ nguyên mẫu có to: where to + V.", 1, "u1", code, (code, n))
    if code == "so_sanh":
        a, b, adj, dung, s1, s2 = ANH_SO_SANH[(n - 1) % len(ANH_SO_SANH)]
        return _cau_moi("Complete: “%s is ______ than %s.”" % (a, b), dung, [s1, s2, "the " + adj],
                        "Dạng so sánh hơn phù hợp với tính từ là “%s”." % dung, 1, "u2", code, (code, n))
    if code == "ht_hoan_thanh":
        years, u = n % 12 + 1, 5
        return _cau_moi("Choose the correct answer: “She ______ English for %d years.”" % years, "has studied",
                        ["studied", "is studying", "studies"], "Khoảng thời gian kéo dài đến hiện tại đi với for + hiện tại hoàn thành.", 1, "u%d" % u, code, (code, n))
    if code == "dk1":
        action = ["study harder", "leave early", "take a map", "wear a helmet"][n % 4]
        return _cau_moi("Complete: “If you ______, you will get better results.”", action, [action + "ed", "will " + action, "had " + action],
                        "Câu điều kiện loại 1: If + S + hiện tại đơn, S + will + V.", 1, "u3", code, (code, n))
    if code == "bi_dong":
        vat, dung, tinh = ANH_BI_DONG[(n - 1) % len(ANH_BI_DONG)]
        u = [7, 9][n % 2]
        return _cau_moi("Complete: “%s ______ %s.”" % (vat.title(), tinh), dung, ["plant", "were plant", "have plant"],
                        "Chủ ngữ “%s” phù hợp với dạng bị động: %s." % (vat, dung), 2, "u%d" % u, code, (code, n))
    if code == "qua_khu":
        dong, doi, time = ANH_QUA_KHU[(n - 1) % len(ANH_QUA_KHU)]
        u = [4, 6][n % 2]
        return _cau_moi("Complete: “We ______ %s %s.”" % (doi, time), dong, [dong[:-1] if dong.endswith("ed") else dong, "have " + dong, "are " + dong],
                        "“%s” là dấu hiệu thời gian quá khứ nên dùng %s." % (time, dong), 1, "u%d" % u, code, (code, n))
    if code == "menh_de_qh":
        vat, dung, tinh, s1 = ANH_QUAN_HE[(n - 1) % len(ANH_QUAN_HE)]
        return _cau_moi("Choose the correct relative pronoun: “The %s ______ %s is interesting.”" % (vat, tinh), dung,
                        [x for x in ("who", "which", "where", "whose", "that") if x != dung][:3],
                        "Đại từ quan hệ phải phù hợp với danh từ “%s” và chức năng trong mệnh đề." % vat, 2, "u7", code, (code, n))
    if code == "tuong_thuat":
        direct, dung, s1, s2 = ANH_TUONG_THUAT[(n - 1) % len(ANH_TUONG_THUAT)]
        return _cau_moi("Choose the correct reported sentence for: %s" % direct, dung, [s1, s2, "He said that nothing changed."],
                        "Khi tường thuật, cần lùi thì và điều chỉnh đại từ, thời gian theo ngữ cảnh.", 2, "u8", code, (code, n))
    if code == "dong_tu_khuyet":
        hoi, dung, sai, giai = ANH_MODAL[(n - 1) % len(ANH_MODAL)]
        return _cau_moi("Complete: “%s”" % hoi, dung, sai, giai, 2, "u11", code, (code, n))
    if code == "dk2":
        hoi, dung, s1, s2, s3, giai = ANH_DK2[(n - 1) % len(ANH_DK2)]
        return _cau_moi("Complete: “%s”" % hoi, dung, [s1, s2, s3], giai, 2, "u10", code, (code, n))
    if code == "dk3":
        hoi, dung, s1, s2, s3, giai = ANH_DK3[(n - 1) % len(ANH_DK3)]
        return _cau_moi("Complete: “%s”" % hoi, dung, [s1, s2, s3], giai, 2, "u12", code, (code, n))
    if code == "ngon_ngu":
        u = 1
        return _cau_moi("Choose the word that is a verb.", "improve", ["improvement", "effective", "effectively"],
                        "Improve là động từ; improvement là danh từ, effective là tính từ, effectively là trạng từ.", 1, "u1", code, (code, n))
    if code == "doc_hieu":
        u = n % 9 + 4
        passages = [
            ("Regular exercise helps students stay healthy and reduce stress.", "Tập thể dục tốt cho sức khỏe", "Tập thể dục gây stress", "Học sinh không cần nghỉ ngơi", "Thể thao làm mất thời gian"),
            ("Recycling reduces waste and protects natural resources.", "Tái chế giúp giảm rác", "Tái chế tạo thêm rác", "Tài nguyên thiên nhiên vô hạn", "Không nên tái chế"),
            ("A balanced breakfast can improve concentration in class.", "Bữa sáng cân bằng giúp tập trung", "Bữa sáng làm mất tập trung", "Không nên ăn sáng", "Ăn sáng gây ốm"),
        ]
        p, dung, s1, s2, s3 = passages[n % len(passages)]
        return _cau_moi("Read and choose the main idea: “%s”" % p, dung, [s1, s2, s3], "Ý chính được nêu trực tiếp trong câu.", 1 if u <= 6 else 2, "u%d" % u, code, (code, n))
    goc, dung, s1, s2, s3 = ANH_VIET_LAI[(n - 1) % len(ANH_VIET_LAI)]
    return _cau_moi("Rewrite without changing the meaning: “%s”" % goc, dung, [s1, s2, s3],
                    "Câu viết lại cần giữ nguyên nghĩa và dùng đúng cấu trúc ngữ pháp.", 2, "u12", code, (code, n))


def _gan_meta_co_san(ngan_hang):
    for ma, mon in ngan_hang.items():
        bang = {"toan": DANG_TOAN, "van": DANG_VAN, "anh": DANG_ANH}[ma]
        for c in mon["cau"]:
            h = c["hoi"].lower()
            code = None
            if ma == "toan":
                rules = [
                    ("he_pt", ("hệ phương trình", "nghiệm của hệ")), ("pt_bac_nhat", ("bậc nhất một ẩn",)),
                    ("pt_tich", ("phương trình tích", "(x −", "(x +")), ("pt_mau", ("mẫu",)),
                    ("bat_dang", ("bất đẳng thức", "bất phương trình")), ("rut_gon", ("rút gọn", "biểu thức liên hợp")),
                    ("trong_can", ("trục căn",)), ("can", ("căn", "√")), ("ham_bac_nhat", ("hàm số bậc nhất", "đường thẳng", "hệ số góc")),
                    ("tam_giac", ("tam giác", "pi-ta-go")), ("ti_so", ("sin", "cos", "tan", "cot")),
                    ("duong_tron", ("đường tròn", "tiếp tuyến", "cung tròn")), ("ham_bac_hai", ("parabol", "y = ax²")),
                    ("trung_phuong", ("trùng phương",)), ("thong_ke", ("tần số", "bảng số liệu", "biểu đồ")),
                    ("xac_suat", ("xác suất",)), ("tu_giac", ("tứ giác",)), ("hinh_hoc", ("hình trụ", "hình nón", "hình cầu")),
                    ("viet", ("vi-ét", "viète",)), ("pt_bac_hai", ("phương trình bậc hai", "x²", "nghiệm kép")),
                ]
                for k, tu in rules:
                    if any(x in h for x in tu):
                        code = k
                        break
            elif ma == "van":
                rules = [("the_gioi_ki_ao", ("kì ảo", "truyền kì")), ("nung_cung_bac", ("cung bậc",)),
                         ("hon_nuoc", ("hồn nước", "mẹ cha")), ("kham_pha_ve_dep", ("vẻ đẹp văn chương",)),
                         ("doi_dien_noi_dau", ("nỗi đau",)), ("chuyen_the", ("chuyển thể",)),
                         ("hanh_trinh_su_that", ("khám phá sự thật",)), ("tieng_noi_luong_tri", ("lương tri",)),
                         ("nghi_luan", ("nghị luận", "dàn ý", "luận điểm")), ("chan_troi", ("chân trời",)),
                         ("di_tich", ("di tích", "danh thắng")), ("noi_nghe", ("nói và nghe", "thuyết trình")),
                         ("ngon_ngu", ("biện pháp tu từ", "ẩn dụ", "so sánh", "nhân hóa", "từ tượng")),
                         ("doc_hieu_tho", ("thơ", "vần", "nhịp")), ("doc_hieu", ("đọc hiểu", "ý chính", "đoạn văn")),
                         ("tu_tuong", ("đạo lí", "nhân sinh", "trách nhiệm")), ("dan_chung", ("dân gian", "ca dao", "tục ngữ")),
                         ("ky_nang_viet", ("viết", "câu văn", "đoạn văn"))]
                for k, tu in rules:
                    if any(x in h for x in tu):
                        code = k
                        break
            else:
                rules = [
                    ("phat_am", ("pronounced", "pronunciation", "underlined", "stress")),
                    ("doc_hieu", ("reading passage", "multiple-choice passage", "cloze test", "multiple-choice question", "main idea", "distractors", "reading text", "reading exercise", "according to the passage", "extreme words", "grammar exercise")),
                    ("viet_cau", ("closest meaning", "which sentence", "means:", "correctly combines", "keep the meaning")),
                    ("ht_hoan_thanh", ("present perfect", "hiện tại hoàn thành", "have ever", "hasn't", "haven't", "since ", "for five years", "has lived", "has improved", "first time", "by the time")),
                    ("menh_de_qh", ("relative", "the book ______", "girl ______", "man ______", "place ______", "who live", "my father, ______", "da nang, ______", "which i", "correctly combines")),
                    ("tuong_thuat", ("reported", "asked me where", "tom said", "he asked me", "told me", "said he")),
                    ("dk1", ("if you", "if we", "if it", "unless")),
                    ("dk2", ("if i ______ a bird", "if he studied", "i wish", "she wishes")),
                    ("bi_dong", ("english ______ widely", "library ______", "match ______", "cake ______", "project was", "report ______", "waste must", "will build a new bridge", "must ______ properly")),
                    ("qua_khu", ("when i arrived", "while we", "while my mother", "last year", "last night", "two weeks ago", "was watering", "used ______ in", "got to the cinema")),
                    ("to_inf", ("told us", "interested in", "suggest ______", "how about", "it takes", "too young", "old enough", "looking forward", "had better", "i'd rather", "to ______ a picnic")),
                    ("so_sanh", (" than ", "the ______.", "more you", "harder we")),
                    ("dong_tu_khuyet", ("you ______ wear", "you ______ stay", "had better", "i'd rather", "don't need", "shouldn't")),
                    ("tu_vung", ("meaning", "closest", "opposite", "synonym", "collocation", "local artisans", "air ______", "lifestyle", "plastic bags", "recycling", "artifacts", "cultural ______", "communication", "tourist", "vocabulary", "would you like", "thank you very much", "let's go", "how far", "how often", "why don't we", "what do you do", "can you show me", "i've just passed", "i'm afraid", "do you mind", "what do you think", "sorry i'm late", "electricity", "renewable source", "energy", "library", "festival", "solar", "healthy", "diet", "nature", "community", "travel", "work", "money", "test", "habit")),
                    ("ngon_ngu", ("part of speech", "từ loại", "tense", "grammar", "verb form", "word formation", "prefix", "suffix")),
                ]
                for k, tu in rules:
                    if any(x in h for x in tu):
                        code = k
                        break
            if code is None:
                code = "ky_nang_viet" if ma == "van" else ("ngon_ngu" if ma == "anh" else "can")
            ten, hk, don, _ = bang[code]
            if ma == "anh":
                m = re.search(r"unit\s*(\d+)", h)
                if m:
                    don = "u%d" % int(m.group(1))
                elif "local community" in h or "volunteer" in h:
                    don = "u1"
                elif "city" in h or "transport" in h:
                    don = "u2"
                elif "health" in h or "healthy" in h:
                    don = "u3"
                elif "childhood" in h or "past" in h:
                    don = "u4"
                elif "experience" in h:
                    don = "u5"
                elif "lifestyle" in h:
                    don = "u6"
                elif "wonder" in h:
                    don = "u7"
                elif "touris" in h:
                    don = "u8"
                elif "warming" in h or "environment" in h:
                    don = "u9"
                elif "space" in h:
                    don = "u10"
                elif "society" in h:
                    don = "u11"
                elif "career" in h or "job" in h:
                    don = "u12"
                elif not don.startswith("u"):
                    don = "u1" if hk != 2 else "u7"
                u_noi = int(don[1:]) if don.startswith("u") and don[1:].isdigit() else 1
                hk = 1 if u_noi <= 6 else 2
            c["hk"], c["don_vi"], c["dang"] = hk, don, code


def nang_cap_ngan_hang(g):
    _gan_meta_co_san(g["CAU_HOI"])
    for ma, bang, ham in (("toan", DANG_TOAN, _tao_toan), ("van", DANG_VAN, _tao_van), ("anh", DANG_ANH, _tao_anh)):
        mon = g["CAU_HOI"][ma]
        for code, (_, _, _, muc_tieu) in bang.items():
            _tao_du_cau(mon, code, muc_tieu, ham)
        if len(mon["cau"]) != 1000:
            raise RuntimeError("Ngân hàng %s có %d câu, cần đúng 1.000" % (ma, len(mon["cau"])))

    def them_tu(ma, ds):
        bang = {"toan": DANG_TOAN, "van": DANG_VAN, "anh": DANG_ANH}[ma]
        for x in ds:
            ten = x["ten"]
            code = None
            if ma == "toan":
                rules = [("Ch.X", "hinh_hoc"), ("Ch.IX", "tu_giac"), ("Ch.VIII", "xac_suat"),
                         ("Ch.VII", "thong_ke"), ("Ch.VI.3", "viet"), ("Ch.VI.2", "pt_bac_hai"),
                         ("Ch.VI.1", "ham_bac_hai"), ("Ch.V.2", "duong_tron"), ("Ch.V.1", "duong_tron"),
                         ("Ch.V", "duong_tron"), ("Ch.IV.2", "ti_so"), ("Ch.IV.1", "tam_giac"),
                         ("Ch.IV", "tam_giac"), ("Ch.III", "can"), ("Ch.II.2", "bat_dang"),
                         ("Ch.II.1", "pt_tich"), ("Ch.II", "pt_bac_nhat"), ("Ch.I.3", "he_pt"),
                         ("Ch.I.2", "he_pt"), ("Ch.I.1", "he_pt"), ("Ch.I", "he_pt")]
                for dau, k in rules:
                    if dau in ten:
                        code = k
                        break
            elif ma == "van":
                rules = [("Bài 10", "di_tich"), ("Bài 9", "chan_troi"), ("Bài 8", "tieng_noi_luong_tri"),
                         ("Bài 7", "hanh_trinh_su_that"), ("Bài 6", "chuyen_the"), ("Bài 5", "doi_dien_noi_dau"),
                         ("Bài 4", "kham_pha_ve_dep"), ("Bài 3", "hon_nuoc"), ("Bài 2", "nung_cung_bac"),
                         ("Bài 1", "the_gioi_ki_ao"), ("Đọc hiểu thơ", "doc_hieu_tho"),
                         ("nghị luận xã hội", "nghi_luan"), ("Nói và nghe", "noi_nghe")]
                for dau, k in rules:
                    if dau in ten:
                        code = k
                        break
            else:
                m = re.search(r"Unit\s*(\d+)", ten)
                don = "u%d" % int(m.group(1)) if m else None
                code = {1: "to_inf", 2: "so_sanh", 3: "dk1", 4: "qua_khu", 5: "ht_hoan_thanh", 6: "qua_khu",
                        7: "bi_dong", 8: "menh_de_qh", 9: "bi_dong", 10: "dk2", 11: "dong_tu_khuyet", 12: "dk3"}.get(int(m.group(1)) if m else 0)
                if don:
                    x["don_vi"] = don
                    x["hk"] = 1 if int(m.group(1)) <= 6 else 2
            if code in bang:
                x["ma_dang"] = code
                x["ten_dang"] = bang[code][0]
                x["so_cau_dang"] = sum(c.get("dang") == code for c in g["CAU_HOI"][ma]["cau"])
                x["ten_don_vi"] = _ten_don_vi(ma, x.get("don_vi", bang[code][2]))
                x["hk"] = bang[code][1] if ma != "anh" else x.get("hk", bang[code][1])
                x["don_vi"] = x.get("don_vi", bang[code][2])

    for ma, ds in LY_THUYET_NANG_CAP.items():
        them_tu(ma, ds)
    return {ma: len(mon["cau"]) for ma, mon in g["CAU_HOI"].items()}


def nang_cap_vao(g):
    so_cau_moi = nang_cap_ngan_hang(g)
    g["LY_THUYET"] = LY_THUYET_NANG_CAP
    lop = g["XuLy"]
    get_goc, post_goc = lop.do_GET, lop.do_POST

    def do_GET(self):
        p = urlparse(self.path).path
        if p == "/api/tu-luan":
            return _tra_nc(self, TU_LUAN)
        return get_goc(self)

    def do_POST(self):
        p = urlparse(self.path).path
        if p != "/api/dich":
            return post_goc(self)
        try:
            do_dai = int(self.headers.get("Content-Length", 0))
        except ValueError:
            do_dai = 0
        if do_dai > 20000:
            return _tra_nc(self, {"loi": "Nội dung cần dịch quá dài."}, 413)
        try:
            du_lieu = json.loads(self.rfile.read(do_dai).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return _tra_nc(self, {"loi": "Dữ liệu không hợp lệ."}, 400)
        if not isinstance(du_lieu, dict):
            return _tra_nc(self, {"loi": "Dữ liệu không hợp lệ."}, 400)
        van_ban = du_lieu.get("van_ban", "")
        nguon = du_lieu.get("nguon", "auto")
        dich = du_lieu.get("dich", "vi")
        if not all(isinstance(x, str) for x in (van_ban, nguon, dich)):
            return _tra_nc(self, {"loi": "Dữ liệu không hợp lệ."}, 400)
        van_ban, nguon, dich = van_ban.strip(), nguon.strip(), dich.strip()
        if not van_ban:
            return _tra_nc(self, {"loi": "Bạn chưa nhập nội dung cần dịch."}, 400)
        if len(van_ban) > 5000:
            return _tra_nc(self, {"loi": "Chỉ hỗ trợ dịch tối đa 5.000 ký tự mỗi lần."}, 400)
        if nguon not in {"auto", "vi", "en", "fr", "ja", "ko", "zh-CN"}:
            return _tra_nc(self, {"loi": "Ngôn ngữ nguồn không được hỗ trợ."}, 400)
        if dich not in {"vi", "en", "fr", "ja", "ko", "zh-CN"}:
            return _tra_nc(self, {"loi": "Ngôn ngữ đích không được hỗ trợ."}, 400)
        try:
            ket_qua = dich_google(van_ban, nguon, dich)
        except Exception:
            return _tra_nc(self, {"loi": "Chưa thể kết nối dịch vụ. Hãy kiểm tra Internet và thử lại."}, 502)
        return _tra_nc(self, {"ket_qua": ket_qua})

    lop.do_GET, lop.do_POST = do_GET, do_POST
    h = g["HTML"]
    cu = '<div class="nd">${x.noi_dung}${x.ma_dang?'
    moi = ('<div class="nd">${x.noi_dung}'
           '${x.video?`<details class="videoLT"><summary>Video minh họa</summary>'
           '<iframe src="${x.video}" title="Video minh họa" loading="lazy" allowfullscreen '
           'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"></iframe></details>`:""}'
           '${x.ma_dang?')
    h = h.replace(cu, moi)
    h = h.replace("</head>", "<style>\n" + CSS_NANG_CAP + "\n</style>\n</head>", 1)
    h = h.replace("</body>", "<script>\n" + JS_NANG_CAP + "\n</script>\n</body>", 1)
    g["HTML"] = h
    print("  Nâng cấp: %d câu Toán, %d câu Văn, %d câu Anh; luyện theo bài/dạng, video, tự luận và dịch" %
          (so_cau_moi["toan"], so_cau_moi["van"], so_cau_moi["anh"]))

# ==============================================================
# LỚP HỌC: giáo viên, bài tập, nhận xét và học nhóm
# ==============================================================
import queue

_khoa_lop = threading.RLock()
_LOP = None
_HOAT_DONG = {}
_NHOM_KHOA = threading.RLock()
_NHOM_NGUOI = {}
_NHOM_HANG = {}
_NHOM_CHAT_MOI = {}
_NHOM_DA_ROI = {}


def _nap_lop():
    global _LOP
    if _LOP is None:
        try:
            with open(FILE_LOP_HOC, encoding="utf-8") as f:
                _LOP = json.load(f)
        except (OSError, ValueError):
            _LOP = {}
        if not isinstance(_LOP, dict):
            _LOP = {}
        for khoa in ("bai_tap", "bai_lam", "nhan_xet", "hoat_dong", "phong", "tin_nhan"):
            _LOP.setdefault(khoa, {})
    return _LOP


def _luu_lop():
    tam = FILE_LOP_HOC + ".tmp"
    with open(tam, "w", encoding="utf-8") as f:
        json.dump(_LOP, f, ensure_ascii=False)
    os.replace(tam, FILE_LOP_HOC)


def _chuoi(gia_tri, toi_da):
    return re.sub(r"\s+", " ", str(gia_tri or "")).strip()[:toi_da]


def _uid_hop_le(uid):
    return isinstance(uid, str) and bool(re.fullmatch(r"[0-9a-f]{12}", uid))


def _la_giao_vien(nguoi):
    return bool(nguoi) and vai_tro(nguoi) in ("giao_vien", "quan_tri")


def _la_quan_tri(nguoi):
    return bool(nguoi) and vai_tro(nguoi) == "quan_tri"


def _gio_vn(ts=None):
    return time.strftime("%d/%m/%Y %H:%M", time.localtime(ts or time.time()))


def _diem_so(gia_tri):
    try:
        n = float(gia_tri)
    except (TypeError, ValueError):
        return None
    return round(max(0, min(10, n)), 1) if 0 <= n <= 10 else None


def _tom_tat_hoc_sinh(nguoi):
    du = nguoi.get("du_lieu") or {}
    ls = du.get("ls10") if isinstance(du.get("ls10"), list) else []
    diem = [_diem_so(x.get("diem")) for x in ls if isinstance(x, dict)]
    diem = [x for x in diem if x is not None]
    da = {}
    for ma in ("toan", "van", "anh"):
        ds = du.get("da_" + ma)
        da[ma] = len(ds) if isinstance(ds, list) else 0
    return {"id": nguoi["id"], "ten": nguoi["ten"], "ten_dn": nguoi.get("ten_dn", ""),
            "anh": (nguoi.get("google") or {}).get("anh", ""), "vai_tro": vai_tro(nguoi),
            "so_bai": len(ls), "diem_tb": round(sum(diem) / len(diem), 1) if diem else None,
            "diem_cao": max(diem) if diem else None, "da": da,
            "so_noi": du.get("soNoi", 0) if isinstance(du.get("soNoi"), (int, float)) else 0,
            "luu_luc": nguoi.get("luu_luc", 0), "tao_luc": nguoi.get("tao_luc", 0)}


def _danh_sach_hoc_sinh():
    with _khoa_db:
        db = _nap_db()
        return sorted((_tom_tat_hoc_sinh(u) for u in db["users"].values()
                       if vai_tro(u) == "hoc_sinh"), key=lambda x: x["ten"].lower())


def _nguoi_theo_id(uid):
    if not _uid_hop_le(uid):
        return None
    with _khoa_db:
        return _nap_db()["users"].get(uid)


def _bai_tap_duoc_giao(bai_tap, uid):
    return "*" in bai_tap.get("nguoi_nhan", []) or uid in bai_tap.get("nguoi_nhan", [])


def _khoa_bai_lam(bai_tap_id, uid):
    return bai_tap_id + "|" + uid


def _bai_tap_tom_tat(bai_tap, nguoi, g):
    lop = _nap_lop()
    bl = lop["bai_lam"].get(_khoa_bai_lam(bai_tap["id"], nguoi["id"])) if nguoi else None
    nguoi_nhan = bai_tap.get("nguoi_nhan", [])
    so_giao = sum(1 for hs in _danh_sach_hoc_sinh() if "*" in nguoi_nhan or hs["id"] in nguoi_nhan)
    so_nop = sum(1 for k in lop["bai_lam"] if k.startswith(bai_tap["id"] + "|"))
    diem = []
    for k, v in lop["bai_lam"].items():
        if k.startswith(bai_tap["id"] + "|"):
            d = _diem_so(v.get("diem"))
            if d is not None:
                diem.append(d)
    ket_qua = {"id": bai_tap["id"], "tieu_de": bai_tap["tieu_de"], "mon": bai_tap["mon"],
               "loai": bai_tap["loai"], "han_nop": bai_tap.get("han_nop", ""),
               "tao_luc": bai_tap.get("tao_luc", 0), "dong": bai_tap.get("dong", False),
               "so_giao": so_giao, "so_nop": so_nop,
               "diem_tb": round(sum(diem) / len(diem), 1) if diem else None,
               "bai_lam_cua_toi": _tom_tat_bai_lam(bl) if bl else None}
    return ket_qua


def _tom_tat_bai_lam(bl):
    if not bl:
        return None
    return {"id": bl["id"], "nop_luc": bl.get("nop_luc", 0), "diem": bl.get("diem"),
            "dung": bl.get("dung"), "tong": bl.get("tong"), "muon": bl.get("muon", False),
            "tinh_trang": bl.get("tinh_trang", "da_cham"), "lan_nop": bl.get("lan_nop", 1),
            "co_nhan_xet": bool(bl.get("nhan_xet"))}


def _cau_bai_tap_an_toan(bai_tap, g):
    if bai_tap["loai"] == "trac_nghiem":
        mon = g["CAU_HOI"][bai_tap["mon"]]
        bang = {"toan": DANG_TOAN, "van": DANG_VAN, "anh": DANG_ANH}[bai_tap["mon"]]
        return [{"id": idx, "hoi": c["hoi"], "lua_chon": c["lua_chon"], "hk": c["hk"],
                 "ten_dang": bang[c["dang"]][0], "ten_don_vi": _ten_don_vi(bai_tap["mon"], c["don_vi"])}
                for idx in bai_tap["cau_ids"] for c in [mon["cau"][idx]]]
    if bai_tap["loai"] == "de_thi":
        de = g["DE_THI"][bai_tap["de_id"]]
        return [{"id": i, "hoi": c["hoi"], "lua_chon": c["lua_chon"], "hk": c.get("hk", 0)}
                for i, c in enumerate(de["cau"])]
    return []


def _tinh_bai_lam(bai_tap, tra_loi, g):
    tra_loi = tra_loi if isinstance(tra_loi, list) else []
    dung, tong, chi_tiet = 0, 0, []
    if bai_tap["loai"] == "trac_nghiem":
        ds = g["CAU_HOI"][bai_tap["mon"]]["cau"]
        for i, idx in enumerate(bai_tap["cau_ids"]):
            try:
                chon = int(tra_loi[i]) if i < len(tra_loi) else -1
            except (TypeError, ValueError):
                chon = -1
            c = ds[idx]
            tong += 1
            dung += int(chon == c["dap_an"])
            chi_tiet.append({"hoi": c["hoi"], "lua_chon": c["lua_chon"], "chon": chon,
                             "dap_an": c["dap_an"], "giai": c["giai"], "hk": c["hk"]})
    elif bai_tap["loai"] == "de_thi":
        ds = g["DE_THI"][bai_tap["de_id"]]["cau"]
        for i, c in enumerate(ds):
            try:
                chon = int(tra_loi[i]) if i < len(tra_loi) else -1
            except (TypeError, ValueError):
                chon = -1
            tong += 1
            dung += int(chon == c["dap_an"])
            chi_tiet.append({"hoi": c["hoi"], "lua_chon": c["lua_chon"], "chon": chon,
                             "dap_an": c["dap_an"], "giai": c.get("giai", ""), "hk": c.get("hk", 0)})
    return dung, tong, round(dung / tong * 10, 1) if tong else 0, chi_tiet


def _chi_tiet_bai_lam(bai_tap, bl, g):
    if not bl:
        return []
    if bai_tap["loai"] == "tu_luan":
        return []
    return _tinh_bai_lam(bai_tap, bl.get("tra_loi", []), g)[3]


def _them_hoat_dong(uid, mon, diem, loai, thong_tin=""):
    diem = _diem_so(diem)
    if diem is None:
        return
    with _khoa_lop:
        lop = _nap_lop()
        ds = lop["hoat_dong"].setdefault(uid, [])
        ds.insert(0, {"mon": mon, "diem": diem, "loai": loai,
                      "thong_tin": _chuoi(thong_tin, 160), "luc": int(time.time())})
        del ds[100:]
        _luu_lop()


def _youtube_id(gia_tri):
    s = _chuoi(gia_tri, 300)
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", s):
        return s
    try:
        u = urlparse(s if "://" in s else "https://" + s)
    except ValueError:
        return ""
    host = (u.hostname or "").lower()
    if host not in ("youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be", "www.youtu.be", "youtube-nocookie.com"):
        return ""
    if host.endswith("youtu.be"):
        ma = u.path.strip("/").split("/")[0]
    else:
        ma = parse_qs(u.query).get("v", [""])[0]
        if not ma:
            parts = u.path.strip("/").split("/")
            if len(parts) >= 2 and parts[0] in ("embed", "shorts", "live"):
                ma = parts[1]
    return ma if re.fullmatch(r"[A-Za-z0-9_-]{11}", ma) else ""


def _ice_servers():
    servers = [
        {"urls": ["stun:stun.l.google.com:19302", "stun:stun1.l.google.com:19302"]},
        {"urls": "stun:stun.cloudflare.com:3478"},
    ]
    turn_urls = [u.strip() for u in os.environ.get("ONTHI10_TURN_URLS", "").split(",") if u.strip()]
    username = os.environ.get("ONTHI10_TURN_USERNAME", "").strip()
    credential = os.environ.get("ONTHI10_TURN_CREDENTIAL", "").strip()
    secret = os.environ.get("ONTHI10_TURN_STATIC_SECRET", "").strip()
    if turn_urls and secret and not credential:
        username = f"{int(time.time()) + 3600}:{secrets.token_hex(8)}"
        credential = base64.b64encode(hmac.new(secret.encode(), username.encode(), hashlib.sha1).digest()).decode()
    if turn_urls and username and credential:
        servers.append({"urls": turn_urls, "username": username, "credential": credential})
    return servers


def _thanh_vien_truc_tiep(phong_id):
    now = time.time()
    with _NHOM_KHOA:
        da_roi = _NHOM_DA_ROI.get(phong_id, set())
        return [{"uid": uid, "luc": ts} for uid, ts in _NHOM_NGUOI.get(phong_id, {}).items()
                if uid not in da_roi and now - ts < 45]


def _phat_su_kien(phong_id, ten, du_lieu, to_uid=None):
    with _NHOM_KHOA:
        ds = list(_NHOM_HANG.get(phong_id, {}).items())
    for _, (hang, uid) in ds:
        if to_uid and uid != to_uid:
            continue
        try:
            hang.put_nowait({"ten": ten, "du_lieu": du_lieu})
        except queue.Full:
            pass


def _cong_khai_tin_nhan(tin):
    return {"id": tin["id"], "noi_dung": tin["noi_dung"], "luc": tin["luc"], "tac_gia": tin["tac_gia"]}


def _tao_bai_tap(nguoi, du_lieu, g):
    loai = du_lieu.get("loai")
    if loai not in ("trac_nghiem", "de_thi", "tu_luan"):
        return None, "Loại bài tập không hợp lệ."
    tieu_de = _chuoi(du_lieu.get("tieu_de"), 120)
    if not tieu_de:
        return None, "Bạn cần nhập tiêu đề bài tập."
    mon = du_lieu.get("mon")
    if mon not in ("toan", "van", "anh"):
        return None, "Môn học không hợp lệ."
    han = du_lieu.get("han_nop", "")
    if han:
        try:
            datetime_han = time.mktime(time.strptime(str(han)[:16], "%Y-%m-%dT%H:%M"))
        except ValueError:
            return None, "Hạn nộp không hợp lệ."
        han = time.strftime("%Y-%m-%dT%H:%M", time.localtime(datetime_han))
    bt = {"id": secrets.token_hex(6), "tieu_de": tieu_de, "mon": mon, "loai": loai,
          "noi_dung": _chuoi(du_lieu.get("noi_dung"), 3000),
          "yeu_cau": _chuoi(du_lieu.get("yeu_cau"), 1000), "han_nop": han,
          "tao_boi": nguoi["id"], "tao_luc": int(time.time()), "dong": False}
    if loai == "trac_nghiem":
        try:
            hk = int(du_lieu.get("hk", 0))
            so_cau = int(du_lieu.get("so_cau", 10))
        except (TypeError, ValueError):
            return None, "Số câu hoặc học kì không hợp lệ."
        dang = _chuoi(du_lieu.get("dang"), 40)
        don = _chuoi(du_lieu.get("don_vi"), 40)
        bang = {"toan": DANG_TOAN, "van": DANG_VAN, "anh": DANG_ANH}[mon]
        if hk not in (0, 1, 2) or not 5 <= so_cau <= 30 or (dang and dang not in bang):
            return None, "Bộ lọc bài tập không hợp lệ."
        pool = [i for i, c in enumerate(g["CAU_HOI"][mon]["cau"])
                if (not hk or c["hk"] == hk) and (not dang or c["dang"] == dang)
                and (not don or c["don_vi"] == don)]
        if len(pool) < 5:
            return None, "Bộ lọc này có quá ít câu, hãy chọn phạm vi rộng hơn."
        bt.update({"hk": hk, "dang": dang, "don_vi": don,
                   "cau_ids": random.sample(pool, min(so_cau, len(pool)))})
    elif loai == "de_thi":
        de_id = _chuoi(du_lieu.get("de_id"), 100)
        if de_id not in g["DE_THI"]:
            return None, "Không tìm thấy đề thi."
        if g["DE_THI"][de_id]["mon"] != mon:
            return None, "Môn học không khớp với đề thi."
        bt["de_id"] = de_id
    else:
        de_bai = _chuoi(du_lieu.get("de_bai"), 5000)
        if not de_bai:
            return None, "Bạn cần nhập đề tự luận."
        bt["de_bai"] = de_bai
    nhan = du_lieu.get("nguoi_nhan")
    ds_hs = {x["id"] for x in _danh_sach_hoc_sinh()}
    if nhan == "*":
        bt["nguoi_nhan"] = ["*"]
    elif isinstance(nhan, list):
        bt["nguoi_nhan"] = sorted({x for x in nhan if isinstance(x, str) and x in ds_hs})
        if not bt["nguoi_nhan"]:
            return None, "Bạn cần chọn ít nhất một học sinh."
    else:
        return None, "Danh sách người nhận không hợp lệ."
    return bt, None


def _du_lieu_phong(phong_id):
    with _NHOM_KHOA:
        da_roi = _NHOM_DA_ROI.get(phong_id, set())
        tv_ids = {uid for uid, ts in _NHOM_NGUOI.get(phong_id, {}).items()
                  if uid not in da_roi and time.time() - ts < 45}
        tv_ids.update(uid for _, uid in _NHOM_HANG.get(phong_id, {}).values() if uid not in da_roi)
    with _khoa_lop:
        p = _nap_lop()["phong"].get(phong_id)
        if not p:
            return None
        ds = p.get("tin_nhan", [])[-60:]
        ket = dict(p)
        ket["tin_nhan"] = [_cong_khai_tin_nhan(x) for x in ds]
        chu_id = p.get("chu_id")
    chu = _nguoi_theo_id(chu_id)
    ket["chu"] = cong_khai(chu) if chu else None
    ket["thanh_vien"] = [cong_khai(u) for uid in sorted(tv_ids) for u in [_nguoi_theo_id(uid)] if u]
    return ket


def _lop_get(self, g, nguoi):
    p = urlparse(self.path).path
    qs = parse_qs(urlparse(self.path).query)
    if p == "/api/lop/trang-thai":
        with _khoa_lop:
            lop = _nap_lop()
            ds = lop["bai_tap"].values()
            so_bai = sum(1 for b in ds
                         if not b.get("dong") and nguoi
                         and not _la_giao_vien(nguoi)
                         and _bai_tap_duoc_giao(b, nguoi["id"]))
            so_phong = len(lop["phong"])
        return _tra(self, {"nguoi": cong_khai(nguoi) if nguoi else None,
                           "la_giao_vien": _la_giao_vien(nguoi),
                           "la_quan_tri": _la_quan_tri(nguoi),
                           "so_hoc_sinh": len(_danh_sach_hoc_sinh()),
                           "so_bai_tap": so_bai, "so_phong": so_phong})
    if not nguoi:
        return _tra(self, {"loi": "Bạn cần đăng nhập trước"}, 401)
    if p == "/api/lop/tai-khoan":
        if not _la_quan_tri(nguoi):
            return _tra(self, {"loi": "Chỉ quản trị viên được xem tài khoản"}, 403)
        with _khoa_db:
            ds = list(_nap_db()["users"].values())
        ds.sort(key=lambda x: (x.get("tao_luc", 0), x.get("ten", "").lower()))
        return _tra(self, [cong_khai(u) for u in ds])
    if p == "/api/lop/hoc-sinh":
        if not _la_giao_vien(nguoi):
            return _tra(self, {"loi": "Chỉ giáo viên được xem danh sách học sinh"}, 403)
        ds = _danh_sach_hoc_sinh()
        for hs in ds:
            hs["dang_truc_tiep"] = time.time() - _HOAT_DONG.get(hs["id"], 0) < 120
        return _tra(self, ds)
    if p.startswith("/api/lop/hoc-sinh/"):
        if not _la_giao_vien(nguoi):
            return _tra(self, {"loi": "Chỉ giáo viên được xem tiến độ học sinh"}, 403)
        hs = _nguoi_theo_id(unquote(p.rsplit("/", 1)[-1]))
        if not hs or vai_tro(hs) != "hoc_sinh":
            return _tra(self, {"loi": "Không tìm thấy học sinh"}, 404)
        du = hs.get("du_lieu") or {}
        an_toan = {k: du.get(k) for k in ("ls10", "da_toan", "da_van", "da_anh", "soNoi", "dt_best", "dongtu") if k in du}
        with _khoa_lop:
            lop = _nap_lop()
            bl = []
            for k, v in lop["bai_lam"].items():
                if k.endswith("|" + hs["id"]):
                    bt = lop["bai_tap"].get(v.get("bai_tap_id"))
                    bl.append(dict(_tom_tat_bai_lam(v), tieu_de=bt.get("tieu_de", "Bài tập") if bt else "Bài tập"))
            bl.sort(key=lambda x: x.get("nop_luc", 0), reverse=True)
            notes = list(lop["nhan_xet"].get(hs["id"], []))
            hd = list(lop["hoat_dong"].get(hs["id"], []))
        return _tra(self, {"hoc_sinh": _tom_tat_hoc_sinh(hs), "du_lieu": an_toan,
                           "bai_lam": bl, "nhan_xet": notes, "hoat_dong": hd[:50]})
    if p == "/api/lop/bai-tap":
        with _khoa_lop:
            lop = _nap_lop()
            if _la_giao_vien(nguoi):
                ds = list(lop["bai_tap"].values())
            else:
                ds = [b for b in lop["bai_tap"].values() if _bai_tap_duoc_giao(b, nguoi["id"])]
            ds.sort(key=lambda x: x.get("tao_luc", 0), reverse=True)
            return _tra(self, [_bai_tap_tom_tat(b, nguoi, g) for b in ds])
    if p.startswith("/api/lop/bai-tap/"):
        phan = p[len("/api/lop/bai-tap/"):].split("/")
        bai_id = phan[0]
        with _khoa_lop:
            bt = _nap_lop()["bai_tap"].get(bai_id)
        if not bt:
            return _tra(self, {"loi": "Không tìm thấy bài tập"}, 404)
        if not _la_giao_vien(nguoi) and not _bai_tap_duoc_giao(bt, nguoi["id"]):
            return _tra(self, {"loi": "Bài tập này không được giao cho bạn"}, 403)
        if len(phan) > 1 and phan[1] == "bai-lam":
            if not _la_giao_vien(nguoi):
                return _tra(self, {"loi": "Chỉ giáo viên được xem bài làm"}, 403)
            with _khoa_lop:
                ds = []
                for k, v in _nap_lop()["bai_lam"].items():
                    if v.get("bai_tap_id") == bai_id:
                        hs = _nguoi_theo_id(v.get("hoc_sinh_id"))
                        ds.append(dict(_tom_tat_bai_lam(v), hoc_sinh=cong_khai(hs) if hs else None))
            ds.sort(key=lambda x: x.get("nop_luc", 0), reverse=True)
            return _tra(self, ds)
        with _khoa_lop:
            bl = _nap_lop()["bai_lam"].get(_khoa_bai_lam(bai_id, nguoi["id"]))
        ket = _bai_tap_tom_tat(bt, nguoi, g)
        ket.update({"noi_dung": bt.get("noi_dung", ""), "yeu_cau": bt.get("yeu_cau", ""),
                    "de_bai": bt.get("de_bai", ""), "cau": _cau_bai_tap_an_toan(bt, g),
                    "bai_lam": _tom_tat_bai_lam(bl)})
        if bl:
            ket["chi_tiet"] = _chi_tiet_bai_lam(bt, bl, g)
            ket["cau_tra_loi"] = bl.get("van_ban", "")
            ket["nhan_xet"] = bl.get("nhan_xet", "")
            ket["nguoi_nhan_xet"] = bl.get("nguoi_nhan_xet", "")
        if _la_giao_vien(nguoi):
            nhan = [cong_khai(u) for uid in bt.get("nguoi_nhan", []) for u in [_nguoi_theo_id(uid)] if u]
            if "*" in bt.get("nguoi_nhan", []):
                nhan = [cong_khai(_nguoi_theo_id(x["id"])) for x in _danh_sach_hoc_sinh()]
            ket["nguoi_nhan"] = nhan
        return _tra(self, ket)
    if p.startswith("/api/lop/bai-lam/"):
        if not _la_giao_vien(nguoi):
            return _tra(self, {"loi": "Chỉ giáo viên được xem bài làm"}, 403)
        bl_id = unquote(p.rsplit("/", 1)[-1])
        with _khoa_lop:
            lop = _nap_lop()
            bl = next((v for v in lop["bai_lam"].values() if v["id"] == bl_id), None)
            bt = lop["bai_tap"].get(bl.get("bai_tap_id")) if bl else None
        if not bl or not bt:
            return _tra(self, {"loi": "Không tìm thấy bài làm"}, 404)
        hs = _nguoi_theo_id(bl.get("hoc_sinh_id"))
        return _tra(self, {"bai_tap": _bai_tap_tom_tat(bt, nguoi, g), "bai_lam": bl,
                           "hoc_sinh": cong_khai(hs) if hs else None,
                           "chi_tiet": _chi_tiet_bai_lam(bt, bl, g)})
    if p == "/api/lop/nhan-xet":
        uid = nguoi["id"]
        if _la_giao_vien(nguoi) and qs.get("hoc_sinh", [""])[0]:
            uid = qs["hoc_sinh"][0]
        elif not _la_giao_vien(nguoi):
            uid = nguoi["id"]
        with _khoa_lop:
            ds = list(_nap_lop()["nhan_xet"].get(uid, []))
        return _tra(self, ds)
    if p == "/api/nhom":
        with _khoa_lop:
            ds = list(_nap_lop()["phong"].values())
        ds.sort(key=lambda x: x.get("tao_luc", 0), reverse=True)
        ket = []
        for p0 in ds:
            tv = _thanh_vien_truc_tiep(p0["id"])
            chu = _nguoi_theo_id(p0.get("chu_id"))
            ket.append({"id": p0["id"], "ten": p0["ten"], "mo_ta": p0.get("mo_ta", ""),
                        "chu": cong_khai(chu) if chu else None, "so_online": len(tv),
                        "co_video": bool(p0.get("video_id"))})
        return _tra(self, ket)
    if p == "/api/nhom/ice-servers":
        return _tra(self, {"iceServers": _ice_servers()})
    if p.startswith("/api/nhom/"):
        phan = p[len("/api/nhom/"):].split("/")
        phong_id = phan[0]
        if phan[0] == "su-kien":
            return _lop_sse(self, nguoi, qs.get("room", [""])[0])
        with _khoa_lop:
            p0 = _nap_lop()["phong"].get(phong_id)
        if not p0:
            return _tra(self, {"loi": "Không tìm thấy phòng học"}, 404)
        return _tra(self, _du_lieu_phong(phong_id))
    return False


def _lop_sse(self, nguoi, phong_id):
    with _khoa_lop:
        if phong_id not in _nap_lop()["phong"]:
            return _tra(self, {"loi": "Không tìm thấy phòng học"}, 404)
    q = queue.Queue(maxsize=120)
    sid = secrets.token_hex(6)
    with _NHOM_KHOA:
        ds = _NHOM_HANG.setdefault(phong_id, {})
        if sum(1 for _, uid in ds.values() if uid == nguoi["id"]) >= 3:
            return _tra(self, {"loi": "Bạn đang mở quá nhiều phòng"}, 429)
        ds[sid] = (q, nguoi["id"])
        _NHOM_DA_ROI.setdefault(phong_id, set()).discard(nguoi["id"])
        _NHOM_NGUOI.setdefault(phong_id, {})[nguoi["id"]] = time.time()
    _phat_su_kien(phong_id, "presence", {"thanh_vien": _du_lieu_phong(phong_id)["thanh_vien"]})
    try:
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "keep-alive")
        self.send_header("X-Accel-Buffering", "no")
        self.end_headers()
        dong_bo = _du_lieu_phong(phong_id)
        ban_dau = {"ten": "dong-bo", "du_lieu": {"tin_nhan": dong_bo["tin_nhan"],
                    "video": dong_bo.get("video", {}), "video_id": dong_bo.get("video_id", ""),
                    "thanh_vien": dong_bo["thanh_vien"], "chu": dong_bo["chu"]}}
        self.wfile.write(("data: " + json.dumps(ban_dau, ensure_ascii=False) + "\n\n").encode("utf-8"))
        self.wfile.flush()
        while True:
            try:
                ev = q.get(timeout=15)
            except queue.Empty:
                self.wfile.write(b": keepalive\n\n")
                self.wfile.flush()
                with _NHOM_KHOA:
                    _NHOM_NGUOI.setdefault(phong_id, {})[nguoi["id"]] = time.time()
                continue
            self.wfile.write(("data: " + json.dumps(ev, ensure_ascii=False) + "\n\n").encode("utf-8"))
            self.wfile.flush()
    except (BrokenPipeError, ConnectionResetError, OSError):
        pass
    finally:
        with _NHOM_KHOA:
            ds_hang = _NHOM_HANG.get(phong_id, {})
            ds_hang.pop(sid, None)
            con_sse = any(uid == nguoi["id"] for _, uid in ds_hang.values())
            if not con_sse:
                ds_nguoi = _NHOM_NGUOI.get(phong_id, {})
                ds_nguoi.pop(nguoi["id"], None)
                _phat_su_kien(phong_id, "roi", {"uid": nguoi["id"]})
        _phat_su_kien(phong_id, "presence", {"thanh_vien": _du_lieu_phong(phong_id)["thanh_vien"]})
    return True


def _doc_post(self):
    try:
        n = int(self.headers.get("Content-Length", 0))
    except ValueError:
        n = 0
    if n > 100000:
        return None
    try:
        du = json.loads(self.rfile.read(n).decode("utf-8")) if n else {}
    except (ValueError, UnicodeDecodeError):
        return None
    return du if isinstance(du, dict) else None


def _lop_post(self, g, nguoi):
    p = urlparse(self.path).path
    du = _doc_post(self)
    if du is None:
        return _tra(self, {"loi": "Dữ liệu không hợp lệ"}, 400)
    if p == "/api/lop/hoat-dong":
        if not nguoi:
            return _tra(self, {"loi": "Bạn cần đăng nhập trước"}, 401)
        mon = du.get("mon")
        if mon not in ("toan", "van", "anh"):
            return _tra(self, {"loi": "Môn học không hợp lệ"}, 400)
        _them_hoat_dong(nguoi["id"], mon, du.get("diem"), _chuoi(du.get("loai"), 30), du.get("thong_tin"))
        return _tra(self, {"ok": True})
    if not nguoi:
        return _tra(self, {"loi": "Bạn cần đăng nhập trước"}, 401)
    if p == "/api/lop/vai-tro":
        if not _la_quan_tri(nguoi):
            return _tra(self, {"loi": "Chỉ quản trị viên được phân quyền"}, 403)
        uid = du.get("uid")
        vt = du.get("vai_tro")
        if not _uid_hop_le(uid) or vt not in ("hoc_sinh", "giao_vien", "quan_tri"):
            return _tra(self, {"loi": "Vai trò không hợp lệ"}, 400)
        with _khoa_db:
            db = _nap_db()
            u = db["users"].get(uid)
            if not u:
                return _tra(self, {"loi": "Không tìm thấy tài khoản"}, 404)
            if u["id"] == nguoi["id"] and vt != "quan_tri":
                dem = sum(1 for x in db["users"].values() if vai_tro(x) == "quan_tri")
                if dem <= 1:
                    return _tra(self, {"loi": "Không thể bỏ quản trị viên cuối cùng"}, 400)
            u["vai_tro"] = vt
            _luu_db()
        return _tra(self, {"ok": True, "nguoi_dung": cong_khai(u)})
    if p == "/api/lop/bai-tap/tao":
        if not _la_giao_vien(nguoi):
            return _tra(self, {"loi": "Chỉ giáo viên được tạo bài tập"}, 403)
        bt, loi = _tao_bai_tap(nguoi, du, g)
        if loi:
            return _tra(self, {"loi": loi}, 400)
        with _khoa_lop:
            _nap_lop()["bai_tap"][bt["id"]] = bt
            _luu_lop()
        return _tra(self, {"ok": True, "bai_tap": _bai_tap_tom_tat(bt, nguoi, g)})
    if p.startswith("/api/lop/bai-tap/"):
        phan = p[len("/api/lop/bai-tap/"):].split("/")
        bt = _nap_lop()["bai_tap"].get(phan[0])
        if not bt:
            return _tra(self, {"loi": "Không tìm thấy bài tập"}, 404)
        if len(phan) > 1 and phan[1] == "dong":
            if not _la_giao_vien(nguoi) or (bt["tao_boi"] != nguoi["id"] and not _la_quan_tri(nguoi)):
                return _tra(self, {"loi": "Bạn không có quyền đóng bài tập này"}, 403)
            with _khoa_lop:
                bt["dong"] = True
                _luu_lop()
            return _tra(self, {"ok": True})
        if len(phan) > 1 and phan[1] == "nop":
            if _la_giao_vien(nguoi) or not _bai_tap_duoc_giao(bt, nguoi["id"]):
                return _tra(self, {"loi": "Bạn không được giao bài tập này"}, 403)
            if bt.get("dong"):
                return _tra(self, {"loi": "Bài tập đã đóng"}, 409)
            muon = bool(bt.get("han_nop") and time.time() > time.mktime(time.strptime(bt["han_nop"], "%Y-%m-%dT%H:%M")))
            bl = {"id": secrets.token_hex(6), "bai_tap_id": bt["id"], "hoc_sinh_id": nguoi["id"],
                  "nop_luc": int(time.time()), "muon": muon, "nhan_xet": "", "nguoi_nhan_xet": ""}
            if bt["loai"] == "tu_luan":
                van_ban = str(du.get("van_ban") or "").strip()
                if not van_ban:
                    return _tra(self, {"loi": "Bạn chưa viết bài"}, 400)
                if len(van_ban) > 20000:
                    return _tra(self, {"loi": "Bài viết tối đa 20.000 ký tự"}, 400)
                bl.update({"van_ban": van_ban, "diem": None, "tinh_trang": "cho_cham"})
            else:
                tra_loi = du.get("tra_loi")
                if not isinstance(tra_loi, list):
                    return _tra(self, {"loi": "Danh sách trả lời không hợp lệ"}, 400)
                dung, tong, diem, _ = _tinh_bai_lam(bt, tra_loi, g)
                bl.update({"tra_loi": tra_loi[:100], "dung": dung, "tong": tong,
                           "diem": diem, "tinh_trang": "da_cham"})
                _them_hoat_dong(nguoi["id"], bt["mon"], diem, "bai_tap", bt["tieu_de"])
            with _khoa_lop:
                cu = _nap_lop()["bai_lam"].get(_khoa_bai_lam(bt["id"], nguoi["id"]))
                bl["lan_nop"] = (cu.get("lan_nop", 0) if cu else 0) + 1
                _nap_lop()["bai_lam"][_khoa_bai_lam(bt["id"], nguoi["id"])] = bl
                _luu_lop()
            return _tra(self, {"ok": True, "bai_lam": _tom_tat_bai_lam(bl)})
    if p.startswith("/api/lop/bai-lam/") and p.endswith("/nhan-xet"):
        if not _la_giao_vien(nguoi):
            return _tra(self, {"loi": "Chỉ giáo viên được nhận xét"}, 403)
        bl_id = p[len("/api/lop/bai-lam/"):-len("/nhan-xet")]
        with _khoa_lop:
            lop = _nap_lop()
            bl = next((v for v in lop["bai_lam"].values() if v["id"] == bl_id), None)
            if not bl:
                return _tra(self, {"loi": "Không tìm thấy bài làm"}, 404)
            bl["nhan_xet"] = _chuoi(du.get("nhan_xet"), 3000)
            bl["nguoi_nhan_xet"] = nguoi["ten"]
            if "diem" in du and du.get("diem") not in (None, ""):
                d = _diem_so(du.get("diem"))
                if d is None:
                    return _tra(self, {"loi": "Điểm phải từ 0 đến 10"}, 400)
                bl["diem"] = d
            if bl.get("diem") is not None:
                bl["tinh_trang"] = "da_cham"
            _luu_lop()
        return _tra(self, {"ok": True, "bai_lam": _tom_tat_bai_lam(bl)})
    if p.startswith("/api/lop/hoc-sinh/") and p.endswith("/nhan-xet"):
        if not _la_giao_vien(nguoi):
            return _tra(self, {"loi": "Chỉ giáo viên được nhận xét"}, 403)
        uid = p[len("/api/lop/hoc-sinh/"):-len("/nhan-xet")]
        hs = _nguoi_theo_id(uid)
        noi = _chuoi(du.get("noi_dung"), 3000)
        if not hs or vai_tro(hs) != "hoc_sinh" or not noi:
            return _tra(self, {"loi": "Nội dung nhận xét không hợp lệ"}, 400)
        tin = {"id": secrets.token_hex(6), "noi_dung": noi, "tac_gia": nguoi["ten"], "luc": int(time.time())}
        with _khoa_lop:
            ds = _nap_lop()["nhan_xet"].setdefault(uid, [])
            ds.insert(0, tin)
            del ds[100:]
            _luu_lop()
        return _tra(self, {"ok": True, "nhan_xet": tin})
    if p == "/api/nhom/tao":
        ten = _chuoi(du.get("ten"), 80)
        if not ten:
            return _tra(self, {"loi": "Bạn cần đặt tên phòng"}, 400)
        rid = secrets.token_hex(6)
        p0 = {"id": rid, "ten": ten, "mo_ta": _chuoi(du.get("mo_ta"), 300),
              "chu_id": nguoi["id"], "tao_luc": int(time.time()), "video_id": "",
              "video": {"trang_thai": "chua_co", "thoi_gian": 0, "toc_do": 1, "cap_nhat": 0},
              "tin_nhan": []}
        with _khoa_lop:
            _nap_lop()["phong"][rid] = p0
            _luu_lop()
        return _tra(self, {"ok": True, "phong": _du_lieu_phong(rid)})
    if p.startswith("/api/nhom/"):
        phan = p[len("/api/nhom/"):].split("/")
        rid, hanh = phan[0], phan[1] if len(phan) > 1 else ""
        with _khoa_lop:
            p0 = _nap_lop()["phong"].get(rid)
        if not p0:
            return _tra(self, {"loi": "Không tìm thấy phòng học"}, 404)
        if hanh == "roi":
            with _NHOM_KHOA:
                _NHOM_DA_ROI.setdefault(rid, set()).add(nguoi["id"])
                _NHOM_NGUOI.get(rid, {}).pop(nguoi["id"], None)
            _phat_su_kien(rid, "roi", {"uid": nguoi["id"]})
            _phat_su_kien(rid, "presence", {"thanh_vien": _du_lieu_phong(rid)["thanh_vien"]})
            return _tra(self, {"ok": True})
        if hanh in ("tham-gia", "tin-nhan", "video", "tin-hieu"):
            with _NHOM_KHOA:
                if hanh == "tham-gia":
                    _NHOM_DA_ROI.setdefault(rid, set()).discard(nguoi["id"])
                _NHOM_NGUOI.setdefault(rid, {})[nguoi["id"]] = time.time()
        if hanh == "tham-gia":
            _phat_su_kien(rid, "presence", {"thanh_vien": _du_lieu_phong(rid)["thanh_vien"]})
            return _tra(self, {"ok": True})
        if hanh == "tin-nhan":
            now = time.time()
            if now - _NHOM_CHAT_MOI.get(nguoi["id"], 0) < 0.7:
                return _tra(self, {"loi": "Bạn gửi tin hơi nhanh"}, 429)
            noi = str(du.get("noi_dung") or "").strip()
            if not noi or len(noi) > 1000:
                return _tra(self, {"loi": "Tin nhắn cần từ 1 đến 1.000 ký tự"}, 400)
            _NHOM_CHAT_MOI[nguoi["id"]] = now
            tin = {"id": secrets.token_hex(4), "noi_dung": noi, "luc": int(now), "tac_gia": cong_khai(nguoi)}
            with _khoa_lop:
                ds = _nap_lop()["phong"][rid].setdefault("tin_nhan", [])
                ds.append(tin)
                del ds[:-150]
                _luu_lop()
            _phat_su_kien(rid, "tin-nhan", _cong_khai_tin_nhan(tin))
            return _tra(self, {"ok": True, "tin_nhan": _cong_khai_tin_nhan(tin)})
        if hanh == "video":
            if p0.get("chu_id") != nguoi["id"]:
                return _tra(self, {"loi": "Chỉ chủ phòng điều khiển video"}, 403)
            hanh2 = du.get("hanh")
            if hanh2 == "dat":
                vid = _youtube_id(du.get("video"))
                if not vid:
                    return _tra(self, {"loi": "Chỉ hỗ trợ liên kết YouTube hợp lệ"}, 400)
                p0["video_id"] = vid
                p0["video"] = {"trang_thai": "chua_co", "thoi_gian": 0, "toc_do": 1, "cap_nhat": int(time.time())}
            elif hanh2 == "trang-thai":
                tt = du.get("trang_thai")
                try:
                    tg = max(0, min(86400, float(du.get("thoi_gian", 0))))
                    td = float(du.get("toc_do", 1))
                except (TypeError, ValueError):
                    return _tra(self, {"loi": "Trạng thái video không hợp lệ"}, 400)
                if tt not in ("phat", "tam_dung", "ket_thuc") or td not in (0.5, 1, 1.25, 1.5, 2):
                    return _tra(self, {"loi": "Trạng thái video không hợp lệ"}, 400)
                p0["video"] = {"trang_thai": tt, "thoi_gian": tg, "toc_do": td, "cap_nhat": int(time.time())}
            else:
                return _tra(self, {"loi": "Thao tác video không hợp lệ"}, 400)
            with _khoa_lop:
                _luu_lop()
            _phat_su_kien(rid, "video", {"video_id": p0.get("video_id", ""), "video": p0["video"]})
            return _tra(self, {"ok": True})
        if hanh == "tin-hieu":
            to_uid = du.get("to")
            loai = du.get("loai")
            payload = du.get("du_lieu")
            if not _uid_hop_le(to_uid) or to_uid == nguoi["id"] or loai not in ("offer", "answer", "ice", "renegotiate"):
                return _tra(self, {"loi": "Tín hiệu không hợp lệ"}, 400)
            if not any(x["uid"] == to_uid for x in _thanh_vien_truc_tiep(rid)) or not isinstance(payload, dict):
                return _tra(self, {"loi": "Người nhận không còn trong phòng"}, 404)
            if loai == "offer" and not isinstance(payload.get("sdp"), str):
                return _tra(self, {"loi": "Tín hiệu SDP không hợp lệ"}, 400)
            if loai in ("offer", "answer") and (not isinstance(payload.get("type"), str) or len(payload["sdp"]) > 20000):
                return _tra(self, {"loi": "Tín hiệu SDP không hợp lệ"}, 400)
            if loai == "ice":
                candidate = payload.get("candidate")
                if not isinstance(candidate, str) or not candidate or len(candidate) > 4096:
                    return _tra(self, {"loi": "Tín hiệu ICE không hợp lệ"}, 400)
            if len(json.dumps(payload, ensure_ascii=False)) > 30000:
                return _tra(self, {"loi": "Tín hiệu quá lớn"}, 413)
            _phat_su_kien(rid, "tin-hieu", {"tu": cong_khai(nguoi), "loai": loai, "du_lieu": payload}, to_uid)
            return _tra(self, {"ok": True})
    return False


def _lop_do_get(self, g):
    nguoi = nguoi_tu_token(_lay_token(self))
    if nguoi:
        _HOAT_DONG[nguoi["id"]] = time.time()
    return _lop_get(self, g, nguoi)


def _lop_do_post(self, g):
    nguoi = nguoi_tu_token(_lay_token(self))
    if nguoi:
        _HOAT_DONG[nguoi["id"]] = time.time()
    return _lop_post(self, g, nguoi)


_DA_LOP = False


def nang_cap_lop_hoc(g):
    global _DA_LOP, _HTML_BYTES, _HTML_GZIP
    if _DA_LOP:
        return
    _DA_LOP = True
    lop = g["XuLy"]
    get_goc, post_goc = lop.do_GET, lop.do_POST

    def do_GET(self):
        nguoi = nguoi_tu_token(_lay_token(self))
        if nguoi:
            _HOAT_DONG[nguoi["id"]] = time.time()
        p = urlparse(self.path).path
        if p.startswith("/api/lop") or p.startswith("/api/nhom"):
            if _lop_do_get(self, g):
                return
            return _tra(self, {"loi": "Không tìm thấy API lớp học"}, 404)
        return get_goc(self)

    def do_POST(self):
        nguoi = nguoi_tu_token(_lay_token(self))
        if nguoi:
            _HOAT_DONG[nguoi["id"]] = time.time()
        p = urlparse(self.path).path
        if p.startswith("/api/lop") or p.startswith("/api/nhom"):
            if _lop_do_post(self, g):
                return
            return _tra(self, {"loi": "Không tìm thấy API lớp học"}, 404)
        return post_goc(self)

    lop.do_GET, lop.do_POST = do_GET, do_POST
    h = g["HTML"]
    h = h.replace("</head>", "<style>\n" + CSS_LOP_HOC + "\n</style>\n</head>", 1)
    h = h.replace("</body>", "<script>\n" + JS_LOP_HOC + "\n</script>\n</body>", 1)
    g["HTML"] = h
    _HTML_BYTES = h.replace("__NGAY_THI__", g["NGAY_THI"]).encode("utf-8")
    _HTML_GZIP = gzip.compress(_HTML_BYTES, compresslevel=6)
    print("  Lớp học: phân quyền giáo viên, bài tập, nhận xét, chat và video nhóm")


CSS_LOP_HOC = r"""
.lhBadge{display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;background:#eef2ff;color:#4338ca;font-size:12.5px;font-weight:800}
.lhBadge.gv{background:#dcfce7;color:#166534}.lhBadge.qt{background:#fef3c7;color:#92400e}
.lhStats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:16px 0}
.lhStat{background:linear-gradient(135deg,#eef2ff,#faf5ff);border:1px solid #e0e7ff;border-radius:16px;padding:16px}
.lhStat b{display:block;font-size:25px;color:#4338ca}.lhStat span{color:var(--mo);font-size:13px;font-weight:600}
.lhTabs{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}.lhTabs button.on{background:#4f46e5;color:#fff}
.lhGrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.lhCard{background:#fff;border:1px solid var(--vien);border-radius:18px;padding:16px}
.lhCard h3{margin:0 0 8px;font-size:17px}.lhCard p{margin:5px 0;color:var(--mo);line-height:1.55}
.lhActions{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}.lhActions .nut{margin-top:0}
.lhTableWrap{overflow:auto;border:1px solid var(--vien);border-radius:16px;background:#fff}
.lhTable{width:100%;border-collapse:collapse;min-width:680px}.lhTable th,.lhTable td{padding:11px 13px;border-bottom:1px solid #eef2f7;text-align:left;font-size:14px}
.lhTable th{background:#f8fafc;color:#475569;font-size:12.5px;text-transform:uppercase;letter-spacing:.03em}.lhTable tr:last-child td{border-bottom:0}
.lhOnline{color:#059669;font-weight:700}.lhOffline{color:#94a3b8}.lhProgress{height:8px;background:#e2e8f0;border-radius:99px;overflow:hidden;margin:7px 0}
.lhProgress i{display:block;height:100%;background:linear-gradient(90deg,#6366f1,#a855f7);border-radius:99px}
.lhEmpty{padding:28px;text-align:center;color:var(--mo);background:#f8fafc;border:1px dashed #cbd5e1;border-radius:16px}
.lhModal{position:fixed;inset:0;z-index:150;display:none;place-items:center;padding:16px;background:rgba(15,23,42,.55);overflow:auto}
.lhModal.on{display:grid}.lhHop{width:100%;max-width:760px;max-height:92vh;overflow:auto;background:#fff;border-radius:22px;box-shadow:0 25px 80px rgba(15,23,42,.3);padding:22px}
.lhHopDau{display:flex;align-items:flex-start;gap:12px;margin-bottom:16px}.lhHopDau h3{margin:0;font-size:21px}.lhHopDau p{margin:4px 0 0;color:var(--mo)}
.lhHopDau button{margin-left:auto}.lhForm{display:grid;gap:12px}.lhForm label{display:grid;gap:5px;font-weight:700;font-size:13.5px;color:#334155}
.lhForm input,.lhForm select,.lhForm textarea{width:100%;border:2px solid var(--vien);border-radius:12px;padding:10px 12px;font:inherit;background:#fff;color:var(--chu)}
.lhForm input:focus,.lhForm select:focus,.lhForm textarea:focus{outline:0;border-color:#818cf8;box-shadow:0 0 0 4px rgba(99,102,241,.1)}
.lhForm textarea{min-height:100px;resize:vertical}.lhHai{display:grid;grid-template-columns:1fr 1fr;gap:12px}.lhBa{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.lhChecks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;max-height:180px;overflow:auto;border:1px solid var(--vien);border-radius:12px;padding:10px}
.lhChecks label{display:flex;align-items:center;gap:8px;font-weight:600}.lhChecks input{width:18px;height:18px;accent-color:#4f46e5}
.lhLoi{color:#b91c1c;background:#fef2f2;border:1px solid #fecaca;border-radius:10px;padding:9px 11px;font-size:13.5px}
.lhBack{margin-bottom:12px}.lhQuestion{border:1px solid var(--vien);border-radius:16px;padding:15px;margin:12px 0;background:#fff}
.lhQuestion h4{margin:0 0 10px;line-height:1.55}.lhQuestion .opt{margin:7px 0}.lhFeedback{background:#f0fdf4;border:1px solid #bbf7d0;border-radius:14px;padding:13px;margin-top:12px;line-height:1.6}
.lhReview{display:grid;grid-template-columns:240px 1fr;gap:16px}.lhReviewList{display:grid;gap:8px;align-content:start}.lhReviewList button{text-align:left}
.nhTop{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:14px 0}.nhTop h3{margin:0}.nhGrid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(300px,.85fr);gap:16px}
.nhPanel{background:#fff;border:1px solid var(--vien);border-radius:18px;padding:15px;min-width:0}.nhPanel h3{margin:0 0 12px;font-size:17px}
.nhVideoGrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.nhVideo{position:relative;aspect-ratio:16/9;background:#0f172a;border-radius:14px;overflow:hidden;display:grid;place-items:center;color:#cbd5e1;font-size:13px;text-align:center}
.nhVideo video{width:100%;height:100%;object-fit:cover;background:#0f172a}.nhVideo b{position:absolute;left:8px;bottom:8px;background:rgba(15,23,42,.72);padding:3px 8px;border-radius:8px;color:#fff;font-size:11.5px}
.nhControls{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}.nhControls .nut{margin-top:0}.nhThanhVien{display:flex;gap:7px;flex-wrap:wrap;margin:8px 0 14px}
.nhChat{height:390px;display:flex;flex-direction:column}.nhTin{flex:1;overflow:auto;display:grid;gap:9px;align-content:start;padding-right:4px}
.nhMsg{background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:9px 11px;line-height:1.5;overflow-wrap:anywhere}.nhMsg small{display:block;color:#64748b;font-size:11.5px;margin-bottom:3px}
.nhChatForm{display:flex;gap:8px;margin-top:10px}.nhChatForm input{flex:1;min-width:0;border:2px solid var(--vien);border-radius:12px;padding:10px 12px;font:inherit}
.nhWatch{margin-top:16px}.nhWatch input{flex:1;min-width:220px;border:2px solid var(--vien);border-radius:12px;padding:10px 12px;font:inherit}.nhWatchRow{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}
.nhPlayer{width:100%;aspect-ratio:16/9;border:0;border-radius:14px;background:#0f172a}.nhNote{font-size:12.5px;color:var(--mo);line-height:1.55}
.nhRoomList{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.nhRoom{cursor:pointer;transition:.2s}.nhRoom:hover{transform:translateY(-2px);box-shadow:0 10px 25px rgba(79,70,229,.1)}
@media(max-width:900px){.lhGrid,.nhGrid,.nhRoomList{grid-template-columns:1fr}.lhReview{grid-template-columns:1fr}.lhStats{grid-template-columns:repeat(2,1fr)}}
@media(max-width:600px){.lhHai,.lhBa,.lhChecks{grid-template-columns:1fr}.lhStats{grid-template-columns:1fr 1fr}.nhVideoGrid{grid-template-columns:1fr}.lhHop{padding:16px;border-radius:16px}.lhTable{min-width:560px}}
"""

JS_LOP_HOC = r"""
(function(){
'use strict';
const $=id=>document.getElementById(id);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const dong=s=>esc(s).replace(/\n/g,'<br>');
const ngay=ts=>ts?new Date(ts*1000).toLocaleString('vi-VN'):'—';
const han=ts=>ts?new Date(ts).toLocaleString('vi-VN'):'Không giới hạn';
const tenMon=m=>({toan:'Toán',van:'Ngữ văn',anh:'Tiếng Anh'}[m]||m);
const loaiBT=b=>({trac_nghiem:'Trắc nghiệm',de_thi:'Đề thi',tu_luan:'Tự luận'}[b]||b);
const vaiTro=v=>v==='quan_tri'?'Quản trị viên':v==='giao_vien'?'Giáo viên':'Học sinh';
async function lay(u){const r=await fetch(u,{cache:'no-store'});const d=await r.json();if(!r.ok)throw new Error(d.loi||'Không tải được dữ liệu');return d}
async function gui(u,b){const r=await fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{}),cache:'no-store'});const d=await r.json();if(!r.ok)throw new Error(d.loi||'Không thực hiện được');return d}
let ME=null,TT={},MON=[],DE=[],HS=[],LH_TAB='',LH_HS=null,LH_BT=null,LH_REVIEW=null;

function taoGiaoDien(){
  if(!$('lophoc')){
    document.querySelector('.wrap').insertAdjacentHTML('beforeend',`<section class="trang" id="lophoc">
      <h2 class="tt">🏫 Lớp học</h2><p class="phu">Giáo viên giao bài, theo dõi tiến độ và nhận xét; học sinh nhận bài và xem phản hồi.</p>
      <div id="lhNoiDung"><div class="lhEmpty">Đang tải lớp học…</div></div>
    </section>`);
  }
  if(!$('nhomhoc')){
    document.querySelector('.wrap').insertAdjacentHTML('beforeend',`<section class="trang" id="nhomhoc">
      <h2 class="tt">👥 Học nhóm</h2><p class="phu">Trò chuyện, gọi video và xem video YouTube đồng bộ trong cùng phòng.</p>
      <div id="nhNoiDung"><div class="lhEmpty">Đang tải phòng học…</div></div>
    </section>`);
  }
  const tabs=document.querySelector('.tabs')||document.querySelector('.nav');
  if(tabs&&!$('lhTabNav')){
    const b=document.createElement('button');b.id='lhTabNav';b.className='tab';b.dataset.t='lophoc';b.textContent='🏫 Lớp học';b.onclick=()=>window.moLopHoc();tabs.appendChild(b);
    const n=document.createElement('button');n.id='nhTabNav';n.className='tab';n.dataset.t='nhomhoc';n.textContent='👥 Học nhóm';n.onclick=()=>window.moNhomHoc();tabs.appendChild(n);
  }
  const grid=document.querySelector('#home .luoi');
  if(grid&&!$('lhHomeCard')){
    const a=document.createElement('div');a.id='lhHomeCard';a.className='the mon';a.setAttribute('onclick',"moLopHoc()");
    a.innerHTML='<div class="ic" style="background:#e0e7ff">🏫</div><h3>Lớp học</h3><p>Bài tập của giáo viên, tiến độ và nhận xét</p>';grid.appendChild(a);
    const b=document.createElement('div');b.id='nhHomeCard';b.className='the mon';b.setAttribute('onclick',"moNhomHoc()");
    b.innerHTML='<div class="ic" style="background:#ede9fe">👥</div><h3>Học nhóm</h3><p>Chat, video call và xem video cùng nhau</p>';grid.appendChild(b);
  }
  if($('tkPhu')&&!$('tkVaiTro')){
    const x=document.createElement('div');x.id='tkVaiTro';x.style.cssText='margin-top:6px';$('tkPhu').after(x);
  }
}
async function taiMe(){
  try{TT=await lay('/api/lop/trang-thai');ME=TT.nguoi}catch(e){ME=null;TT={}}
  if($('tkVaiTro'))$('tkVaiTro').innerHTML=ME?`<span class="lhBadge ${ME.vai_tro==='giao_vien'?'gv':ME.vai_tro==='quan_tri'?'qt':''}">${esc(vaiTro(ME.vai_tro))}</span>`:'';
}
window.ghiHoatDong=async x=>{if(!ME)return;try{await gui('/api/lop/hoat-dong',Object.assign({loai:'luyen_de'},x||{}))}catch(e){}};

async function batBuocDangNhap(){
  await taiMe();
  if(!ME){if(window.nutTaiKhoan)window.nutTaiKhoan();return false}
  return true;
}
async function moLopHoc(){
  if(!await batBuocDangNhap())return;
  moTab('lophoc');
  if(!LH_TAB)LH_TAB=TT.la_giao_vien?'bai-tap':'bai-cua-toi';
  await veLop();
}
function dauLop(){
  return `<div class="lhStats"><div class="lhStat"><b>${TT.so_hoc_sinh||0}</b><span>Học sinh</span></div>
    <div class="lhStat"><b>${TT.so_bai_tap||0}</b><span>Bài tập đang mở</span></div>
    <div class="lhStat"><b>${TT.so_phong||0}</b><span>Phòng học nhóm</span></div>
    <div class="lhStat"><b>${esc(vaiTro(ME.vai_tro))}</b><span>Vai trò của bạn</span></div></div>`;
}
async function veLop(){
  if(!ME)return;
  const tab=TT.la_giao_vien?[
    ['bai-tap','📝 Bài tập'],['hoc-sinh','👨‍🎓 Học sinh'],...(TT.la_quan_tri?[['quan-tri','🔑 Phân quyền']]:[])
  ]:[['bai-cua-toi','📚 Bài của tôi'],['nhan-xet','💬 Nhận xét của giáo viên']];
  $('lhNoiDung').innerHTML=dauLop()+`<div class="lhTabs">${tab.map(([k,t])=>`<button class="nut nho ${LH_TAB===k?'on':'phu2'}" style="margin-top:0" onclick="window.lhDoiTab('${k}')">${t}</button>`).join('')}</div><div id="lhThanh"></div>`;
  if(LH_BT)return;
  try{
    if(LH_TAB==='bai-tap')await veBaiTapGV();
    else if(LH_TAB==='hoc-sinh')await veHocSinh();
    else if(LH_TAB==='quan-tri')await veQuanTri();
    else if(LH_TAB==='nhan-xet')await veNhanXetHS();
    else await veBaiCuaToi();
  }catch(e){$('lhThanh').innerHTML=`<div class="lhLoi">${esc(e.message)}</div>`}
}
window.lhDoiTab=async k=>{LH_TAB=k;LH_HS=null;LH_BT=null;LH_REVIEW=null;await veLop()};

async function veBaiTapGV(){
  const bt=await lay('/api/lop/bai-tap');
  const rows=bt.map(b=>`<tr><td><b>${esc(b.tieu_de)}</b><br><small>${esc(tenMon(b.mon))} · ${ngay(b.tao_luc)}</small></td><td>${loaiBT(b.loai)}${b.dong?' · Đã đóng':''}</td><td>${b.so_nop}/${b.so_giao} bài</td><td>${b.diem_tb==null?'—':b.diem_tb}</td><td>${esc(han(b.han_nop))}</td><td><div class="lhActions"><button class="nut phu2 nho" style="margin-top:0" onclick="window.lhXemBaiLam('${b.id}')">Xem bài làm</button>${b.dong?'':`<button class="nut phu2 nho" style="margin-top:0" onclick="window.lhDongBai('${b.id}')">Đóng</button>`}</div></td></tr>`).join('');
  $('lhThanh').innerHTML=`<div class="lhActions"><button class="nut" onclick="window.lhTaoBai()">➕ Tạo bài tập</button></div><div class="lhTableWrap"><table class="lhTable"><thead><tr><th>Bài tập</th><th>Loại</th><th>Tiến độ</th><th>Điểm TB</th><th>Hạn nộp</th><th></th></tr></thead><tbody>${rows}</tbody></table></div>${bt.length?'':'<div class="lhEmpty">Chưa có bài tập nào.</div>'}`;
}
async function veBaiCuaToi(){
  const [bt,notes]=await Promise.all([lay('/api/lop/bai-tap'),lay('/api/lop/nhan-xet')]);
  $('lhThanh').innerHTML=`<div class="lhGrid">${bt.length?bt.map(b=>{const s=b.bai_lam_cua_toi;return `<div class="lhCard"><span class="lhBadge">${esc(tenMon(b.mon))}</span><h3 style="margin-top:9px">${esc(b.tieu_de)}</h3><p>${loaiBT(b.loai)} · Hạn: ${esc(han(b.han_nop))}</p><p>${s?(s.diem==null?'Đã nộp · chờ giáo viên chấm':`Điểm: <b>${s.diem}</b>`):'Chưa nộp'}${s&&s.co_nhan_xet?' · Có nhận xét':''}</p><div class="lhActions"><button class="nut nho" onclick="window.lhMoBai('${b.id}')">${s?'Xem kết quả':'Làm bài'} →</button></div></div>`}).join(''):'<div class="lhEmpty">Giáo viên chưa giao bài tập.</div>'}</div>${notes.length?`<h3 style="margin-top:22px">💬 Nhận xét gần đây</h3>${notes.slice(0,5).map(n=>`<div class="lhFeedback"><b>${esc(n.tac_gia)}</b> · ${ngay(n.luc)}<br>${dong(n.noi_dung)}</div>`).join('')}`:''}`;
}
async function veNhanXetHS(){
  const notes=await lay('/api/lop/nhan-xet');
  $('lhThanh').innerHTML=notes.length?notes.map(n=>`<div class="lhCard" style="margin-bottom:10px"><b>${esc(n.tac_gia)}</b> · ${ngay(n.luc)}<p>${dong(n.noi_dung)}</p></div>`).join(''):'<div class="lhEmpty">Chưa có nhận xét nào.</div>';
}
async function veHocSinh(){
  HS=await lay('/api/lop/hoc-sinh');
  $('lhThanh').innerHTML=`<div class="lhTableWrap"><table class="lhTable"><thead><tr><th>Học sinh</th><th>Trạng thái</th><th>Bài đã làm</th><th>Điểm TB</th><th>Tiến độ</th><th></th></tr></thead><tbody>${HS.map(h=>`<tr><td><b>${esc(h.ten)}</b><br><small>${esc(h.ten_dn?'@'+h.ten_dn:'')}</small></td><td class="${h.dang_truc_tiep?'lhOnline':'lhOffline'}">${h.dang_truc_tiep?'● Đang online':'○ Ngoại tuyến'}</td><td>${h.so_bai}</td><td>${h.diem_tb==null?'—':h.diem_tb}</td><td>${h.da.toan+h.da.van+h.da.anh}/3000 câu</td><td><button class="nut phu2 nho" style="margin-top:0" onclick="window.lhXemHS('${h.id}')">Quan sát</button></td></tr>`).join('')}</tbody></table></div>`;
}
async function veQuanTri(){
  const ds=await lay('/api/lop/tai-khoan');
  $('lhThanh').innerHTML=`<div class="bao info">Tài khoản đầu tiên được làm quản trị viên khi nâng cấp. Chỉ quản trị viên có thể cấp quyền giáo viên.</div><div class="lhTableWrap"><table class="lhTable"><thead><tr><th>Tài khoản</th><th>Vai trò</th><th></th></tr></thead><tbody>${ds.map(u=>`<tr><td><b>${esc(u.ten)}</b><br><small>${esc(u.ten_dn?'@'+u.ten_dn:u.email)}</small></td><td><select id="vt-${u.id}" class="lhSelect"><option value="hoc_sinh" ${u.vai_tro==='hoc_sinh'?'selected':''}>Học sinh</option><option value="giao_vien" ${u.vai_tro==='giao_vien'?'selected':''}>Giáo viên</option><option value="quan_tri" ${u.vai_tro==='quan_tri'?'selected':''}>Quản trị viên</option></select></td><td><button class="nut nho" onclick="window.lhDoiVaiTro('${u.id}')">Lưu quyền</button></td></tr>`).join('')}</tbody></table></div>`;
}
window.lhDoiVaiTro=async uid=>{try{await gui('/api/lop/vai-tro',{uid,vai_tro:$('vt-'+uid).value});alert('Đã cập nhật quyền.');await taiMe();await veLop()}catch(e){alert(e.message)}};
async function veChiTietHS(){
  const h=LH_HS;if(!h)return veHocSinh();
  const d=await lay('/api/lop/hoc-sinh/'+h.id),s=d.hoc_sinh;
  $('lhThanh').innerHTML=`<button class="nut phu2 nho lhBack" onclick="window.lhDoiTab('hoc-sinh')">← Danh sách học sinh</button><div class="lhCard"><span class="lhBadge">Học sinh</span><h3 style="margin-top:8px">${esc(s.ten)}</h3><p>${esc(s.ten_dn?'@'+s.ten_dn:'')} · Hoạt động gần nhất: ${ngay(s.luu_luc)}</p><div class="lhStats"><div class="lhStat"><b>${s.so_bai}</b><span>Bài đã làm</span></div><div class="lhStat"><b>${s.diem_tb==null?'—':s.diem_tb}</b><span>Điểm TB</span></div><div class="lhStat"><b>${s.diem_cao==null?'—':s.diem_cao}</b><span>Điểm cao</span></div><div class="lhStat"><b>${s.so_noi}</b><span>Câu luyện nói</span></div></div>${['toan','van','anh'].map(m=>`<b>${tenMon(m)}</b><div class="lhProgress"><i style="width:${Math.min(100,s.da[m]/10)}%"></i></div><small>${s.da[m]}/1000 câu đã làm</small>`).join('<br>')}</div><div class="lhGrid" style="margin-top:14px"><div class="lhCard"><h3>📈 Hoạt động gần đây</h3>${d.hoat_dong.length?`<div class="lhTableWrap"><table class="lhTable"><thead><tr><th>Thời gian</th><th>Môn</th><th>Điểm</th><th>Nội dung</th></tr></thead><tbody>${d.hoat_dong.slice(0,12).map(a=>`<tr><td>${ngay(a.luc)}</td><td>${esc(tenMon(a.mon))}</td><td>${a.diem}</td><td>${esc(a.thong_tin||a.loai)}</td></tr>`).join('')}</tbody></table></div>`:'<p>Chưa có hoạt động nào.</p>'}</div><div class="lhCard"><h3>📝 Bài tập đã nộp</h3>${d.bai_lam.length?d.bai_lam.slice(0,10).map(b=>`<p><b>${esc(b.tieu_de)}</b><br>${b.diem==null?'Chờ chấm':`Điểm ${b.diem}`} · ${ngay(b.nop_luc)}</p>`).join(''):'<p>Chưa nộp bài tập.</p>'}</div></div><div class="lhCard" style="margin-top:14px"><h3>💬 Gửi nhận xét cho học sinh</h3><div class="lhForm"><textarea id="lhNoiHS" maxlength="3000" placeholder="Nhận xét điểm mạnh, điều cần cố gắng và lời khuyên…"></textarea><button class="nut" onclick="window.lhGuiNhanXetHS('${s.id}')">Gửi nhận xét</button></div>${d.nhan_xet.length?`<h4>Nhận xét trước đó</h4>${d.nhan_xet.slice(0,5).map(n=>`<div class="lhFeedback"><b>${esc(n.tac_gia)}</b> · ${ngay(n.luc)}<br>${dong(n.noi_dung)}</div>`).join('')}`:''}</div>`;
}
window.lhXemHS=async id=>{LH_HS=HS.find(x=>x.id===id)||{id};LH_TAB='hoc-sinh';if(LH_HS.id===id)await veChiTietHS();else await veLop()};
window.lhGuiNhanXetHS=async uid=>{const noi=$('lhNoiHS').value.trim();if(!noi)return alert('Bạn chưa viết nhận xét.');try{await gui('/api/lop/hoc-sinh/'+uid+'/nhan-xet',{noi_dung:noi});$('lhNoiHS').value='';await veChiTietHS()}catch(e){alert(e.message)}};

function formBai(){
  const loai=($('lhLoai')&&$('lhLoai').value)||'trac_nghiem',mon=($('lhMon')&&$('lhMon').value)||'toan';
  const loc=loai==='trac_nghiem'?`<div class="lhBa"><label>Học kì<select name="hk"><option value="0">Cả năm</option><option value="1">Học kì 1</option><option value="2">Học kì 2</option></select></label><label>Dạng bài<select name="dang"><option value="">Tất cả dạng</option>${Object.entries((MON.find(x=>x.ma===mon)||{}).dang_ten||{}).sort((a,b)=>a[1].localeCompare(b[1],'vi')).map(([k,v])=>`<option value="${k}">${esc(v)}</option>`).join('')}</select></label><label>Bài/Unit<select name="don_vi"><option value="">Tất cả bài/Unit</option>${Object.entries((MON.find(x=>x.ma===mon)||{}).don_vi_ten||{}).sort((a,b)=>a[1].localeCompare(b[1],'vi')).map(([k,v])=>`<option value="${k}">${esc(v)}</option>`).join('')}</select></label></div><label>Số câu<select name="so_cau">${[5,10,15,20,25,30].map(n=>`<option value="${n}" ${n===10?'selected':''}>${n} câu</option>`).join('')}</select></label>`:'';
  const de=loai==='de_thi'?`<label>Chọn đề thi<select name="de_id">${DE.filter(x=>x.mon===mon).map(x=>`<option value="${esc(x.id)}">${esc(x.ten)} · ${x.so_cau} câu</option>`).join('')}</select></label>`:'';
  const tl=loai==='tu_luan'?`<label>Đề tự luận<textarea name="de_bai" required maxlength="5000" placeholder="Nhập đề bài…"></textarea></label><label>Yêu cầu<textarea name="yeu_cau" maxlength="1000" placeholder="Trình bày, thời gian, tiêu chí chấm…"></textarea></label>`:'';
  return `<form id="lhFormBai" class="lhForm"><div class="lhHai"><label>Tiêu đề<input name="tieu_de" required maxlength="120" placeholder="Vd: Ôn căn bậc hai tuần 3"></label><label>Hạn nộp<input type="datetime-local" name="han_nop"></label></div><div class="lhHai"><label>Loại bài<select id="lhLoai" name="loai" onchange="window.lhDoiLoaiBai()"><option value="trac_nghiem" ${loai==='trac_nghiem'?'selected':''}>Trắc nghiệm</option><option value="de_thi" ${loai==='de_thi'?'selected':''}>Đề thi</option><option value="tu_luan" ${loai==='tu_luan'?'selected':''}>Tự luận</option></select></label><label>Môn<select id="lhMon" name="mon" onchange="window.lhDoiLoaiBai()"><option value="toan" ${mon==='toan'?'selected':''}>Toán</option><option value="van" ${mon==='van'?'selected':''}>Ngữ văn</option><option value="anh" ${mon==='anh'?'selected':''}>Tiếng Anh</option></select></label></div>${loc}${de}${tl}<label>Hướng dẫn<textarea name="noi_dung" maxlength="3000" placeholder="Học sinh cần làm gì, tài liệu tham khảo…"></textarea></label><div class="lhCard"><label style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="lhTatCa" checked style="width:18px;height:18px"> Giao cho tất cả học sinh</label><div class="lhChecks" id="lhNguoiNhan">${HS.map(h=>`<label><input type="checkbox" name="nguoi_nhan" value="${h.id}">${esc(h.ten)}</label>`).join('')}</div></div><div class="lhLoi an" id="lhLoiBai"></div><button class="nut" type="submit">Tạo và giao bài</button></form>`;
}
window.lhDoiLoaiBai=()=>{if(!$('lhFormBai'))return;const loai=$('lhLoai').value,mon=$('lhMon').value;$('lhFormBody').innerHTML=formBai();$('lhFormBai').onsubmit=async e=>{e.preventDefault();await lhLuuBai(new FormData(e.target))};};
window.lhTaoBai=async()=>{
  try{[MON,DE,HS]=await Promise.all([lay('/api/mon'),lay('/api/dethi'),lay('/api/lop/hoc-sinh')])}catch(e){return alert(e.message)}
  if(!$('lhModal'))document.body.insertAdjacentHTML('beforeend',`<div class="lhModal" id="lhModal" onclick="if(event.target===this)this.classList.remove('on')"><div class="lhHop"><div class="lhHopDau"><div><h3>➕ Tạo bài tập</h3><p>Chọn phạm vi kiến thức và người nhận.</p></div><button class="nut phu2 nho" onclick="this.closest('.lhModal').classList.remove('on')">Đóng</button></div><div id="lhFormBody"></div></div></div>`);
  $('lhFormBody').innerHTML=formBai();$('lhModal').classList.add('on');$('lhFormBai').onsubmit=async e=>{e.preventDefault();await lhLuuBai(new FormData(e.target))};
};
async function lhLuuBai(fd){
  const b={};for(const [k,v] of fd.entries())if(k!=='nguoi_nhan')b[k]=v;
  b.nguoi_nhan=$('lhTatCa').checked?'*':[...document.querySelectorAll('#lhNguoiNhan input:checked')].map(x=>x.value);
  const nut=document.querySelector('#lhFormBai button[type=submit]');nut.disabled=true;
  try{await gui('/api/lop/bai-tap/tao',b);$('lhModal').classList.remove('on');LH_TAB='bai-tap';await taiMe();await veLop();alert('Đã tạo và giao bài tập.')}catch(e){const x=$('lhLoiBai');x.textContent=e.message;x.classList.remove('an')}finally{nut.disabled=false}
}
window.lhDongBai=async id=>{if(!confirm('Đóng bài tập? Học sinh sẽ không nộp được nữa.'))return;try{await gui('/api/lop/bai-tap/'+id+'/dong',{});await veLop()}catch(e){alert(e.message)}};
async function lhMoBai(id){
  try{LH_BT=await lay('/api/lop/bai-tap/'+id);LH_TAB='bai-cua-toi';await veLop();if(LH_BT.bai_lam)veKetQuaBai(LH_BT);else veBaiDangLam()}catch(e){alert(e.message)}
}
function veKetQuaBai(b){
  const s=b.bai_lam;
  $('lhThanh').innerHTML=`<button class="nut phu2 nho lhBack" onclick="window.lhDoiTab('bai-cua-toi')">← Bài của tôi</button><div class="lhCard"><h3>${esc(b.tieu_de)}</h3><p>${s.diem==null?'⏳ Đã nộp, chờ giáo viên chấm':`Điểm: <b style="font-size:26px;color:#4f46e5">${s.diem}</b>`} · Nộp lúc ${ngay(s.nop_luc)}${s.muon?' · Nộp muộn':''}</p>${s.co_nhan_xet?`<div class="lhFeedback"><b>Nhận xét của ${esc(s.nguoi_nhan_xet||'giáo viên')}</b><br>${dong(b.nhan_xet)}</div>`:''}</div>${b.loai==='tu_luan'?`<div class="lhCard" style="margin-top:12px"><h3>Bài làm của bạn</h3><p>${dong(b.cau_tra_loi)}</p></div>`:(b.chi_tiet||[]).map((c,i)=>`<div class="lhQuestion"><h4>Câu ${i+1}. ${esc(c.hoi)} ${c.chon===c.dap_an?'✅':'❌'}</h4>${c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':j===c.chon?'sai':''}"><span class="kt">${'ABCD'[j]}</span>${esc(l)}</div>`).join('')}<div class="giai">💡 ${esc(c.giai||'Đáp án đúng: '+'ABCD'[c.dap_an])}</div></div>`).join('')}`;
}
async function veBaiDangLam(){
  const b=LH_BT,dau=`<button class="nut phu2 nho lhBack" onclick="window.lhDoiTab('bai-cua-toi')">← Bài của tôi</button><div class="lhCard"><span class="lhBadge">${esc(tenMon(b.mon))}</span><h3 style="margin-top:8px">${esc(b.tieu_de)}</h3><p>${loaiBT(b.loai)} · Hạn nộp: ${esc(han(b.han_nop))}</p>${b.noi_dung?`<p>${dong(b.noi_dung)}</p>`:''}${b.yeu_cau?`<div class="bao info">${dong(b.yeu_cau)}</div>`:''}</div>`;
  if(b.dong){$('lhThanh').innerHTML=dau+`<div class="lhCard" style="margin-top:12px"><h3>🔒 Bài tập đã đóng</h3><p>Giáo viên đã đóng bài tập. Bạn không thể nộp hoặc nộp lại bài.</p>${b.han_nop?`<p>Hạn nộp: ${esc(han(b.han_nop))}</p>`:''}<button class="nut phu2" onclick="window.lhDoiTab('bai-cua-toi')">Về danh sách bài tập</button></div>`;return}
  $('lhThanh').innerHTML=dau+`${b.loai==='tu_luan'?`<div class="lhQuestion"><h4>${dong(b.de_bai)}</h4><textarea id="lhBaiViet" style="width:100%;min-height:280px" maxlength="20000" placeholder="Viết bài làm ở đây…"></textarea></div>`:(b.cau||[]).map((c,i)=>`<div class="lhQuestion"><h4>Câu ${i+1}. ${esc(c.hoi)}</h4>${c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="lh${i}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${esc(l)}</label>`).join('')}</div>`).join('')}<button class="nut" onclick="window.lhNopBai('${b.id}')">📮 Nộp bài</button>`;
}
window.lhNopBai=async id=>{
  if(!confirm('Nộp bài? Bạn vẫn có thể nộp lại nếu giáo viên chưa đóng bài.'))return;
  const b=LH_BT,body={};if(b.loai==='tu_luan')body.van_ban=$('lhBaiViet').value;else body.tra_loi=(b.cau||[]).map((c,i)=>{const r=document.querySelector(`input[name=lh${i}]:checked`);return r?+r.value:-1});
  try{await gui('/api/lop/bai-tap/'+id+'/nop',body);await lhMoBai(id);alert('Đã nộp bài.')}catch(e){alert(e.message)}
};
async function veBaiLamGV(){
  const id=LH_BT.id,[bt,ds]=await Promise.all([lay('/api/lop/bai-tap/'+id),lay('/api/lop/bai-tap/'+id+'/bai-lam')]);LH_REVIEW={bt,ds};
  $('lhThanh').innerHTML=`<button class="nut phu2 nho lhBack" onclick="window.lhDoiTab('bai-tap')">← Danh sách bài tập</button><div class="lhCard"><h3>${esc(bt.tieu_de)}</h3><p>${bt.so_nop}/${bt.so_giao} học sinh đã nộp · Điểm TB: ${bt.diem_tb==null?'—':bt.diem_tb}</p></div><div class="lhReview" style="margin-top:14px"><div class="lhReviewList">${ds.length?ds.map(s=>`<button class="nut phu2 nho" style="margin-top:0;text-align:left" onclick="window.lhXemBaiChiTiet('${s.id}')"><b>${esc(s.hoc_sinh?s.hoc_sinh.ten:'Học sinh')}</b><br>${s.diem==null?'Chờ chấm':`Điểm ${s.diem}`} · ${ngay(s.nop_luc)}</button>`).join(''):'<div class="lhEmpty">Chưa có bài nộp.</div>'}</div><div id="lhReviewChiTiet"><div class="lhEmpty">Chọn một bài làm để xem và nhận xét.</div></div></div>`;
}
window.lhXemBaiLam=async id=>{try{LH_BT={id};LH_TAB='bai-tap';await veLop();await veBaiLamGV()}catch(e){alert(e.message)}};
window.lhXemBaiChiTiet=async id=>{
  try{const d=await lay('/api/lop/bai-lam/'+id),s=d.bai_lam;$('lhReviewChiTiet').innerHTML=`<div class="lhCard"><h3>${esc(d.hoc_sinh?d.hoc_sinh.ten:'Học sinh')}</h3><p>Nộp: ${ngay(s.nop_luc)} · ${s.diem==null?'Chờ chấm':`Điểm ${s.diem}`}</p>${d.bai_tap.loai==='tu_luan'?`<div class="lhQuestion"><h4>Đề bài</h4><p>${dong(LH_REVIEW.bt.de_bai||'')}</p><h4>Bài làm</h4><p>${dong(s.van_ban||'')}</p></div>`:(d.chi_tiet||[]).map((c,i)=>`<div class="lhQuestion"><h4>Câu ${i+1}. ${esc(c.hoi)} ${c.chon===c.dap_an?'✅':'❌'}</h4>${c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':j===c.chon?'sai':''}"><span class="kt">${'ABCD'[j]}</span>${esc(l)}</div>`).join('')}<div class="giai">💡 ${esc(c.giai||'Đáp án đúng: '+'ABCD'[c.dap_an])}</div></div>`).join('')}<div class="lhForm"><label>Điểm (để trống nếu giữ điểm tự động)<input id="lhDiem" type="number" min="0" max="10" step="0.1" value="${s.diem==null?'':s.diem}"></label><label>Nhận xét<textarea id="lhNhanXet" maxlength="3000">${esc(s.nhan_xet||'')}</textarea></label><button class="nut" onclick="window.lhLuuNhanXet('${id}')">Lưu điểm và nhận xét</button></div></div>`}catch(e){alert(e.message)}
};
window.lhLuuNhanXet=async id=>{try{await gui('/api/lop/bai-lam/'+id+'/nhan-xet',{diem:$('lhDiem').value,nhan_xet:$('lhNhanXet').value});await veBaiLamGV();alert('Đã lưu nhận xét.')}catch(e){alert(e.message)}};

let NH_DS=[],PHONG=null,NH_TV=[],NH_HOST=false,NH_HOST_ID='',NH_VIDEO={},NH_VIDEO_ID='',NH_SSE=null,NH_LOCAL=null,NH_PEERS={},NH_PLAYER=null,NH_PLAYER_ID='',NH_YT_READY=false,NH_TIMER=null;
let NH_ICE_SERVERS=[],NH_ICE_CHO={},NH_HANG_TIN_HIEU={},NH_POLITE={},NH_RETRY={},NH_RENEGOTIATE={},NH_REMOTE={};
const nhDong=s=>esc(s).replace(/\n/g,'<br>');
function nhDongPeers(){for(const pc of Object.values(NH_PEERS))pc.close();NH_PEERS={};NH_ICE_CHO={};NH_HANG_TIN_HIEU={};NH_POLITE={};NH_RETRY={};NH_RENEGOTIATE={};NH_REMOTE={}}
async function nhDsPhong(){
  NH_DS=await lay('/api/nhom');
  $('nhNoiDung').innerHTML=`<div class="nhTop"><h3>Danh sách phòng</h3><button class="nut" onclick="window.nhTaoPhong()">➕ Tạo phòng</button></div><div class="nhRoomList">${NH_DS.length?NH_DS.map(p=>`<div class="lhCard nhRoom" onclick="window.nhVaoPhong('${p.id}')"><span class="lhBadge">${p.so_online} đang online</span><h3 style="margin-top:9px">${esc(p.ten)}</h3><p>${nhDong(p.mo_ta||'Chưa có mô tả.')}</p><p>Chủ phòng: ${esc(p.chu?p.chu.ten:'—')}${p.co_video?' · Có video':''}</p></div>`).join(''):'<div class="lhEmpty">Chưa có phòng học nhóm. Hãy tạo phòng đầu tiên.</div>'}</div><p class="nhNote">Video và micro ưu tiên kết nối trực tiếp; nếu mạng chặn kết nối trực tiếp, có thể cần máy chủ TURN để chuyển tiếp video đã mã hóa.</p>`;
}
window.moNhomHoc=async()=>{
  if(!await batBuocDangNhap())return;moTab('nhomhoc');
  if(PHONG)return;
  try{await nhDsPhong()}catch(e){$('nhNoiDung').innerHTML=`<div class="lhLoi">${esc(e.message)}</div>`}
};
window.nhTaoPhong=async()=>{
  if(!$('nhModal')){
    document.body.insertAdjacentHTML('beforeend',`<div class="lhModal" id="nhModal" onclick="if(event.target===this)this.classList.remove('on')"><div class="lhHop"><div class="lhHopDau"><div><h3>➕ Tạo phòng học nhóm</h3><p>Bạn sẽ là chủ phòng và điều khiển video chung.</p></div><button class="nut phu2 nho" onclick="this.closest('.lhModal').classList.remove('on')">Đóng</button></div><form id="nhFormTao" class="lhForm"><label>Tên phòng<input name="ten" required maxlength="80" placeholder="Vd: Nhóm Toán 9A ôn thi"></label><label>Mô tả<textarea name="mo_ta" maxlength="300" placeholder="Nội dung, thời gian học…"></textarea></label><button class="nut">Tạo và vào phòng</button></form></div></div>`);
    $('nhFormTao').onsubmit=async e=>{e.preventDefault();const fd=new FormData(e.target);try{const d=await gui('/api/nhom/tao',{ten:fd.get('ten'),mo_ta:fd.get('mo_ta')});$('nhModal').classList.remove('on');await nhVaoPhong(d.phong.id)}catch(x){alert(x.message)}};
  }
  $('nhModal').classList.add('on');
};
async function nhVePhong(p){
  NH_TV=p.thanh_vien||[];NH_HOST=p.chu_id===ME.id;NH_HOST_ID=p.chu_id||'';NH_VIDEO=p.video||{};NH_VIDEO_ID=p.video_id||'';
  $('nhNoiDung').innerHTML=`<div class="nhTop"><h3>${esc(p.ten)}</h3><span class="lhBadge">${NH_TV.length} thành viên</span><button class="nut phu2 nho" style="margin-top:0" onclick="window.nhRoiPhong()">← Rời phòng</button></div><div class="nhThanhVien" id="nhThanhVien">${nhChipTV()}</div><div class="nhGrid"><div><div class="nhPanel"><h3>🎥 Video họp nhóm</h3><div class="nhControls"><button class="nut nho" id="nhBat" onclick="window.nhBatVideo()">Bật camera/micro</button><button class="nut phu2 nho" id="nhMic" onclick="window.nhMic()">Tắt micro</button><button class="nut phu2 nho" id="nhCam" onclick="window.nhCam()">Tắt camera</button><button class="nut phu2 nho" onclick="window.nhKhoiPhucVideo()">Thử lại video</button></div><div class="nhVideoGrid" id="nhVideoGrid"><div class="nhVideo" id="nhLocalBox"><span>Camera của bạn chưa bật</span><video id="nhLocal" autoplay playsinline muted style="display:none"></video><b>Bạn</b></div></div></div><div class="nhPanel nhWatch"><h3>▶️ Xem video cùng nhau</h3><div id="nhVideoDieuKhien"></div><div id="nhPlayerGo"><div class="nhVideo" style="aspect-ratio:16/9">Chưa có video YouTube</div></div><p class="nhNote">Chủ phòng dán liên kết YouTube và điều khiển phát/tạm dừng; các thành viên được đồng bộ.</p></div></div><div class="nhPanel nhChat"><h3>💬 Trò chuyện</h3><div class="nhTin" id="nhTin"></div><form id="nhChatForm" class="nhChatForm"><input id="nhTinNhap" maxlength="1000" autocomplete="off" placeholder="Nhập tin nhắn…"><button class="nut">Gửi</button></form></div></div>`;
  $('nhChatForm').onsubmit=async e=>{e.preventDefault();await nhGuiTin()};
  nhVeTin(p.tin_nhan||[]);nhVeVideo();
  if(NH_LOCAL){const v=$('nhLocal');v.srcObject=NH_LOCAL;v.style.display='block';$('nhLocalBox').querySelector('span').style.display='none';$('nhBat').textContent='Tắt camera/micro';$('nhBat').onclick=window.nhTatVideo}
  NH_SSE=new EventSource('/api/nhom/su-kien?room='+encodeURIComponent(PHONG));NH_SSE.onmessage=nhNhanSuKien;
  if(NH_LOCAL)for(const tv of NH_TV)if(tv.id!==ME.id)await nhTaoPeer(tv.id,tv.ten,ME.id<tv.id);
  clearInterval(NH_TIMER);if(NH_HOST)NH_TIMER=setInterval(()=>{if(NH_PLAYER&&NH_PLAYER.getCurrentTime){const st=NH_PLAYER.getPlayerState();nhGuiVideo('trang-thai',{trang_thai:st===1?'phat':st===2?'tam_dung':st===0?'ket_thuc':NH_VIDEO.trang_thai||'tam_dung',thoi_gian:NH_PLAYER.getCurrentTime(),toc_do:NH_PLAYER.getPlaybackRate()||1}).catch(()=>{})}},5000);
}
function nhChipTV(){return NH_TV.map(u=>`<span class="lhBadge ${u.id===ME.id?'gv':''}">${u.id===NH_HOST_ID?'👑 ':''}${esc(u.ten)}</span>`).join('')||'<span class="nhNote">Chưa có thành viên trực tuyến.</span>'}
function nhVeTin(ds){if(!$('nhTin'))return;$('nhTin').innerHTML=ds.map(t=>`<div class="nhMsg"><small><b>${esc(t.tac_gia?t.tac_gia.ten:'Thành viên')}</b> · ${ngay(t.luc)}</small>${nhDong(t.noi_dung)}</div>`).join('');$('nhTin').scrollTop=$('nhTin').scrollHeight}
function nhThemTin(t){const x=$('nhTin');if(!x)return;x.insertAdjacentHTML('beforeend',`<div class="nhMsg"><small><b>${esc(t.tac_gia?t.tac_gia.ten:'Thành viên')}</b> · ${ngay(t.luc)}</small>${nhDong(t.noi_dung)}</div>`);x.scrollTop=x.scrollHeight}
async function nhGuiTin(){const noi=$('nhTinNhap').value.trim();if(!noi)return;try{await gui('/api/nhom/'+PHONG+'/tin-nhan',{noi_dung:noi});$('nhTinNhap').value=''}catch(e){alert(e.message)}}
window.nhVaoPhong=async id=>{
  if(PHONG===id)return;
  try{
    if(PHONG){await gui('/api/nhom/'+PHONG+'/roi',{});if(NH_SSE)NH_SSE.close();nhDongPeers();if(NH_LOCAL)NH_LOCAL.getTracks().forEach(t=>t.stop());NH_LOCAL=null;if(NH_PLAYER){NH_PLAYER.destroy();NH_PLAYER=null}clearInterval(NH_TIMER)}
    PHONG=id;await nhTaiIce();await gui('/api/nhom/'+id+'/tham-gia',{});moTab('nhomhoc');await nhVePhong(await lay('/api/nhom/'+id));
  }catch(e){PHONG=null;alert(e.message)}
};
window.nhRoiPhong=async()=>{
  const old=PHONG;if(!old)return;PHONG=null;
  try{await gui('/api/nhom/'+old+'/roi',{})}catch(e){}
  if(NH_SSE)NH_SSE.close();NH_SSE=null;clearInterval(NH_TIMER);nhDongPeers();if(NH_LOCAL)NH_LOCAL.getTracks().forEach(t=>t.stop());NH_LOCAL=null;if(NH_PLAYER){NH_PLAYER.destroy();NH_PLAYER=null}NH_PLAYER_ID='';
  try{
  const ds=await lay('/api/nhom');$('nhNoiDung').innerHTML=`<div class="nhTop"><h3>Danh sách phòng</h3><button class="nut" onclick="window.nhTaoPhong()">➕ Tạo phòng</button></div><div class="nhRoomList">${ds.length?ds.map(x=>`<div class="lhCard nhRoom" onclick="window.nhVaoPhong('${x.id}')"><span class="lhBadge">${x.so_online} đang online</span><h3 style="margin-top:9px">${esc(x.ten)}</h3><p>${nhDong(x.mo_ta||'Chưa có mô tả.')}</p><p>Chủ phòng: ${esc(x.chu?x.chu.ten:'—')}${x.co_video?' · Có video':''}</p></div>`).join(''):'<div class="lhEmpty">Chưa có phòng học nhóm. Hãy tạo phòng đầu tiên.</div>'}</div><p class="nhNote">Video và micro ưu tiên kết nối trực tiếp; nếu mạng chặn kết nối trực tiếp, có thể cần máy chủ TURN để chuyển tiếp video đã mã hóa.</p>`;
  }catch(e){$('nhNoiDung').innerHTML=`<div class="lhLoi">${esc(e.message)}</div>`}
};
window.nhRoiKhiChuyenTab=t=>{
  if(!PHONG||t==='nhomhoc')return;
  const old=PHONG;PHONG=null;if(NH_SSE)NH_SSE.close();NH_SSE=null;clearInterval(NH_TIMER);
  nhDongPeers();
  if(NH_LOCAL)NH_LOCAL.getTracks().forEach(x=>x.stop());NH_LOCAL=null;
  if(NH_PLAYER){NH_PLAYER.destroy();NH_PLAYER=null}NH_PLAYER_ID='';
  gui('/api/nhom/'+old+'/roi',{}).catch(()=>{});
};
async function nhNhanSuKien(e){
  if(!PHONG)return;let ev;try{ev=JSON.parse(e.data)}catch(x){return}const d=ev.du_lieu||{};
  if(ev.ten==='dong-bo'){NH_TV=d.thanh_vien||[];NH_HOST=!!(d.chu&&d.chu.id===ME.id);NH_HOST_ID=d.chu?d.chu.id:(d.chu_id||'');NH_VIDEO=d.video||{};NH_VIDEO_ID=d.video_id||'';$('nhThanhVien').innerHTML=nhChipTV();nhVeTin(d.tin_nhan||[]);nhVeVideo();if(NH_HOST&&!NH_TIMER)NH_TIMER=setInterval(()=>{if(NH_PLAYER&&NH_PLAYER.getCurrentTime){const st=NH_PLAYER.getPlayerState();nhGuiVideo('trang-thai',{trang_thai:st===1?'phat':st===2?'tam_dung':st===0?'ket_thuc':NH_VIDEO.trang_thai||'tam_dung',thoi_gian:NH_PLAYER.getCurrentTime(),toc_do:NH_PLAYER.getPlaybackRate()||1}).catch(()=>{})}},5000)}
  else if(ev.ten==='roi'){NH_TV=NH_TV.filter(x=>x.id!==d.uid);if($('nhThanhVien'))$('nhThanhVien').innerHTML=nhChipTV();for(const [uid,pc] of Object.entries(NH_PEERS))if(uid===d.uid){pc.close();delete NH_PEERS[uid];delete NH_REMOTE[uid];const box=$('nhRemote-'+uid);if(box)box.remove()}}
  else if(ev.ten==='presence'){NH_TV=d.thanh_vien||[];if($('nhThanhVien'))$('nhThanhVien').innerHTML=nhChipTV();if(NH_LOCAL)for(const tv of NH_TV)if(tv.id!==ME.id&&!NH_PEERS[tv.id])await nhTaoPeer(tv.id,tv.ten,ME.id<tv.id)}
  else if(ev.ten==='tin-nhan')nhThemTin(d);
  else if(ev.ten==='video'){NH_VIDEO_ID=d.video_id||'';NH_VIDEO=d.video||{};nhVeVideo()}
  else if(ev.ten==='tin-hieu')await nhXuLyTinHieu(d);
}
async function nhGuiTinHieu(to,loai,du_lieu){try{await gui('/api/nhom/'+PHONG+'/tin-hieu',{to,loai,du_lieu})}catch(e){}}
async function nhTaiIce(){
  if(NH_ICE_SERVERS.length)return;
  try{const d=await lay('/api/nhom/ice-servers');NH_ICE_SERVERS=d.iceServers||[]}catch(e){}
  if(!NH_ICE_SERVERS.length)NH_ICE_SERVERS=[{urls:['stun:stun.l.google.com:19302','stun:stun1.l.google.com:19302']}];
}
function nhTrangThaiPeer(uid,text){
  const box=$('nhRemote-'+uid);if(!box)return;
  const s=box.querySelector('span'),v=$('nhVideo-'+uid);
  if(s){s.textContent=text;s.style.display='block'}
  if(v&&!v.srcObject)v.style.display='none';
}
async function nhDonIce(uid){
  const pc=NH_PEERS[uid],ds=NH_ICE_CHO[uid]||[];
  if(!pc||!pc.remoteDescription)return;
  NH_ICE_CHO[uid]=[];
  for(const c of ds){try{await pc.addIceCandidate(c)}catch(e){}}
}
async function nhDeXuat(uid,khoiPhuc){
  const pc=NH_PEERS[uid];if(!pc||pc.signalingState!=='stable')return;
  pc.makingOffer=true;
  try{const offer=await pc.createOffer(khoiPhuc?{iceRestart:true}:undefined);await pc.setLocalDescription(offer);await nhGuiTinHieu(uid,'offer',{sdp:offer.sdp,type:offer.type})}catch(e){}finally{pc.makingOffer=false}
}
async function nhThemTrack(pc,track){
  const tr=pc.getTransceivers().find(t=>t.receiver.track.kind===track.kind);
  if(!tr)return;
  tr.direction='sendrecv';
  try{await tr.sender.replaceTrack(track)}catch(e){}
}
async function nhTaoPeer(uid,ten,khoiTao,baoThaoMoi=true){
  if(uid===ME.id)return null;if(NH_PEERS[uid])return NH_PEERS[uid];
  if(!NH_ICE_SERVERS.length)NH_ICE_SERVERS=[{urls:['stun:stun.l.google.com:19302','stun:stun1.l.google.com:19302']}];
  const pc=new RTCPeerConnection({iceServers:NH_ICE_SERVERS,iceCandidatePoolSize:4});NH_PEERS[uid]=pc;NH_POLITE[uid]=ME.id>uid;NH_ICE_CHO[uid]=NH_ICE_CHO[uid]||[];
  const laOfferer=ME.id<uid;
  if(laOfferer)for(const kind of ['audio','video'])if(!pc.getTransceivers().some(t=>t.receiver.track.kind===kind))pc.addTransceiver(kind,{direction:'recvonly'});
  if(!$('nhRemote-'+uid))$('nhVideoGrid').insertAdjacentHTML('beforeend',`<div class="nhVideo" id="nhRemote-${uid}"><span>Đang kết nối ${esc(ten||'thành viên')}…</span><video id="nhVideo-${uid}" autoplay playsinline style="display:none"></video><b>${esc(ten||'Thành viên')}</b></div>`);
  pc.onicecandidate=e=>{if(e.candidate)nhGuiTinHieu(uid,'ice',e.candidate.toJSON())};
  pc.ontrack=e=>{const v=$('nhVideo-'+uid);if(v){const stream=e.streams[0]||NH_REMOTE[uid]||new MediaStream();if(!e.streams[0]&&!stream.getTracks().some(t=>t.id===e.track.id))stream.addTrack(e.track);NH_REMOTE[uid]=stream;v.srcObject=stream;v.style.display='block';const s=$('nhRemote-'+uid).querySelector('span');if(s)s.style.display='none';v.play().catch(()=>{})}};
  pc.onconnectionstatechange=async()=>{
    const box=$('nhRemote-'+uid);if(!box)return;
    if(pc.connectionState==='connected'){const v=$('nhVideo-'+uid);if(v&&v.srcObject){v.style.display='block';box.querySelector('span').style.display='none'}else nhTrangThaiPeer(uid,'Đã kết nối · chờ camera')}
    else if(pc.connectionState==='connecting')nhTrangThaiPeer(uid,'Đang kết nối…');
    else if(pc.connectionState==='disconnected')nhTrangThaiPeer(uid,'Đang thử kết nối lại…');
    else if(pc.connectionState==='failed'){
      nhTrangThaiPeer(uid,'Mất kết nối · đang thử lại…');const now=Date.now();
      if(now-(NH_RETRY[uid]||0)>5000){NH_RETRY[uid]=now;try{pc.restartIce()}catch(e){}await nhDeXuat(uid,true)}
    }
  };
  if(NH_LOCAL&&laOfferer)for(const t of NH_LOCAL.getTracks())await nhThemTrack(pc,t);
  if(khoiTao)await nhDeXuat(uid);
  else if(NH_LOCAL&&!laOfferer&&baoThaoMoi)await nhGuiTinHieu(uid,'renegotiate',{});
  return pc;
}
function nhXuLyTinHieu(d){
  const uid=d.tu&&d.tu.id;if(!uid||uid===ME.id)return;
  const truoc=NH_HANG_TIN_HIEU[uid]||Promise.resolve();
  NH_HANG_TIN_HIEU[uid]=truoc.then(()=>nhXuLyTinHieuLoi(d)).catch(()=>{});
}
async function nhXuLyTinHieuLoi(d){
  const uid=d.tu&&d.tu.id,ten=d.tu&&d.tu.ten;if(!uid||uid===ME.id)return;
  let pc=NH_PEERS[uid];
  if(d.loai==='offer'){
    pc=await nhTaoPeer(uid,ten,false,false);if(!pc)return;
    for(let i=0;pc.makingOffer&&i<40;i++)await new Promise(r=>setTimeout(r,25));
    const desc={type:d.du_lieu.type,sdp:d.du_lieu.sdp};
    const vaCham=!pc.makingOffer&&pc.signalingState!=='stable';
    if(vaCham&&!NH_POLITE[uid])return;
    try{
      await pc.setRemoteDescription(desc);
      if(NH_LOCAL)for(const t of NH_LOCAL.getTracks())await nhThemTrack(pc,t);
      const answer=await pc.createAnswer();await pc.setLocalDescription(answer);await nhGuiTinHieu(uid,'answer',{sdp:answer.sdp,type:answer.type});
    }catch(e){return}
    await nhDonIce(uid);
    if(pc.signalingState==='stable'&&NH_RENEGOTIATE[uid]){delete NH_RENEGOTIATE[uid];if(ME.id<uid)await nhDeXuat(uid)}
  }else if(pc&&d.loai==='answer'){
    try{await pc.setRemoteDescription({type:d.du_lieu.type,sdp:d.du_lieu.sdp});await nhDonIce(uid);if(NH_RENEGOTIATE[uid]){delete NH_RENEGOTIATE[uid];if(ME.id<uid)await nhDeXuat(uid)}}catch(e){}
  }else if(d.loai==='ice'){
    NH_ICE_CHO[uid]=NH_ICE_CHO[uid]||[];
    if(pc&&pc.remoteDescription){try{await pc.addIceCandidate(d.du_lieu)}catch(e){}}
    else NH_ICE_CHO[uid].push(d.du_lieu);
  }else if(d.loai==='renegotiate'){
    if(!pc)pc=await nhTaoPeer(uid,ten,true);
    else{
      for(let i=0;pc.makingOffer&&i<40;i++)await new Promise(r=>setTimeout(r,25));
      if(pc.signalingState==='have-local-offer'){try{await pc.setLocalDescription({type:'rollback'})}catch(e){}}
      if(pc.signalingState==='stable'){if(ME.id<uid)await nhDeXuat(uid)}
      else NH_RENEGOTIATE[uid]=true;
    }
  }
}
window.nhBatVideo=async()=>{
  if(!navigator.mediaDevices||!window.RTCPeerConnection)return alert('Trình duyệt này không hỗ trợ gọi video WebRTC.');
  let stream;try{stream=await navigator.mediaDevices.getUserMedia({video:true,audio:true})}catch(e){return alert('Không bật được camera/micro. Hãy kiểm tra quyền truy cập của trình duyệt.')}
  NH_LOCAL=stream;const v=$('nhLocal');v.srcObject=NH_LOCAL;v.style.display='block';$('nhLocalBox').querySelector('span').style.display='none';$('nhBat').textContent='Tắt camera/micro';$('nhBat').onclick=window.nhTatVideo;
  try{
    for(const tv of NH_TV){if(tv.id===ME.id)continue;const daCo=!!NH_PEERS[tv.id],pc=await nhTaoPeer(tv.id,tv.ten,false);for(const t of NH_LOCAL.getTracks())await nhThemTrack(pc,t);if(ME.id<tv.id)await nhDeXuat(tv.id);else if(daCo)await nhGuiTinHieu(tv.id,'renegotiate',{})}
  }catch(e){for(const tv of NH_TV)if(tv.id!==ME.id)nhTrangThaiPeer(tv.id,'Đang thử kết nối lại…')}
};
window.nhKhoiPhucVideo=async()=>{
  if(!NH_LOCAL)return alert('Bạn chưa bật camera/micro.');
  nhDongPeers();$('nhVideoGrid').querySelectorAll('[id^=nhRemote-]').forEach(x=>x.remove());
  for(const tv of NH_TV)if(tv.id!==ME.id)await nhTaoPeer(tv.id,tv.ten,ME.id<tv.id);
};
window.nhTatVideo=()=>{if(NH_LOCAL)NH_LOCAL.getTracks().forEach(t=>t.stop());NH_LOCAL=null;nhDongPeers();$('nhVideoGrid').querySelectorAll('[id^=nhRemote-]').forEach(x=>x.remove());const v=$('nhLocal');v.srcObject=null;v.style.display='none';$('nhLocalBox').querySelector('span').style.display='block';$('nhBat').textContent='Bật camera/micro';$('nhBat').onclick=window.nhBatVideo};
window.nhMic=()=>{if(!NH_LOCAL)return alert('Bạn chưa bật micro.');NH_LOCAL.getAudioTracks().forEach(t=>t.enabled=!t.enabled);$('nhMic').textContent=NH_LOCAL.getAudioTracks()[0].enabled?'Tắt micro':'Bật micro'};
window.nhCam=()=>{if(!NH_LOCAL)return alert('Bạn chưa bật camera.');NH_LOCAL.getVideoTracks().forEach(t=>t.enabled=!t.enabled);$('nhCam').textContent=NH_LOCAL.getVideoTracks()[0].enabled?'Tắt camera':'Bật camera'};

function nhVeVideo(){
  const box=$('nhVideoDieuKhien');if(!box)return;
  box.innerHTML=NH_HOST?`<div class="nhWatchRow"><input id="nhLink" value="${esc(NH_VIDEO_ID||'')}" placeholder="Dán liên kết YouTube"><button class="nut nho" onclick="window.nhDatVideo()">Đặt video</button></div><div class="nhWatchRow"><button class="nut phu2 nho" style="margin-top:0" onclick="window.nhPhatDung()">Phát/Tạm dừng</button>${[0.5,1,1.25,1.5,2].map(s=>`<button class="nut phu2 nho" style="margin-top:0" onclick="window.nhTocDo(${s})">${s}×</button>`).join('')}</div>`:'<p class="nhNote">Chủ phòng sẽ điều khiển video.</p>';
  if(!NH_VIDEO_ID)return;
  if(NH_PLAYER_ID!==NH_VIDEO_ID){NH_PLAYER_ID=NH_VIDEO_ID;nhTaoPlayer(NH_VIDEO_ID)}else nhDongBoVideo();
}
function nhGuiVideo(hanh,data){return gui('/api/nhom/'+PHONG+'/video',Object.assign({hanh},data||{}))}
window.nhDatVideo=async()=>{try{await nhGuiVideo('dat',{video:$('nhLink').value.trim()})}catch(e){alert(e.message)}};
window.nhPhatDung=()=>{if(!NH_PLAYER)return;const st=NH_PLAYER.getPlayerState();if(st===1)NH_PLAYER.pauseVideo();else NH_PLAYER.playVideo()};
window.nhTocDo=s=>{if(NH_PLAYER)NH_PLAYER.setPlaybackRate(s)};
function nhTaiYT(cb){
  if(window.YT&&window.YT.Player)return cb();
  if(!window.nhYTLoading){window.nhYTLoading=true;window.onYouTubeIframeAPIReady=()=>{NH_YT_READY=true;window.nhYTLoading=false;cb()};const s=document.createElement('script');s.src='https://www.youtube.com/iframe_api';document.head.appendChild(s)}
  else setTimeout(()=>nhTaiYT(cb),300);
}
function nhTaoPlayer(vid){
  nhTaiYT(()=>{
    if(PHONG&&vid!==NH_VIDEO_ID)return;if(NH_PLAYER)NH_PLAYER.destroy();$('nhPlayerGo').innerHTML='<div id="nhPlayerDiv"></div>';
    NH_PLAYER=new YT.Player('nhPlayerDiv',{videoId:vid,width:'100%',height:'100%',playerVars:{playsinline:1,rel:0},events:{onReady:()=>{if(!NH_PLAYER)return;NH_PLAYER.setPlaybackRate(NH_VIDEO.toc_do||1);if(!NH_HOST)nhDongBoVideo();else nhGuiVideo('trang-thai',{trang_thai:NH_VIDEO.trang_thai==='phat'?'phat':'tam_dung',thoi_gian:NH_PLAYER.getCurrentTime(),toc_do:NH_VIDEO.toc_do||1})},onStateChange:e=>{if(NH_HOST&&[0,1,2].includes(e.data))nhGuiVideo('trang-thai',{trang_thai:e.data===1?'phat':e.data===2?'tam_dung':'ket_thuc',thoi_gian:NH_PLAYER.getCurrentTime(),toc_do:NH_PLAYER.getPlaybackRate()||1})}}});
  });
}
function nhDongBoVideo(){
  if(!NH_PLAYER||!NH_PLAYER.getCurrentTime)return;const t=NH_VIDEO.thoi_gian||0;
  if(Math.abs(NH_PLAYER.getCurrentTime()-t)>1.8)NH_PLAYER.seekTo(t,true);
  if(NH_PLAYER.setPlaybackRate&&NH_PLAYER.getPlaybackRate()!==(NH_VIDEO.toc_do||1))NH_PLAYER.setPlaybackRate(NH_VIDEO.toc_do||1);
  const st=NH_PLAYER.getPlayerState();if(NH_VIDEO.trang_thai==='phat'&&st!==1)NH_PLAYER.playVideo();else if(NH_VIDEO.trang_thai!=='phat'&&st===1)NH_PLAYER.pauseVideo();
}

if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',taoGiaoDien);else taoGiaoDien();
window.moLopHoc=moLopHoc;window.moNhomHoc=moNhomHoc;window.lhMoBai=lhMoBai;taiMe();
})();
"""

if __name__ == "__main__":
    gan_vao(globals())
    nang_cap_vao(globals())
    nang_cap_lop_hoc(globals())

    try:
        import sys
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    may_chu = None
    for cong in range(PORT, PORT + 20):
        try:
            may_chu = ThreadingHTTPServer(("0.0.0.0", cong), XuLy)
            break
        except OSError:
            print(f"  ⚠️ Cổng {cong} đang bị chương trình khác dùng, thử cổng {cong + 1}...")
    if may_chu is None:
        raise SystemExit("Không tìm được cổng trống. Hãy tắt các chương trình Python đang chạy rồi thử lại.")
    url = f"http://localhost:{cong}"
    print("=" * 56)
    print("  🎓 WEB ÔN THI VÀO LỚP 10 ĐANG CHẠY")
    print(f"  👉 Mở trình duyệt tại: {url}")
    print("  🎤 Luyện nói: dùng Chrome/Edge và cho phép micro")
    _duoc, _ly_do = co_ai()
    print("  🤖 Trợ lý AI: " + ("BẬT - " + MODEL_AI if _duoc else "OFFLINE - " + _ly_do))
    print("  ⛔ Nhấn Ctrl + C để dừng")
    print("=" * 56)
    if not os.environ.get("RENDER"):
        threading.Timer(1, lambda: webbrowser.open(url)).start()
    try:
        may_chu.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng web.")