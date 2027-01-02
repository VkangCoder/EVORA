"""Khung HTML cho email gửi đi. Màu lấy từ frontend/src/index.css cho khớp web.

Email không dùng được flexbox, grid hay <style> (nhiều ứng dụng mail cắt bỏ),
nên phải dựng bằng <table> và viết CSS thẳng vào từng thẻ.
"""

# Đổi sẵn các token oklch của web sang hex, vì email không hiểu oklch
BRAND = "#d63a16"  # --primary
TEXT = "#0c0a09"  # --foreground
MUTED = "#79716b"  # --muted-foreground
SURFACE = "#f5f5f4"  # --accent
BORDER = "#e7e5e4"  # --border
WHITE = "#ffffff"
RADIUS = "10px"  # --radius 0.625rem

FONT = (
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, "
    "'Helvetica Neue', Arial, sans-serif"
)
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def shell(preheader: str, inner: str) -> str:
    """Bọc phần nội dung vào khung chung: nền xám, thẻ trắng, chân trang.

    preheader: dòng chữ ứng dụng mail hiện cạnh tiêu đề ở danh sách thư.
    """
    return f"""\
<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
</head>
<body style="margin:0; padding:0; background-color:{SURFACE};">
<div style="display:none; max-height:0; overflow:hidden; opacity:0;">{preheader}</div>
<table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%"
       style="border-collapse:collapse; background-color:{SURFACE};">
  <tr>
    <td align="center" style="padding:32px 16px;">
      <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="480"
             style="border-collapse:collapse; width:100%; max-width:480px;
                    background-color:{WHITE}; border:1px solid {BORDER};
                    border-radius:{RADIUS}; overflow:hidden;">
        <tr>
          <td style="height:4px; background-color:{BRAND}; font-size:0; line-height:0;">&nbsp;</td>
        </tr>
        <tr>
          <td style="padding:28px 32px 0 32px; font-family:{FONT};">
            <span style="font-size:20px; font-weight:700; letter-spacing:2px;
                         color:{BRAND};">EVORA</span>
          </td>
        </tr>
{inner}
        <tr>
          <td style="padding:0 32px;">
            <div style="height:1px; background-color:{BORDER}; font-size:0;
                        line-height:0;">&nbsp;</div>
          </td>
        </tr>
        <tr>
          <td style="padding:20px 32px 28px 32px; font-family:{FONT}; font-size:12px;
                     line-height:18px; color:{MUTED};">
            Email này được gửi tự động, vui lòng không trả lời.<br>
            &copy; EVORA
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
</body>
</html>
"""


def code_email(code: str, minutes: int) -> str:
    """Email chứa mã xác thực 6 số. code do hệ thống sinh ra nên chỉ có chữ số."""
    inner = f"""\
        <tr>
          <td style="padding:20px 32px 0 32px; font-family:{FONT};">
            <h1 style="margin:0 0 8px 0; font-size:18px; line-height:26px;
                       font-weight:600; color:{TEXT};">Mã xác thực của bạn</h1>
            <p style="margin:0; font-size:14px; line-height:22px; color:{MUTED};">
              Nhập mã dưới đây để tiếp tục.
            </p>
          </td>
        </tr>
        <tr>
          <td style="padding:20px 32px 0 32px;">
            <table role="presentation" border="0" cellpadding="0" cellspacing="0"
                   width="100%" style="border-collapse:collapse;">
              <tr>
                <td align="center" style="padding:20px; background-color:{SURFACE};
                           border:1px solid {BORDER}; border-radius:{RADIUS};
                           font-family:{MONO}; font-size:32px; line-height:40px;
                           font-weight:700; letter-spacing:8px; color:{TEXT};">
                  {code}
                </td>
              </tr>
            </table>
          </td>
        </tr>
        <tr>
          <td style="padding:20px 32px 24px 32px; font-family:{FONT}; font-size:14px;
                     line-height:22px; color:{MUTED};">
            Mã dùng được trong <strong style="color:{TEXT};">{minutes} phút</strong>.
            Đừng đưa mã này cho ai, kể cả người xưng là nhân viên EVORA.<br><br>
            Nếu bạn không yêu cầu mã, hãy bỏ qua email này.
          </td>
        </tr>
"""
    return shell(f"Mã xác thực của bạn là {code}", inner)
