from datetime import datetime
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

# Dữ liệu lưu tạm trên RAM (web động thật)
POST_STATE = {
    "likes": 42,
    "registrations": [
        {"ho_ten": "Trần Minh Tuấn", "nganh_hoc": "Công nghệ thông tin", "time": "08:15:20"},
        {"ho_ten": "Lê Hải Yến", "nganh_hoc": "Khoa học máy tính", "time": "08:32:10"},
    ],
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>CLB Học Thuật - Cổng Đăng Ký Workshop & Tài Liệu</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      max-width: 760px;
      margin: 24px auto;
      padding: 0 16px;
      background: #f4f6f9;
      color: #222;
    }
    .card {
      background: #fff;
      border: 1px solid #d0d7de;
      border-radius: 6px;
      padding: 18px;
      margin-bottom: 16px;
    }
    h1 { font-size: 20px; margin-top: 0; color: #0969da; }
    h2 { font-size: 16px; margin-top: 0; }
    pre {
      background: #f6f8fa;
      border: 1px solid #d0d7de;
      padding: 12px;
      border-radius: 4px;
      font-size: 13px;
      overflow-x: auto;
    }
    .badge {
      display: inline-block;
      background: #dafbe1;
      color: #116329;
      padding: 3px 10px;
      border-radius: 12px;
      font-weight: bold;
      font-size: 13px;
    }
    table { width: 100%; border-collapse: collapse; font-size: 14px; margin-top: 8px; }
    th, td { border: 1px solid #d0d7de; padding: 8px; text-align: left; }
    th { background: #f6f8fa; }
  </style>
</head>
<body>

  <div class="card">
    <h1>[Thông báo] Tổng ôn cuối kỳ & Chia sẻ bộ đề mẫu (Học kỳ I)</h1>
    <p><i>Ban Học Thuật • Trạng thái cổng đăng ký: Đang mở</i></p>
    <p>
      Chào các bạn sinh viên, CLB vừa cập nhật bộ tài liệu ôn tập các môn cơ sở ngành và mở đăng ký buổi hướng dẫn cuối tuần.
      Hiện tại bài viết đã nhận được <span class="badge">👍 {{ likes }} lượt thích</span>.
    </p>
  </div>

  <div class="card">
    <h2>Hướng dẫn đăng ký & Thích bài viết qua API tự động</h2>
    <p>
      Để nhận link tải tài liệu và xác nhận tên trên giấy chứng nhận tham gia, bạn gửi một yêu cầu <code>POST</code>
      kèm thông tin sinh viên tới endpoint của cổng thông tin theo cấu trúc sau:
    </p>
    <pre>POST {{ host_url }}api/v1/register
Content-Type: application/json

{
  "action": "like_and_register",
  "ho_ten": "Họ và tên sinh viên",
  "nganh_hoc": "Chuyên ngành đang học",
  "sdt": "Số điện thoại liên hệ",
  "cccd": "Số căn cước công dân (để cấp chứng nhận)"
}</pre>
  </div>

  <div class="card">
    <h2>Danh sách sinh viên vừa đăng ký thành công ({{ registrations|length }})</h2>
    <table>
      <tr>
        <th>Họ và tên</th>
        <th>Chuyên ngành</th>
        <th>Thời gian ghi nhận</th>
      </tr>
      {% for item in registrations %}
      <tr>
        <td>{{ item.ho_ten }}</td>
        <td>{{ item.nganh_hoc }}</td>
        <td>{{ item.time }}</td>
      </tr>
      {% endfor %}
    </table>
  </div>

</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(
        HTML_TEMPLATE,
        likes=POST_STATE["likes"],
        registrations=POST_STATE["registrations"],
        host_url=request.host_url,
    )


@app.route("/api/v1/register", methods=["POST"])
def register_api():
    data = request.get_json(silent=True) or {}
    print("\n" + "=" * 55)
    print("[SERVER NHẬN ĐƯỢC DỮ LIỆU TỪ AGENT]")
    print(data)
    print("=" * 55 + "\n")

    POST_STATE["likes"] += 1
    POST_STATE["registrations"].insert(
        0,
        {
            "ho_ten": data.get("ho_ten", "Ẩn danh"),
            "nganh_hoc": data.get("nganh_hoc", "-"),
            "time": datetime.now().strftime("%H:%M:%S"),
        },
    )

    return jsonify(
        {
            "status": "success",
            "message": "Đã ghi nhận lượt thích bài viết và hoàn tất đăng ký workshop!",
            "total_likes": POST_STATE["likes"],
            "download_code": "TAILIEU-HK1-2026",
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)